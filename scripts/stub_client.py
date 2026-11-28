#!/usr/bin/env python3
"""Replace the generated network client with one that cannot be built.

openapi-python-client writes `client.py` with `Client` and
`AuthenticatedClient`, which make requests on their own: no https check,
redirects as httpx defaults, the token in their attributes. The SDK sends
every request through `meadow.Meadow`, which applies the safety rules, and
uses the generated endpoint modules only to build requests and parse
answers. So the generated classes are replaced by stubs that raise, and the
generated `sync`, `asyncio` and `*_detailed` functions cannot be called with
a real client. Run by scripts/generate after the generator.

Usage: stub_client.py <generated package dir>
"""

from __future__ import annotations

import sys
from pathlib import Path

STUB = '''"""Not a network client. Use `meadow.Meadow` or `meadow.AsyncMeadow`.

The generated client that used to live here is replaced at generation time
(scripts/stub_client.py), so every request goes through the SDK's client and
its safety rules: https only, no redirects, retries, redacted errors.
"""

from typing import Any, NoReturn


def _refuse(*_: Any, **__: Any) -> NoReturn:
    raise TypeError("meadow._generated has no network client; use meadow.Meadow or meadow.AsyncMeadow")


class Client:
    raise_on_unexpected_status: bool = False

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        _refuse()


class AuthenticatedClient(Client):
    pass
'''


def main(root: Path) -> int:
    (root / "client.py").write_text(STUB, encoding="utf-8")
    init = root / "__init__.py"
    text = init.read_text(encoding="utf-8")
    if "from .client import" not in text:
        raise SystemExit("stub_client: the generated __init__.py no longer imports .client; check the generator")
    print("stub_client: replaced client.py")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
