"""Shared test helpers. Every test talks to an in-process fake through
httpx's MockTransport. No test reaches the network, except the contract test,
which is skipped without MEADOW_API_KEY."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest

import meadow

FIXTURES = Path(__file__).parent / "fixtures"
BASE_URL = "https://meadow.test"
API_KEY = "mdw_test_0000000000000000"


def fixture(name: str) -> Any:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def reply(status: int, body: Any = None, headers: dict[str, str] | None = None) -> httpx.Response:
    headers = {"x-request-id": "req_000000000000000000000001", **(headers or {})}
    if body is None:
        return httpx.Response(status, headers=headers)
    if isinstance(body, bytes | str):
        return httpx.Response(status, content=body, headers=headers)
    return httpx.Response(status, json=body, headers=headers)


class Recorder:
    """A fake server: a list of handlers, one per expected request, and the
    requests it received."""

    def __init__(self, *replies: httpx.Response | Callable[[httpx.Request], httpx.Response] | Exception) -> None:
        self.replies = list(replies)
        self.requests: list[httpx.Request] = []

    def __call__(self, request: httpx.Request) -> httpx.Response:
        request.read()
        self.requests.append(request)
        if not self.replies:
            raise AssertionError(f"unexpected request {request.method} {request.url}")
        nxt = self.replies.pop(0)
        if isinstance(nxt, Exception):
            raise nxt
        if callable(nxt) and not isinstance(nxt, httpx.Response):
            return nxt(request)
        return nxt


@pytest.fixture
def no_sleep(monkeypatch: pytest.MonkeyPatch) -> list[float]:
    slept: list[float] = []
    monkeypatch.setattr("meadow._sync_api.time.sleep", slept.append)

    async def fake_async_sleep(seconds: float) -> None:
        slept.append(seconds)

    monkeypatch.setattr("meadow._async_api.asyncio.sleep", fake_async_sleep)
    return slept


def client_for(recorder: Recorder, **options: Any) -> meadow.Meadow:
    http = httpx.Client(transport=httpx.MockTransport(recorder))
    return meadow.Meadow(api_key=API_KEY, base_url=BASE_URL, http_client=http, **options)


def async_client_for(recorder: Recorder, **options: Any) -> meadow.AsyncMeadow:
    async def handler(request: httpx.Request) -> httpx.Response:
        await request.aread()
        return recorder(request)

    http = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    return meadow.AsyncMeadow(api_key=API_KEY, base_url=BASE_URL, http_client=http, **options)
