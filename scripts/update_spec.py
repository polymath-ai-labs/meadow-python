#!/usr/bin/env python3
"""Take a new Meadow API spec: write ./openapi.yaml from it, then regenerate.

    scripts/update_spec.py PATH/TO/openapi.yaml [--commit SHA]

PATH is Meadow's full OpenAPI spec. This SDK covers Meadow's own surface,
so the copy keeps every operation outside the Models tag, the model
lists of the Models tag (KEPT_MODEL_OPERATIONS), and the components they
use. Model calls use the official OpenAI, Anthropic and Google SDKs with
Meadow's base URL. The copy is public, so its examples are
rebuilt from made-up values: ids keep their prefix and length and become
zeros and a few hex digits, numbers keep one significant digit, and
timestamps become one minute apart from 2026-01-01. Notes on how an
example was made are dropped.

The script fails, and writes nothing, when the result still holds a value
that does not look made up. `--commit` names the API commit the spec came
from; without it the script asks git in the spec's folder. The commit is
written in the copy's header.

After writing openapi.yaml it runs scripts/generate and
scripts/make_sync.py, so the working tree then holds the whole change.
`--no-generate` writes the spec copy only. Exit codes: 0 ok, 1 the result
failed a check, 2 usage.
"""

from __future__ import annotations

import argparse
import hashlib
import math
import re
import subprocess
import sys
from collections.abc import Callable
from dataclasses import dataclass
from functools import partial
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "openapi.yaml"

EXCLUDED_TAGS = frozenset({"Models"})
# Operations of an excluded tag that the copy keeps all the same: the model
# lists, which the SDK's `models` group wraps.
KEPT_MODEL_OPERATIONS = frozenset({"listModels", "getModel", "listGeminiModels", "getGeminiModel"})
METHODS = ("get", "put", "post", "delete", "options", "head", "patch", "trace")
HEADER = (
    "# The part of the Meadow API's OpenAPI spec that this SDK covers: every\n"
    "# operation outside the Models tag, the model lists, and the components\n"
    "# they use. Model calls use the official OpenAI, Anthropic and Google SDKs\n"
    "# with Meadow's base URL.\n"
    "# The examples are illustrative: their ids, tokens and secrets are not\n"
    "# real. This file is generated from Meadow's spec: do not edit it.\n"
)
# Sections of info.description about how the examples were made. They are
# notes for Meadow's own docs, not for an SDK user, and are left out.
DROPPED_SECTIONS = ("About the examples",)


def load_yaml(text: str) -> Any:
    import yaml

    return yaml.safe_load(text)


def dump_yaml(doc: Any) -> str:
    """``doc`` as YAML, in spec order, with multi-line strings as ``|`` blocks."""
    import yaml

    class Dumper(yaml.SafeDumper):
        pass

    def str_presenter(dumper: yaml.SafeDumper, data: str) -> yaml.ScalarNode:
        style = "|" if "\n" in data else None
        return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=style)

    Dumper.add_representer(str, str_presenter)
    return yaml.dump(doc, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=1000)


def _refs(node: Any, found: set[tuple[str, str]]) -> None:
    """Add to ``found`` every ``(kind, name)`` that a ``#/components/...`` reference in ``node`` names."""
    if isinstance(node, dict):
        ref = node.get("$ref")
        if isinstance(ref, str) and ref.startswith("#/components/"):
            kind, _, name = ref[len("#/components/") :].partition("/")
            found.add((kind, name))
        for value in node.values():
            _refs(value, found)
    elif isinstance(node, list):
        for value in node:
            _refs(value, found)


