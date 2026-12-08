#!/usr/bin/env python3
"""Make every generated enum accept a value it does not list.

openapi-python-client writes each enum as a `StrEnum`, and reading an answer
calls `MachineStatus(value)`, which raises ValueError on a value the spec
did not list when the SDK was generated. Meadow adds enum values without
notice (a machine `status` of `paused` broke 0.1.0), so an answer with a new
value must still parse. This script, run by scripts/generate after the
generator, writes `open_enum.py` with `OpenStrEnum`, a `StrEnum` whose
`_missing_` turns any other string into a member that is not listed, and
makes every generated enum a subclass of it. The new member compares equal
to its string and `to_dict()` sends it back unchanged. A value that is not
a string still raises ValueError.

Usage: open_enums.py <generated package dir>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

MODULE = '''"""The base of every generated enum. Written by scripts/open_enums.py."""

from enum import StrEnum
from typing import Any


class OpenStrEnum(StrEnum):
    """A ``StrEnum`` that also takes a string it does not list.

    ``MachineStatus("hibernating")`` gives a member whose ``value`` is
    ``"hibernating"`` and that equals that string, so an answer from a newer
    Meadow still parses. It is not one of the listed members: compare
    ``status == "hibernating"`` or ``status.value``. A value that is not a
    string raises ValueError, as it does for any enum.
    """

    @classmethod
    def _missing_(cls, value: object) -> Any:
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = "UNKNOWN"
        member._value_ = value
        return member
'''

IMPORT = re.compile(r"^from enum import StrEnum\n", re.M)
BASE = re.compile(r"^class (?P<name>\w+)\(StrEnum\):$", re.M)


def open_enum(text: str, filename: str) -> str:
    if not BASE.search(text):
        return text
    if len(BASE.findall(text)) != 1 or len(IMPORT.findall(text)) != 1:
        raise SystemExit(f"open_enums: {filename} is not one StrEnum with one import")
    text = IMPORT.sub("from ..open_enum import OpenStrEnum\n", text)
    return BASE.sub(lambda m: f"class {m.group('name')}(OpenStrEnum):", text)


def main(root: Path) -> int:
    (root / "open_enum.py").write_text(MODULE, encoding="utf-8")
    changed = 0
    for path in sorted((root / "models").glob("*.py")):
        text = path.read_text(encoding="utf-8")
        new = open_enum(text, path.name)
        if new != text:
            path.write_text(new, encoding="utf-8")
            changed += 1
    leftover = [p.name for p in sorted(root.rglob("*.py")) if "(StrEnum)" in p.read_text(encoding="utf-8")]
    if leftover != ["open_enum.py"]:
        raise SystemExit(f"open_enums: enums left closed: {leftover}")
    print(f"open_enums: {changed} files")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
