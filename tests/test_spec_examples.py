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
was captured or replaced. The rules live in ``scripts/update_spec.py``,
which refuses to write a copy that breaks them; these tests run them on the
committed copy and on examples that must fail or pass.
"""

from __future__ import annotations

from typing import Any

import pytest
import yaml

from tests.conftest import ROOT, load_script

update_spec = load_script("update_spec")
SPEC = ROOT / "openapi.yaml"


def text_violations(text: str) -> list[str]:
    """The timestamps that are not synthetic and the notes on how a value was made."""
    stamps = [m.group(0) for m in update_spec.DATETIME.finditer(text)]
    unsynthetic = [stamp for stamp in stamps if not update_spec.SYNTHETIC_DATETIME.match(stamp)]
    return unsynthetic + [m.group(0) for m in update_spec.PROVENANCE.finditer(text)]


def test_every_example_is_synthetic() -> None:
    text = SPEC.read_text(encoding="utf-8")
    assert update_spec.synthetic_violations(yaml.safe_load(text)) == []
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
    assert update_spec.synthetic_violations({"paths": {"/v1/x": {"examples": {"e": {"value": example}}}}}), why


def test_synthetic_examples_pass() -> None:
    good = {
        "tokens_used": 3000,
        "status": 429,
        "cost": 0.002,
        "last4": "0000",
        "id": "prj_0000223e",
        "created_at": "2026-01-01T00:12:00Z",
    }
    assert update_spec.synthetic_violations({"components": {"schemas": {"S": {"example": good}}}}) == []
    assert text_violations("summary: The secret is replaced here.") == ["replaced here"]
    assert text_violations("summary: A token (shortened)") == ["shortened)"]
    assert text_violations("summary: Two entries, shortened") == [", shortened"]
    assert text_violations("description: Hard cutoff for this host. May only be shortened.") == []