def filter_spec(spec: dict[str, Any]) -> dict[str, Any]:
    """The operations outside EXCLUDED_TAGS, those in KEPT_MODEL_OPERATIONS, and the components they reach."""
    out = {k: v for k, v in spec.items() if k not in ("paths", "components", "tags", "webhooks")}
    paths: dict[str, Any] = {}
    for path, item in spec.get("paths", {}).items():
        kept: dict[str, Any] = {}
        for key, value in item.items():
            if (
                key in METHODS
                and EXCLUDED_TAGS & set(value.get("tags", []))
                and value.get("operationId") not in KEPT_MODEL_OPERATIONS
            ):
                continue
            kept[key] = value
        if any(key in METHODS for key in kept):
            paths[path] = kept
    out["paths"] = paths
    if spec.get("webhooks"):
        out["webhooks"] = spec["webhooks"]
    if spec.get("tags"):
        used = {
            tag for item in paths.values() for key, op in item.items() if key in METHODS for tag in op.get("tags", [])
        }
        out["tags"] = [t for t in spec["tags"] if t.get("name") not in EXCLUDED_TAGS or t.get("name") in used]

    components = spec.get("components", {})
    reached: set[tuple[str, str]] = set()
    _refs(paths, reached)
    _refs(out.get("webhooks", {}), reached)
    while True:
        more = set(reached)
        for kind, name in reached:
            _refs(components.get(kind, {}).get(name), more)
        if more == reached:
            break
        reached = more
    kept_components: dict[str, Any] = {}
    for kind, items in components.items():
        if kind == "securitySchemes":
            kept_components[kind] = items
            continue
        kept = {name: value for name, value in items.items() if (kind, name) in reached}
        if kept:
            kept_components[kind] = kept
    missing = sorted(f"{k}/{n}" for k, n in reached if n not in components.get(k, {}))
    if missing:
        raise SystemExit(f"update_spec: the spec refers to components it does not define: {', '.join(missing)}")
    out["components"] = kept_components
    return out


# Made-up ids

MEADOW_PREFIXES = "sbx|prj|key|img|exec|exe|bctx|ctx|evt|whevt|req|acct|bud|aud|msg|rs"


@dataclass(frozen=True)
class Rule:
    """One kind of value. `pattern` has a `val` group and may have `pre` and
    `post` groups, which the fix keeps."""

    name: str
    pattern: re.Pattern[str]
    upper: bool = False
    # A value this returns True for is accepted. None: never accepted.
    accept: Callable[[str], bool] | None = None
    # The replacement for `val`. None: a made-up value of the same shape.
    replace: Callable[[str], str] | None = None


def looks_made_up(value: str) -> bool:
    """True when the first letters and digits of ``value`` are zeros."""
    chars = [c for c in value if c.isalnum()]
    need = min(4, len(chars) - 2)
    return all(c == "0" for c in chars[:need])


def made_up(value: str, upper: bool = False) -> str:
    """Zeros, then the last two to four characters from the value's hash.
    Separators stay where they are."""
    digest = hashlib.sha256(value.encode()).hexdigest()
    if upper:
        digest = digest.upper()
    places = [i for i, c in enumerate(value) if c.isalnum()]
    keep = max(2, min(4, len(places) - 4))
    zeros = len(places) - keep
    chars = list(value)
    for n, i in enumerate(places):
        chars[i] = "0" if n < zeros else digest[n - zeros]
    return "".join(chars)


RULES = (
    Rule(
        "meadow id",
        re.compile(rf"\b(?P<pre>(?:{MEADOW_PREFIXES})_)(?P<val>[0-9a-f]{{4,}})\b"),
        accept=looks_made_up,
    ),
    Rule("modal id", re.compile(r"\b(?P<pre>(?:sb|im|ta)-)(?P<val>[A-Za-z0-9]{10,})\b"), True, looks_made_up),
    Rule(
        "time-sortable id",
        re.compile(r"\b(?P<pre>(?:sbx|prj|key|img|req|msg|toolu)_)(?P<val>01[0-9A-Za-z]{4,})\b"),
    ),
    Rule("vendor id", re.compile(r"\b(?P<pre>(?:chatcmpl|gen|resp)-)(?P<val>[0-9A-Za-z]{8,})\b"), True, looks_made_up),
    Rule(
        "uuid",
        re.compile(
            r"(?<![0-9A-Za-z])(?P<val>[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})(?![0-9A-Za-z])"
        ),
        accept=looks_made_up,
    ),
    Rule(
        "short dashed id",
        re.compile(r"(?<![0-9a-f])(?=[0-9a-f-]{0,12}[a-f])(?P<val>[0-9a-f]{8}-[0-9a-f]{4})(?![0-9a-f]|-[0-9a-f])"),
        accept=looks_made_up,
    ),
    Rule("fingerprint", re.compile(r"(?<![0-9A-Za-z])(?P<val>[0-9a-f]{64})(?![0-9A-Za-z])"), accept=looks_made_up),
    Rule(
        "hex id",
        re.compile(
            r"(?<![0-9A-Za-z_.:/-])(?<!commit )(?=[0-9a-f]{0,7}[a-f])(?=[0-9a-f]{0,7}[0-9])"
            r"(?P<val>[0-9a-f]{8})(?![0-9A-Za-z_-])"
        ),
        accept=looks_made_up,
    ),
    Rule(
        "cursor",
        re.compile(r"(?P<pre>\bnext_cursor[\"']?\s*:\s*[\"']?|\bcursor=)(?P<val>[A-Za-z0-9_=+/%-]{6,})"),
        accept=looks_made_up,
    ),
    Rule("microseconds", re.compile(r"(?P<pre>\d{2}:\d{2}:\d{2}\.\d{3})(?P<val>\d+)"), replace=lambda _: ""),
    Rule(
        "host",
        re.compile(r"\b(?P<val>[a-z]\d{2,})(?P<post>\.(?:[a-z0-9-]+\.)*example)\b"),
        replace=lambda _: "host",
    ),
    Rule("port", re.compile(r"(?P<pre>\bport[\"']?\s*:\s*)(?P<val>[1-6]\d{4})\b"), replace=lambda _: "2222"),
)


