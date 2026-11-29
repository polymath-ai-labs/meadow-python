#!/usr/bin/env python3
"""Give every generated model a ``_request_id`` field.

The client fills it with the ``x-request-id`` header of the answer the model
was read from, so a caller can quote the id of a call that succeeded. It is
None on a model built any other way, such as a nested object. It is left out
of ``repr()``, equality, ``to_dict()`` and the constructor, so requests and
responses are unchanged. Run by scripts/generate after the generator.

Usage: add_request_id.py <generated package dir>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ADDITIONAL = re.compile(
    r"^(?P<line>    additional_properties: dict\[str, [^\]]+\] = _attrs_field\([^\n]*\))$",
    re.M,
)
FIELD = "    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)"


def add(text: str, filename: str) -> str:
    if FIELD in text:
        return text
    found = ADDITIONAL.findall(text)
    if not found:
        return text
    if len(found) != 1:
        raise SystemExit(f"add_request_id: {filename} has {len(found)} model classes; expected 1")
    return ADDITIONAL.sub(lambda m: m.group("line") + "\n" + FIELD, text)


def main(root: Path) -> int:
    changed = 0
    for path in sorted((root / "models").glob("*.py")):
        text = path.read_text(encoding="utf-8")
        new = add(text, path.name)
        if new != text:
            path.write_text(new, encoding="utf-8")
            changed += 1
    print(f"add_request_id: {changed} files")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
