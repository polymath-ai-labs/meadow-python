#!/usr/bin/env python3
"""Write src/meadow/_sync_api.py from src/meadow/_async_api.py.

The sync client is the async one with the awaits taken out, so the two
cannot drift. Edit _async_api.py, then run: python3 scripts/make_sync.py
`--check` exits 1 when the committed file is stale (the tests run it).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "src" / "meadow" / "_async_api.py"
TARGET = ROOT / "src" / "meadow" / "_sync_api.py"

HEADER = (
    '"""The sync client. Made from ``_async_api.py`` by ``scripts/make_sync.py``.\n'
    'Do not edit: edit ``_async_api.py`` and run the script."""\n'
)

WORDS = [
    ("AsyncCursorPage", "SyncCursorPage"),
    ("_deadline.achunks(", "_deadline.chunks("),
    ("AsyncIterator", "Iterator"),
    ("httpx.AsyncClient", "httpx.Client"),
    ("asyncio.sleep", "time.sleep"),
    ("__aenter__", "__enter__"),
    ("__aexit__", "__exit__"),
    ("__aiter__", "__iter__"),
    (".aiter_lines()", ".iter_lines()"),
    (".aiter_bytes()", ".iter_bytes()"),
    (".aread()", ".read()"),
    (".aclose()", ".close()"),
    ("``async with``", "``with``"),
    ("``async for``", "``for``"),
    ("async with ", "with "),
    ("async for ", "for "),
    ("async def ", "def "),
    ("await ", ""),
]


def convert(text: str) -> str:
    body = text.split('"""', 2)[2].lstrip("\n")
    body = body.replace("import asyncio\n", "")
    for old, new in WORDS:
        body = body.replace(old, new)
    body = re.sub(r"\b(_?)Async([A-Z]\w*)", r"\1\2", body)
    return HEADER + "\n" + body


def main(argv: list[str]) -> int:
    want = convert(SOURCE.read_text(encoding="utf-8"))
    if "--check" in argv:
        if not TARGET.exists() or TARGET.read_text(encoding="utf-8") != want:
            print(f"{TARGET.relative_to(ROOT)} is stale: run python3 scripts/make_sync.py", file=sys.stderr)
            return 1
        return 0
    TARGET.write_text(want, encoding="utf-8")
    print(f"wrote {TARGET.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