def is_real(rule: Rule, match: re.Match[str]) -> bool:
    """True when ``match`` is a value the rule does not accept as made up."""
    return not (rule.accept and rule.accept(match.group("val")))


def _fixed(rule: Rule, match: re.Match[str]) -> str:
    """The text of ``match``, with its value made up when it looks real."""
    if not is_real(rule, match):
        return match.group(0)
    value = match.group("val")
    new = rule.replace(value) if rule.replace else made_up(value, rule.upper)
    groups = match.groupdict()
    return (groups.get("pre") or "") + new + (groups.get("post") or "")


def fix(text: str) -> str:
    """``text`` with every id that does not look made up replaced by a
    made-up one. The same value always maps to the same made-up value, so
    examples that refer to each other still agree."""
    for rule in RULES:
        text = rule.pattern.sub(partial(_fixed, rule), text)
    return text


CAPTURE_NOTE = re.compile(
    r"\s*\((?:[^()]*\b(?:captured live|by hand|replaced|shortened)\b[^()]*)\)"
    r"|,\s*(?:shortened|cut|trimmed)\b"
    # A sentence that says it, which may hold a parenthesis of its own.
    r"|(?:(?<=[.!?])|^)\s*[^.!?()]*(?:\([^()]*\)[^.!?()]*)*"
    r"\b(?:added by hand|captured live|written by hand|is replaced here|captured)\b"
    r"[^.!?()]*[.!?]?",
    re.I,
)
# Descriptions that say how an example was made. The copy states the
# behaviour only.
CAPTURE_PROSE = (
    (re.compile(r"\bA captured stream of\b"), "A stream of"),
    (re.compile(r"\s*The examples below were\s+captured before `request_id` was added and do not show it\."), ""),
    # A pointer into the API repository's own docs means nothing here.
    (re.compile(r"\s*\(`docs/[^`]*`\)"), ""),
)
# Placeholders that say a value was removed, such as mdw_REPLACED.
PLACEHOLDER = re.compile(r"REPLACED")
FRACTIONAL_TIME = re.compile(r"^(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)\.\d+(Z|[+-]\d\d:\d\d)$")
# What the provenance check refuses anywhere in the spec copy.
PROVENANCE = re.compile(
    r"REPLACED|`docs/"
    r"|(?i:\bcaptured\b|hosted beta|replaced here|replaced\)|shortened|(?:written|added|filled in) by hand)"
    r"|\d\d:\d\d:\d\d\.\d+(?:Z|[+-]\d\d)"
)


def neutralize(node: Any) -> Any:
    """Walk the spec: strip capture notes from descriptions, rename
    REPLACED placeholders to EXAMPLE, and drop fractional seconds from
    example timestamps. Returns the new node."""
    if isinstance(node, dict):
        out: dict[str, Any] = {}
        for key, value in node.items():
            if key == "description" and isinstance(value, str):
                for pattern, new in CAPTURE_PROSE:
                    value = pattern.sub(new, value)
            out[key] = neutralize(value)
        return out
    if isinstance(node, list):
        return [neutralize(value) for value in node]
    if isinstance(node, str):
        node = PLACEHOLDER.sub("EXAMPLE", node)
        return FRACTIONAL_TIME.sub(r"\1\2", node)
    return node


