"""Every example in this SDK's openapi.yaml is built from synthetic patterns,
so none reads as captured. The same rules run in the Node and Go SDKs.

Under every ``example`` and ``examples`` key, at any depth:

- an integer above 20 has one significant digit, except protocol values
  (status, exit_code, port, sequence and index numbers, version);
- a float has one significant digit;
- ``last4`` is ``0000``;
- a timestamp is one of the synthetic ones (2026-01-01 to 2026-01-28, whole
  minutes);
- a run of 8 or more letters and digits that mixes both is a made-up id
  (four or more zeros, then up to four hex digits).

Over the whole file: every timestamp is synthetic, and no note says a value
was captured or replaced.
"""

from __future__ import annotations

import math
import re
from pathlib import Path
from typing import Any

import pytest
import yaml

SPEC = Path(__file__).resolve().parent.parent / "openapi.yaml"
KEEP_INT_KEYS = {"status", "exit_code", "port", "sequence_number", "output_index", "content_index", "index", "version"}
DATETIME = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d)")
SYNTHETIC_DATETIME = re.compile(r"^2026-01-(0[1-9]|1\d|2[0-8])T\d\d:\d\d:00Z$")
MIXED_RUN = re.compile(r"[A-Za-z0-9]{8,}")
MADE_UP_RUN = re.compile(r"^0{4,}[0-9a-f]{0,4}$|^0{4,}[0-9A-F]{0,4}$")
PROVENANCE = re.compile(
    r"REPLACED|(?i:\bcaptured\b|hosted beta|replaced here|replaced\)|shortened|(?:written|added|filled in) by hand)"
)


def one_digit(value: float) -> bool:
    if value == 0:
        return True
    exponent = math.floor(math.log10(abs(value)))
    return value == round(value, -exponent)


def violations(spec: Any) -> list[str]:
    out: list[str] = []

    def check(node: Any, path: str, key: str | None) -> None:
        if isinstance(node, dict):
            for k, v in node.items():
                check(v, f"{path}.{k}", str(k))
        elif isinstance(node, list):
            for i, v in enumerate(node):
                check(v, f"{path}[{i}]", key)
        elif isinstance(node, bool) or node is None:
            return
        elif isinstance(node, int):
            if key not in KEEP_INT_KEYS and abs(node) > 20 and not one_digit(node):
                out.append(f"{path}: {node}")
        elif isinstance(node, float):
            if not one_digit(node):
                out.append(f"{path}: {node}")
        elif isinstance(node, str):
            if key == "last4" and node != "0000":
                out.append(f"{path}: {node}")
            for m in DATETIME.finditer(node):
                if not SYNTHETIC_DATETIME.match(m.group(0)):
                    out.append(f"{path}: {m.group(0)}")
            for m in MIXED_RUN.finditer(node):
                run = m.group(0)
                if any(c.isdigit() for c in run) and any(c.isalpha() for c in run) and not MADE_UP_RUN.match(run):
                    out.append(f"{path}: {run}")

    def walk(node: Any, path: str) -> None:
        if isinstance(node, dict):
            for k, v in node.items():
                if k in ("example", "examples"):
                    check(v, f"{path}.{k}", None)
                else:
                    walk(v, f"{path}.{k}")
        elif isinstance(node, list):
            for i, v in enumerate(node):
                walk(v, f"{path}[{i}]")

    walk(spec, "$")
    return out


def text_violations(text: str) -> list[str]:
    stamps = [m.group(0) for m in DATETIME.finditer(text) if not SYNTHETIC_DATETIME.match(m.group(0))]
    return stamps + [m.group(0) for m in PROVENANCE.finditer(text)]


def test_every_example_is_synthetic() -> None:
    text = SPEC.read_text(encoding="utf-8")
    assert violations(yaml.safe_load(text)) == []
    assert text_violations(text) == []


@pytest.mark.parametrize(
    ("example", "why"),
    [
        ({"tokens_used": 3120}, "a measured number"),
        ({"cost": 0.00205}, "a precise cost"),
        ({"last4": "e5F6"}, "a key suffix"),
        ({"created_at": "2026-11-24T18:02:11Z"}, "a real-looking time"),
        ({"ref": "x9" + "Lm4Qa7Rk"}, "a token-shaped value"),
    ],
)
def test_a_captured_looking_example_fails(example: dict[str, Any], why: str) -> None:
    assert violations({"paths": {"/v1/x": {"examples": {"e": {"value": example}}}}}), why


def test_synthetic_examples_pass() -> None:
    good = {
        "tokens_used": 3000,
        "status": 429,
        "cost": 0.002,
        "last4": "0000",
        "id": "prj_0000223e",
        "created_at": "2026-01-01T00:12:00Z",
    }
    assert violations({"components": {"schemas": {"S": {"example": good}}}}) == []
    assert text_violations("summary: The secret is replaced here.") == ["replaced here"]
