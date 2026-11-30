"""Shared test helpers. Every test talks to an in-process fake through
httpx's MockTransport. No test reaches the network, except the contract
test, which runs only with MEADOW_API_KEY set and MEADOW_CONTRACT_TEST=1."""

from __future__ import annotations

import importlib.util
import json
import sys
from collections.abc import Callable
from pathlib import Path
from types import ModuleType
from typing import Any

import httpx2 as httpx
import pytest

import meadow

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).parent / "fixtures"
BASE_URL = "https://meadow.test"
API_KEY = "mdw_test_0000000000000000"


def fixture(name: str) -> Any:
    """The parsed JSON file ``tests/fixtures/<name>``."""
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def load_script(name: str) -> ModuleType:
    """Import ``scripts/<name>.py``, which is not a package, as a module."""
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def reply(status: int, body: Any = None, headers: dict[str, str] | None = None) -> httpx.Response:
    """An answer with a request id: no body, raw bytes or text, or JSON."""
    headers = {"x-request-id": "req_000000000000000000000001", **(headers or {})}
    if body is None:
        return httpx.Response(status, headers=headers)
    if isinstance(body, bytes | str):
        return httpx.Response(status, content=body, headers=headers)
    return httpx.Response(status, json=body, headers=headers)


class Recorder:
    """A fake server that gives each request the next of ``replies``, in
    order, and keeps the requests it received in ``requests``.

    A reply is a response, a function of the request, or an exception to
    raise as a transport error. A request past the last reply fails the test.
    """

    def __init__(self, *replies: httpx.Response | Callable[[httpx.Request], httpx.Response] | Exception) -> None:
        self.replies = list(replies)
        self.requests: list[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        request.read()
        self.requests.append(request)
        if not self.replies:
            raise AssertionError(f"unexpected request {request.method} {request.url}")
        answer = self.replies.pop(0)
        if isinstance(answer, Exception):
            raise answer
        if callable(answer) and not isinstance(answer, httpx.Response):
            return answer(request)
        return answer


@pytest.fixture
def no_sleep(monkeypatch: pytest.MonkeyPatch) -> list[float]:
    """Make retry waits instant, and record how long each would have been."""
    slept: list[float] = []
    monkeypatch.setattr("meadow._sync_api.time.sleep", slept.append)

    async def fake_async_sleep(seconds: float) -> None:
        slept.append(seconds)

    monkeypatch.setattr("meadow._async_api.asyncio.sleep", fake_async_sleep)
    return slept


def client_for(recorder: Recorder, **options: Any) -> meadow.Meadow:
    """A sync client that sends to ``recorder``."""
    http = httpx.Client(transport=httpx.MockTransport(recorder))
    return meadow.Meadow(api_key=API_KEY, base_url=BASE_URL, http_client=http, **options)


def async_client_for(recorder: Recorder, **options: Any) -> meadow.AsyncMeadow:
    """An async client that sends to ``recorder``."""

    async def handler(request: httpx.Request) -> httpx.Response:
        await request.aread()
        return recorder(request)

    http = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    return meadow.AsyncMeadow(api_key=API_KEY, base_url=BASE_URL, http_client=http, **options)