# Every example value in the spec copy is built from these synthetic
# patterns. synthesize() applies them and synthetic_violations() checks them.
DATETIME = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|[+-]\d\d:\d\d)")
SYNTHETIC_DATETIME = re.compile(r"^2026-01-(0[1-9]|1\d|2[0-8])T\d\d:\d\d:00Z$")
# Integers kept as written: protocol values, not measurements.
KEEP_INT_KEYS = frozenset(
    {"status", "exit_code", "port", "sequence_number", "output_index", "content_index", "index", "version"}
)
SMALL_INT = 20
# A run of 8 or more letters and digits that mixes both reads as a token or a
# real id, unless it is a made-up id (zeros, then up to four hex digits).
MIXED_RUN = re.compile(r"[A-Za-z0-9]{8,}")
MADE_UP_RUN = re.compile(r"^0{4,}[0-9a-f]{0,4}$|^0{4,}[0-9A-F]{0,4}$")


def round_one_digit(value: float) -> float:
    """``value`` rounded to one significant digit: 1930 -> 2000, 0.00205 -> 0.002."""
    if value == 0:
        return value
    exponent = math.floor(math.log10(abs(value)))
    return round(value, -exponent)


def one_digit(value: float) -> bool:
    """True when ``value`` has one significant digit."""
    return value == round_one_digit(value)


def synthetic_datetime(index: int) -> str:
    """The index-th synthetic timestamp: one minute apart from 2026-01-01T00:00:00Z."""
    day, minute = divmod(index, 24 * 60)
    return f"2026-01-{day + 1:02d}T{minute // 60:02d}:{minute % 60:02d}:00Z"


def _synth_value(node: Any, key: str | None = None) -> Any:
    """An example value rebuilt from the synthetic patterns. ``key`` is the
    field the value is under, which decides whether an integer is kept."""
    if isinstance(node, dict):
        return {k: _synth_value(v, k) for k, v in node.items()}
    if isinstance(node, list):
        return [_synth_value(v, key) for v in node]
    if isinstance(node, bool) or node is None:
        return node
    if isinstance(node, int):
        if key in KEEP_INT_KEYS or abs(node) <= SMALL_INT:
            return node
        return int(round_one_digit(node))
    if isinstance(node, float):
        return round_one_digit(node)
    if isinstance(node, str) and key == "last4":
        return "0000"
    if isinstance(node, str):
        return MIXED_RUN.sub(_made_up_run, node)
    return node


def reads_as_token(run: str) -> bool:
    """True for a run of letters and digits that mixes both and is not
    already a made-up id: it reads as a token or an unprefixed id."""
    mixed = any(c.isdigit() for c in run) and any(c.isalpha() for c in run)
    return mixed and not MADE_UP_RUN.match(run)


def _made_up_run(match: re.Match[str]) -> str:
    """A run that reads as a token becomes a made-up one of the same length."""
    run = match.group(0)
    return made_up(run) if reads_as_token(run) else run


def synthesize(node: Any) -> Any:
    """Rebuild the numbers and key suffixes of every example (``example``
    and ``examples`` values) from the synthetic patterns. Timestamps are
    rebuilt over the whole text by synthesize_datetimes."""
    if isinstance(node, dict):
        return {k: _synth_value(v) if k in ("example", "examples") else synthesize(v) for k, v in node.items()}
    if isinstance(node, list):
        return [synthesize(v) for v in node]
    return node


def synthesize_datetimes(text: str) -> str:
    """Replace every full timestamp with a synthetic one, keeping their order:
    the earliest becomes 2026-01-01T00:00:00Z, the next one minute later."""
    found = sorted({m.group(0) for m in DATETIME.finditer(text)}, key=lambda s: (s[:19], s))
    mapping = {value: synthetic_datetime(i) for i, value in enumerate(found)}
    return DATETIME.sub(lambda m: mapping[m.group(0)], text)


def synthetic_violations(spec: Any) -> list[str]:
    """Every example value in ``spec`` that is not built from the synthetic
    patterns, as ``path: value``."""
    out: list[str] = []

    def check(node: Any, path: str, key: str | None) -> None:
        if isinstance(node, dict):
            for k, v in node.items():
                check(v, f"{path}.{k}", k)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                check(v, f"{path}[{i}]", key)
        elif isinstance(node, bool) or node is None:
            return
        elif isinstance(node, int):
            if key not in KEEP_INT_KEYS and abs(node) > SMALL_INT and not one_digit(node):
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
            out.extend(f"{path}: {m.group(0)}" for m in MIXED_RUN.finditer(node) if reads_as_token(m.group(0)))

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


