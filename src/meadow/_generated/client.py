"""Not a network client. Use `meadow.Meadow` or `meadow.AsyncMeadow`.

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