def clean_summary(text: str) -> str:
    """An example summary without notes on how the example was made, such
    as "(not captured live)" or "The status field was added by hand."."""
    cleaned = CAPTURE_NOTE.sub("", text).strip()
    return cleaned or "Example"


def clean_examples(node: Any) -> None:
    """Clean the ``summary`` of every named example in ``node``, in place."""
    if isinstance(node, dict):
        examples = node.get("examples")
        if isinstance(examples, dict):
            for example in examples.values():
                if isinstance(example, dict) and isinstance(example.get("summary"), str):
                    example["summary"] = clean_summary(example["summary"])
        for value in node.values():
            clean_examples(value)
    elif isinstance(node, list):
        for value in node:
            clean_examples(value)


def drop_sections(description: str) -> str:
    """info.description without the `## ` sections named in DROPPED_SECTIONS."""
    out: list[str] = []
    skipping = False
    for line in description.split("\n"):
        if line.startswith("## "):
            skipping = line[3:].strip() in DROPPED_SECTIONS
        if not skipping:
            out.append(line)
    return "\n".join(out)


def spec_text(source: str, commit: str | None) -> str:
    """The SDK's spec copy, made from the text of Meadow's full spec."""
    spec = filter_spec(load_yaml(source))
    info = spec.get("info", {})
    if isinstance(info.get("description"), str):
        info["description"] = drop_sections(info["description"])
    clean_examples(spec)
    spec = synthesize(neutralize(spec))
    source_line = f"# Made from the Meadow API spec at commit {commit}.\n" if commit else ""
    return HEADER + source_line + synthesize_datetimes(fix(dump_yaml(spec)))


def check(text: str) -> list[str]:
    """Every value in the finished copy that fails the provenance check, the
    synthetic example patterns or the made-up id rules."""
    problems = [f"provenance: {m.group(0)!r}" for m in PROVENANCE.finditer(text)]
    problems += [f"example: {v}" for v in synthetic_violations(load_yaml(text))]
    for n, line in enumerate(text.splitlines(), 1):
        for rule in RULES:
            problems += [
                f"line {n}: {rule.name} {m.group(0)!r}" for m in rule.pattern.finditer(line) if is_real(rule, m)
            ]
    return problems


def source_commit(spec: Path) -> str | None:
    """The git commit of the folder that holds ``spec``, or None outside a git checkout."""
    res = subprocess.run(
        ["git", "-C", str(spec.resolve().parent), "rev-parse", "HEAD"], capture_output=True, text=True, check=False
    )
    value = res.stdout.strip()
    return value if res.returncode == 0 and re.fullmatch(r"[0-9a-f]{40}", value) else None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("spec", type=Path, help="Meadow's full openapi.yaml")
    parser.add_argument("--commit", help="the API commit the spec came from (40 hex digits)")
    parser.add_argument("--no-generate", action="store_true", help="write openapi.yaml only")
    parser.add_argument("--output", type=Path, default=OUT, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    if not args.spec.is_file():
        print(f"update_spec: no file at {args.spec}", file=sys.stderr)
        return 2
    commit = args.commit or source_commit(args.spec)
    if commit is not None and not re.fullmatch(r"[0-9a-f]{40}", commit):
        print("update_spec: --commit must be a full 40-digit commit id", file=sys.stderr)
        return 2
    text = spec_text(args.spec.read_text(encoding="utf-8"), commit)
    problems = check(text)
    if problems:
        for line in problems[:50]:
            print(f"update_spec: {line}", file=sys.stderr)
        print(f"update_spec: {len(problems)} values do not look made up; nothing written", file=sys.stderr)
        return 1
    args.output.write_text(text, encoding="utf-8")
    print(f"update_spec: wrote {args.output.name}" + (f" from commit {commit}" if commit else ""), flush=True)
    if args.no_generate:
        return 0
    for cmd in (["scripts/generate"], [sys.executable, "scripts/make_sync.py"]):
        if subprocess.run(cmd, cwd=ROOT, check=False).returncode != 0:
            print(f"update_spec: {' '.join(cmd)} failed", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
