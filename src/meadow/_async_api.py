"""The async client. ``_sync_api.py`` is made from this file by
``scripts/make_sync.py``: edit this one, then run the script."""

from __future__ import annotations

import asyncio
import ipaddress
import os
import time
import urllib.parse
from collections.abc import AsyncIterator, Callable, Mapping, Sequence
from types import TracebackType
from typing import Any, Generic, TypeVar, cast

import httpx2 as httpx

from . import _deadline
from . import _operations as ops
from ._exceptions import (
    MAX_ERROR_BODY,
    APIConnectionError,
    APITimeoutError,
    ExecStreamError,
    MeadowError,
    ResponseTooLargeError,
    origin,
    safe_text,
    status_error,
    stream_error,
    transport_error,
)
from ._generated.models import Exec, ExecResult
from ._generated.models import Sandbox as SandboxObject
from ._operations import NOT_GIVEN, Call, Timeout, parse_response
from ._retry import DEFAULT_MAX_RETRIES, backoff, delay_before_retry, retries_status
from ._streaming import KNOWN_EVENTS, ExecEvent, LineReader, SSEDecoder, StreamTooLarge
from ._version import __version__

T = TypeVar("T")
DEFAULT_BASE_URL = "https://api.usemeadow.ai"
DEFAULT_MAX_RESPONSE_BYTES = 32 << 20
DEFAULT_MAX_DOWNLOAD_BYTES = 2 << 30
_ENDED = frozenset({"failed", "terminated", "terminating"})


class _Secret:
    """Holds the API key so that ``repr``, ``vars()`` of the client and a
    serializer that walks attributes see ``[redacted]``, and pickling fails."""

    __slots__ = ("_value",)

    def __init__(self, value: str) -> None:
        self._value = value

    @property
    def value(self) -> str:
        return self._value

    def __repr__(self) -> str:
        return "[redacted]"

    __str__ = __repr__

    def __reduce__(self) -> Any:
        raise TypeError("the Meadow API key cannot be pickled")


async def _body_chunks(
    response: httpx.Response, *, limit: int | None, deadline: float | None, truncate: bool = False
) -> AsyncIterator[bytes]:
    """The one reader of response bodies: every success answer, error
    answer, stream and download goes through it. It yields decompressed
    chunks, counts them against ``limit`` (ResponseTooLargeError, or a quiet
    stop with ``truncate``), ends a read that stalls past ``deadline``
    (APITimeoutError, see ``_deadline``), turns transport errors into the
    SDK's fixed-message errors, and closes the response when it ends. A
    failure to close never replaces the error that is already on its way."""
    request = response.request
    size = 0
    inner = response.aiter_bytes()
    try:
        declared = response.headers.get("content-length")
        compressed = "content-encoding" in response.headers
        if limit is not None and not truncate and declared and declared.isdigit() and not compressed:
            if int(declared) > limit:
                raise ResponseTooLargeError(f"response larger than {limit} bytes", request=request)
        async for chunk in _deadline.achunks(inner, deadline, response):
            if limit is not None and size + len(chunk) > limit:
                if truncate:
                    yield chunk[: limit - size]
                    return
                raise ResponseTooLargeError(f"response larger than {limit} bytes", request=request)
            size += len(chunk)
            yield chunk
    except _deadline.DeadlinePassed:
        raise APITimeoutError(request=request) from None
    except httpx.TransportError as err:
        raise transport_error(err, request=request, timed_out=isinstance(err, httpx.TimeoutException)) from None
    finally:
        # The response first, so the body iterators find it closed and do not
        # close the transport stream a second time when they are finalized.
        await _close_quietly(response)
        try:
            await cast(Any, inner).aclose()
        except Exception:  # noqa: BLE001 - cleanup only
            pass


async def _close_quietly(response: httpx.Response) -> None:
    """Close a response. A close that fails is ignored: the body was read or
    an error is already being raised, and a cleanup error must not replace it."""
    try:
        await response.aclose()
    except Exception:  # noqa: BLE001 - cleanup only
        pass


def _settings(api_key: str | None, base_url: str | None, allow_insecure_http: bool) -> tuple[str, str]:
    api_key = api_key or os.environ.get("MEADOW_API_KEY")
    if not api_key:
        raise MeadowError(
            "The api_key client option must be set either by passing api_key to the client"
            " or by setting the MEADOW_API_KEY environment variable"
        )
    base_url = base_url or os.environ.get("MEADOW_BASE_URL") or DEFAULT_BASE_URL
    return api_key, check_base_url(base_url, allow_insecure_http)


def _loopback(host: str) -> bool:
    if host == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def check_base_url(base_url: str, allow_insecure_http: bool = False) -> str:
    """The base URL without a trailing slash, or MeadowError when it could
    leak the key: a scheme other than https (http is allowed for a loopback
    host, or with allow_insecure_http), a user name or password, a query or a
    fragment."""
    try:
        url = urllib.parse.urlsplit(base_url)
        _ = url.hostname, url.port
    except ValueError:
        raise MeadowError(f"base_url is not a valid URL; use one such as {DEFAULT_BASE_URL}") from None
    if url.scheme not in ("https", "http") or not url.hostname:
        raise MeadowError(f"base_url must be an https URL with a host, such as {DEFAULT_BASE_URL}")
    if url.username is not None or url.password is not None:
        raise MeadowError("base_url must not hold a user name or password")
    if url.query or url.fragment or base_url.rstrip().endswith(("?", "#")):
        raise MeadowError("base_url must not have a query or a fragment")
    if url.scheme == "http" and not (allow_insecure_http or _loopback(url.hostname)):
        raise MeadowError(
            "base_url uses http, which would send your key unencrypted. Use https, a loopback host,"
            " or pass allow_insecure_http=True for local development"
        )
    return base_url.rstrip("/")


class AsyncMeadow:
    """A client for Meadow's own API: sandboxes, images, projects, keys,
    provider keys and usage.

    For model calls, use the official OpenAI or Anthropic SDK with
    ``base_url`` set to Meadow's address and your Meadow key.

    ``api_key`` defaults to ``MEADOW_API_KEY`` and is required. ``base_url``
    defaults to ``MEADOW_BASE_URL``, then ``https://api.usemeadow.ai``.
    """

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | None = None,
        timeout: float | None = ops.DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        http_client: httpx.AsyncClient | None = None,
        allow_insecure_http: bool = False,
        max_response_bytes: int = DEFAULT_MAX_RESPONSE_BYTES,
        max_download_bytes: int = DEFAULT_MAX_DOWNLOAD_BYTES,
    ) -> None:
        key, self.base_url = _settings(api_key, base_url, allow_insecure_http)
        self._key = _Secret(key)
        self.timeout = timeout
        self.max_retries = max_retries
        self.max_response_bytes = max_response_bytes
        self.max_download_bytes = max_download_bytes
        self._headers = {
            "User-Agent": f"meadow-python/{__version__}",
            "Accept": "application/json",
            **(default_headers or {}),
        }
        self._owns_http = http_client is None
        self._http = http_client or httpx.AsyncClient(follow_redirects=False)
        self.sandboxes = AsyncSandboxes(self)
        self.images = AsyncImages(self)
        self.projects = AsyncProjects(self)
        self.keys = AsyncKeys(self)
        self.provider_keys = AsyncProviderKeys(self)
        self.usage = AsyncUsage(self)
        self.budgets = AsyncBudgets(self)
        self.audit_logs = AsyncAuditLogs(self)

    @property
    def api_key(self) -> str:
        """The API key. It is kept out of ``repr``, ``vars()`` and pickling."""
        return self._key.value

    def __repr__(self) -> str:
        return f"{type(self).__name__}(base_url={origin(self.base_url)!r}, api_key='[redacted]')"

    def __reduce__(self) -> Any:
        raise TypeError(f"{type(self).__name__} cannot be pickled: it holds an API key")

    async def close(self) -> None:
        """Close the connection pool. A client passed in as ``http_client`` is left open."""
        if self._owns_http:
            await self._http.aclose()

    async def __aenter__(self) -> AsyncMeadow:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: TracebackType | None
    ) -> None:
        await self.close()

    def _timeout(self, call: Call[Any], deadline: float | None) -> httpx.Timeout:
        seconds = self.timeout if isinstance(call.timeout, ops.NotGiven) else call.timeout
        if call.stream and not call.download:
            return httpx.Timeout(connect=10.0, read=None, write=seconds, pool=seconds)
        if deadline is not None:
            seconds = max(0.001, deadline - time.monotonic())
        return httpx.Timeout(seconds)

    def _request(self, call: Call[Any], deadline: float | None = None) -> httpx.Request:
        return self._http.build_request(
            call.method,
            self.base_url + call.path,
            params=call.params or None,
            json=call.json if call.content is None else None,
            content=call.content,
            headers={**self._headers, **call.headers, "Authorization": f"Bearer {self._key.value}"},
            timeout=self._timeout(call, deadline),
        )

    def _deadline(self, call: Call[Any]) -> float | None:
        """The monotonic time by which a call that is not a stream must be
        done: every attempt, every wait between attempts and every read."""
        seconds = self.timeout if isinstance(call.timeout, ops.NotGiven) else call.timeout
        if call.stream or seconds is None:
            return None
        return time.monotonic() + seconds

    async def _read_bounded(self, response: httpx.Response, call: Call[Any], deadline: float | None) -> httpx.Response:
        """Read a success answer whole through ``_body_chunks``, bounded by
        ``max_response_bytes`` (``max_download_bytes`` for a file) and the
        call's deadline. Returns a response that holds the bytes."""
        limit = self.max_download_bytes if call.download else self.max_response_bytes
        chunks = [chunk async for chunk in _body_chunks(response, limit=limit, deadline=deadline)]
        headers = [
            (k, v) for k, v in response.headers.multi_items() if k.lower() not in ("content-encoding", "content-length")
        ]
        return httpx.Response(response.status_code, headers=headers, content=b"".join(chunks), request=response.request)

    async def _read_error_body(self, response: httpx.Response, deadline: float | None) -> bytes:
        """The first MAX_ERROR_BODY bytes of an error answer, read through
        ``_body_chunks`` within the call's deadline. A cut connection ends the
        read with what arrived."""
        raw = b""
        try:
            async for chunk in _body_chunks(response, limit=MAX_ERROR_BODY, deadline=deadline, truncate=True):
                raw += chunk
        except APITimeoutError:
            raise
        except APIConnectionError:
            pass
        return raw

    async def _wait_before_retry(self, delay: float, deadline: float | None) -> bool:
        """Sleep before the next attempt, unless the wait would pass the call's
        deadline: then return False and the caller raises what it has."""
        if deadline is not None and time.monotonic() + delay >= deadline:
            return False
        await asyncio.sleep(delay)
        return True

    async def _send(self, call: Call[Any]) -> httpx.Response:
        """Send with the retry rules of ``meadow._retry``, all within one
        deadline. A stream comes back open: the caller closes it."""
        attempt = 0
        deadline = self._deadline(call)
        while True:
            request = self._request(call, deadline)
            can_retry = attempt < self.max_retries
            try:
                response = await self._http.send(request, stream=True, follow_redirects=False)
            except httpx.TransportError as err:
                timed_out = isinstance(err, httpx.TimeoutException)
                never_sent = isinstance(err, httpx.ConnectTimeout | httpx.ConnectError)
                if (
                    can_retry
                    and (call.safe or never_sent)
                    and await self._wait_before_retry(backoff(attempt), deadline)
                ):
                    attempt += 1
                    continue
                raise transport_error(err, request=request, timed_out=timed_out) from None
            if response.status_code < 300:
                if not call.stream:
                    return await self._read_bounded(response, call, deadline)
                return response
            raw = await self._read_error_body(response, deadline)
            error = status_error(response, raw, secret=(self.api_key, *ops.request_values(call)))
            if can_retry and retries_status(response.status_code, error.code, response.headers, call.safe):
                delay = delay_before_retry(attempt, response.headers)
                if delay is not None and await self._wait_before_retry(delay, deadline):
                    attempt += 1
                    continue
            raise error

    async def _run(self, call: Call[T]) -> T:
        response = await self._send(call)
        return parse_response(call, response)


class AsyncCursorPage(Generic[T]):
    """One page of a list. ``data``, ``has_more`` and ``next_cursor`` are the
    API's fields. Iterating with ``async for`` yields every item on this page
    and the pages after it."""

    def __init__(
        self,
        data: list[T],
        has_more: bool,
        next_cursor: str | None,
        fetch: Callable[[str], Any] | None,
        wrap: Callable[[Any], T] | None = None,
    ) -> None:
        self.data = data
        self.has_more = has_more
        self.next_cursor = next_cursor
        self._fetch = fetch
        self._wrap = wrap

    def has_next_page(self) -> bool:
        return bool(self.has_more and self.next_cursor and self._fetch)

    async def get_next_page(self) -> AsyncCursorPage[T]:
        if not self.has_next_page():
            raise MeadowError("no next page: has_more is false")
        assert self._fetch is not None and self.next_cursor is not None
        return cast(AsyncCursorPage[T], await self._fetch(self.next_cursor))

    async def iter_pages(self) -> AsyncIterator[AsyncCursorPage[T]]:
        page: AsyncCursorPage[T] = self
        while True:
            yield page
            if not page.has_next_page():
                return
            page = await page.get_next_page()

    async def __aiter__(self) -> AsyncIterator[T]:
        async for page in self.iter_pages():
            for item in page.data:
                yield item


def _page(
    result: Any, fetch: Callable[[str], Any] | None, wrap: Callable[[Any], T] | None = None
) -> AsyncCursorPage[T]:
    cursor = getattr(result, "next_cursor", None)
    cursor = cursor if isinstance(cursor, str) else None
    has_more = bool(getattr(result, "has_more", False))
    items = list(result.data)
    if wrap is not None:
        items = [wrap(item) for item in items]
    return AsyncCursorPage(items, has_more, cursor, fetch)


class AsyncSandbox:
    """A sandbox and the calls that act on it.

    Fields of the API object (``id``, ``status``, ``provider``, ...) read
    through to ``data``, the generated ``Sandbox`` model. ``async with`` deletes
    the sandbox on exit.
    """

    def __init__(self, client: AsyncMeadow, data: SandboxObject) -> None:
        self._client = client
        self.data = data

    def __getattr__(self, name: str) -> Any:
        return getattr(self.data, name)

    def __repr__(self) -> str:
        return f"AsyncSandbox(id={self.data.id!r}, status={_status(self.data)!r})"

    @property
    def id(self) -> str:
        return self.data.id

    @property
    def status(self) -> str:
        return _status(self.data)

    async def refresh(self) -> AsyncSandbox:
        """Read the sandbox again and update ``data``."""
        self.data = await self._client._run(ops.sandboxes_get(self.id, timeout=NOT_GIVEN))
        return self

    async def wait_running(self, *, timeout: float = 600.0, interval: float = 2.0) -> AsyncSandbox:
        """Poll until the sandbox runs. Raises when it ends as ``failed`` or
        ``terminated``, or when ``timeout`` seconds pass."""
        deadline = time.monotonic() + timeout
        while True:
            if self.status == "running":
                return self
            if self.status in _ENDED:
                raise MeadowError(safe_text(f"the sandbox is {self.status}: {_failure(self.data)}"))
            if time.monotonic() >= deadline:
                raise MeadowError(safe_text(f"the sandbox is still {self.status} after the wait ended"))
            await asyncio.sleep(interval)
            await self.refresh()

    async def exec(
        self,
        command: str | Sequence[str],
        *,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        timeout_seconds: int | None = None,
        timeout: Timeout = NOT_GIVEN,
    ) -> ExecResult:
        """Run a command and wait for it. A string runs through ``sh -c``; a
        list runs as given. Returns ``exit_code``, ``stdout``, ``stderr``."""
        return await self._client.sandboxes.exec(
            self.id, command, cwd=cwd, env=env, user=user, timeout_seconds=timeout_seconds, timeout=timeout
        )

    def exec_stream(
        self,
        command: str | Sequence[str],
        *,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        timeout_seconds: int | None = None,
    ) -> AsyncIterator[ExecEvent]:
        """Run a command and yield its output as it comes: ``stdout`` and
        ``stderr`` events, then one ``exit`` event."""
        return self._client.sandboxes.exec_stream(
            self.id, command, cwd=cwd, env=env, user=user, timeout_seconds=timeout_seconds
        )

    async def upload_file(self, path: str, data: bytes | str | Any) -> None:
        """Write ``data`` to ``path`` in the sandbox."""
        await self._client.sandboxes.upload_file(self.id, path, data)

    async def download_file(self, path: str) -> bytes:
        """Read the file at ``path`` in the sandbox."""
        return await self._client.sandboxes.download_file(self.id, path)

    async def download_file_to(self, path: str, destination: Any) -> int:
        """Write the file at ``path`` to ``destination``, a binary file object, without holding it in memory."""
        return await self._client.sandboxes.download_file_to(self.id, path, destination)

    async def delete(self) -> None:
        """Delete the sandbox. Meadow finishes the teardown in the background
        when the vendor is slow. A sandbox that is already gone is not an error."""
        result = await self._client.sandboxes.delete(self.id)
        if result is not None:
            self.data = result.data

    async def __aenter__(self) -> AsyncSandbox:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: TracebackType | None
    ) -> None:
        await self.delete()


def _status(data: Any) -> str:
    status = getattr(data, "status", None)
    return getattr(status, "value", status) or ""


def _failure(data: Any) -> str:
    reason = getattr(data, "failure_reason", None)
    return str(getattr(reason, "value", reason) or "no failure_reason")


class _AsyncResource:
    def __init__(self, client: AsyncMeadow) -> None:
        self._client = client


class AsyncSandboxes(_AsyncResource):
    async def create(
        self,
        *,
        image: str | None = None,
        image_id: str | None = None,
        name: str | None = None,
        resources: Mapping[str, Any] | None = None,
        env: Mapping[str, str] | None = None,
        timeout_seconds: int | None = None,
        idle_timeout_seconds: int | None = None,
        ports: Sequence[int] | None = None,
        ssh: bool | None = None,
        network: Mapping[str, Any] | None = None,
        provider: Mapping[str, Any] | None = None,
        labels: Mapping[str, str] | None = None,
        registry_auth: Mapping[str, Any] | None = None,
        webhook_url: str | None = None,
        wait: bool = False,
        wait_timeout_seconds: int | None = None,
        idempotency_key: str | None = None,
        extra_headers: Mapping[str, str] | None = None,
        extra_body: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
    ) -> AsyncSandbox:
        """Create a sandbox. With ``wait=True`` Meadow holds the call until the
        sandbox is ``running`` or ``failed``. Read ``status`` either way: a
        failed sandbox says why in ``failure_reason`` and ``attempts``."""
        body = {
            "image": image,
            "image_id": image_id,
            "name": name,
            "resources": dict(resources) if resources else None,
            "env": dict(env) if env else None,
            "timeout_seconds": timeout_seconds,
            "idle_timeout_seconds": idle_timeout_seconds,
            "ports": list(ports) if ports else None,
            "ssh": ssh,
            "network": dict(network) if network else None,
            "provider": dict(provider) if provider else None,
            "labels": dict(labels) if labels else None,
            "registry_auth": dict(registry_auth) if registry_auth else None,
            "webhook_url": webhook_url,
        }
        call = ops.sandboxes_create(
            body=body,
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
            timeout=timeout,
            extra_headers=extra_headers,
            extra_body=extra_body,
        )
        return AsyncSandbox(self._client, await self._client._run(call))

    async def get(self, sandbox_id: str, *, timeout: Timeout = NOT_GIVEN) -> AsyncSandbox:
        return AsyncSandbox(self._client, await self._client._run(ops.sandboxes_get(sandbox_id, timeout=timeout)))

    async def list(
        self,
        *,
        status: str | None = None,
        label: Sequence[str] | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: Timeout = NOT_GIVEN,
    ) -> AsyncCursorPage[AsyncSandbox]:
        """One page of sandboxes, newest first. ``async for`` over the page
        yields every sandbox and fetches later pages as it goes."""

        async def fetch(next_cursor: str) -> AsyncCursorPage[AsyncSandbox]:
            return await self.list(status=status, label=label, limit=limit, cursor=next_cursor, timeout=timeout)

        call = ops.sandboxes_list(status=status, label=label, limit=limit, cursor=cursor, timeout=timeout)
        return _page(await self._client._run(call), fetch, lambda data: AsyncSandbox(self._client, data))

    async def update_network(
        self, sandbox_id: str, network: Mapping[str, Any] | None, *, timeout: Timeout = NOT_GIVEN
    ) -> AsyncSandbox:
        """Replace the network rules of a running sandbox. ``None`` opens the network."""
        call = ops.sandboxes_update(sandbox_id, network=network, timeout=timeout)
        return AsyncSandbox(self._client, await self._client._run(call))

    async def delete(self, sandbox_id: str, *, timeout: Timeout = NOT_GIVEN) -> AsyncSandbox | None:
        """Delete a sandbox. Returns None when it is gone (204), or the sandbox
        in ``terminating`` when the vendor is slow (202). A 404 is not raised:
        the sandbox is already gone."""
        from ._exceptions import NotFoundError

        try:
            data = await self._client._run(ops.sandboxes_delete(sandbox_id, timeout=timeout))
        except NotFoundError:
            return None
        return None if data is None else AsyncSandbox(self._client, data)

    async def exec(
        self,
        sandbox_id: str,
        command: str | Sequence[str],
        *,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        timeout_seconds: int | None = None,
        timeout: Timeout = NOT_GIVEN,
    ) -> ExecResult:
        """Run a command and wait for it to end. It is sent once: a command is
        never run twice by a retry."""
        body = {
            "command": ops.command_body(command),
            "cwd": cwd,
            "env": dict(env) if env else None,
            "user": user,
            "timeout_seconds": timeout_seconds,
        }
        call = ops.sandboxes_exec(sandbox_id, body=body, idempotency_key=None, timeout=timeout)
        return cast(ExecResult, await self._client._run(call))

    async def exec_background(
        self,
        sandbox_id: str,
        command: str | Sequence[str],
        *,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        timeout_seconds: int | None = None,
        stdin: bool | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
    ) -> Exec:
        """Start a command and return at once with its ``id``. Read it with
        ``get_exec``."""
        body = {
            "command": ops.command_body(command),
            "cwd": cwd,
            "env": dict(env) if env else None,
            "user": user,
            "timeout_seconds": timeout_seconds,
            "stdin": stdin,
            "background": True,
        }
        call = ops.sandboxes_exec(sandbox_id, body=body, idempotency_key=idempotency_key, timeout=timeout)
        return cast(Exec, await self._client._run(call))

    async def exec_stream(
        self,
        sandbox_id: str,
        command: str | Sequence[str],
        *,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        timeout_seconds: int | None = None,
    ) -> AsyncIterator[ExecEvent]:
        """Run a command and yield ``stdout`` and ``stderr`` events as they
        come, then one ``exit`` event. Raises ``ExecStreamError`` on an
        ``error`` event or when the stream ends without ``exit``."""
        body = {
            "command": ops.command_body(command),
            "cwd": cwd,
            "env": dict(env) if env else None,
            "user": user,
            "timeout_seconds": timeout_seconds,
        }
        call = ops.sandboxes_exec(sandbox_id, body=body, idempotency_key=None, timeout=None, stream=True)
        response = await self._client._send(call)
        lines = LineReader()
        decoder = SSEDecoder()
        exited = False
        try:
            async for chunk in _body_chunks(response, limit=None, deadline=None):
                for line in lines.feed(chunk):
                    for event in decoder.feed(line):
                        if event.event not in KNOWN_EVENTS:
                            continue
                        exited = _check_event(event, self._client, call) or exited
                        yield event
            for line in lines.flush():
                for event in decoder.feed(line):
                    if event.event in KNOWN_EVENTS:
                        exited = _check_event(event, self._client, call) or exited
                        yield event
            for event in decoder.flush():
                if event.event in KNOWN_EVENTS:
                    exited = _check_event(event, self._client, call) or exited
                    yield event
        except StreamTooLarge as err:
            raise ExecStreamError(err.safe_message) from None
        finally:
            await _close_quietly(response)
        if not exited:
            raise ExecStreamError("the exec stream ended without an exit event")

    async def get_exec(
        self,
        sandbox_id: str,
        exec_id: str,
        *,
        stdout_offset: int | None = None,
        stderr_offset: int | None = None,
        wait_seconds: int | None = None,
        timeout: Timeout = NOT_GIVEN,
    ) -> Exec:
        call = ops.sandboxes_get_exec(
            sandbox_id,
            exec_id,
            stdout_offset=stdout_offset,
            stderr_offset=stderr_offset,
            wait_seconds=wait_seconds,
            timeout=timeout,
        )
        return cast(Exec, await self._client._run(call))

    async def kill_exec(self, sandbox_id: str, exec_id: str, *, timeout: Timeout = NOT_GIVEN) -> Exec:
        return cast(Exec, await self._client._run(ops.sandboxes_kill_exec(sandbox_id, exec_id, timeout=timeout)))

    async def write_stdin(
        self, sandbox_id: str, exec_id: str, data: str, *, close: bool | None = None, timeout: Timeout = NOT_GIVEN
    ) -> None:
        """Send ``data`` to a background command started with ``stdin=True``.
        It is sent once."""
        await self._client._run(ops.sandboxes_write_stdin(sandbox_id, exec_id, data=data, close=close, timeout=timeout))

    async def get_port(self, sandbox_id: str, port: int, *, timeout: Timeout = NOT_GIVEN) -> Any:
        return await self._client._run(ops.sandboxes_get_port(sandbox_id, port, timeout=timeout))

    async def create_ssh_access(self, sandbox_id: str, *, timeout: Timeout = NOT_GIVEN) -> Any:
        return await self._client._run(ops.sandboxes_create_ssh(sandbox_id, timeout=timeout))

    async def upload_file(
        self,
        sandbox_id: str,
        path: str,
        data: bytes | str | Any,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
    ) -> None:
        """Write ``data`` (bytes, text or a binary file object) to ``path``.
        With ``archive="tar"`` the body is a tar stream unpacked into the
        directory ``path``."""
        call = ops.sandboxes_upload_file(sandbox_id, path=path, data=data, archive=archive, timeout=timeout)
        await self._client._run(call)

    async def download_file(
        self, sandbox_id: str, path: str, *, archive: str | None = None, timeout: Timeout = NOT_GIVEN
    ) -> bytes:
        """The bytes of the file at ``path``, held in memory and bounded by
        ``max_download_bytes``. With ``archive="tar"`` a tar stream of the
        directory ``path``. For a large file use ``download_file_to``."""
        call = ops.sandboxes_download_file(sandbox_id, path=path, archive=archive, timeout=timeout)
        return await self._client._run(call)

    async def download_file_to(
        self,
        sandbox_id: str,
        path: str,
        destination: Any,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
    ) -> int:
        """Write the file at ``path`` to ``destination``, a binary file object,
        chunk by chunk without holding it in memory. Returns the number of
        bytes written. Stops with ResponseTooLargeError past
        ``max_download_bytes``; ``timeout`` bounds each read."""
        call = ops.sandboxes_download_file(sandbox_id, path=path, archive=archive, timeout=timeout, stream=True)
        response = await self._client._send(call)
        written = 0
        try:
            async for chunk in _body_chunks(response, limit=self._client.max_download_bytes, deadline=None):
                _write_all(destination, chunk)
                written += len(chunk)
        finally:
            await _close_quietly(response)
        return written


def _write_all(destination: Any, chunk: bytes) -> None:
    """Write all of ``chunk``: a short write is retried with the rest. A
    write that returns no count (None) or takes no bytes is no progress and
    fails the download, and an exception from the writer becomes a
    fixed-message MeadowError with the writer's exception on ``raw_error``."""
    view = memoryview(chunk)
    while view:
        try:
            count = destination.write(view)
        except Exception as err:
            raise _io_error(MeadowError("could not write to the download destination"), err) from None
        if not isinstance(count, int) or isinstance(count, bool) or count <= 0:
            raise MeadowError("the download destination made no progress; the download is incomplete")
        view = view[count:]


def _io_error(error: MeadowError, err: BaseException) -> MeadowError:
    """``error``, a fixed-message error for a local file failure, with the
    raw exception kept on ``raw_error`` and never chained."""
    error.raw_error = err  # type: ignore[attr-defined]
    return error


def _check_event(event: ExecEvent, client: Any, call: Call[Any]) -> bool:
    """True for the exit event. An error event, or an exit event without an
    integer ``exit_code`` from 0 to 255, ends the stream with ExecStreamError.
    The key is read from the client here, so no stream frame holds it."""
    if event.event == "error":
        raise stream_error(event, (client.api_key, *ops.request_values(call)))
    if event.event != "exit":
        return False
    code = event.data.get("exit_code") if isinstance(event.data, dict) else None
    if isinstance(code, bool) or not isinstance(code, int) or not 0 <= code <= 255:
        raise ExecStreamError("the exec stream sent an exit event without a valid exit_code")
    return True


class AsyncImages(_AsyncResource):
    async def create(
        self,
        *,
        dockerfile: str,
        name: str | None = None,
        build_context_id: str | None = None,
        registry_auth: Mapping[str, Any] | None = None,
        rebuild: bool | None = None,
        build_on: Sequence[str] | None = None,
        wait: bool = False,
        wait_timeout_seconds: int | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
    ) -> Any:
        body = {
            "dockerfile": dockerfile,
            "name": name,
            "build_context_id": build_context_id,
            "registry_auth": dict(registry_auth) if registry_auth else None,
            "rebuild": rebuild,
            "build_on": list(build_on) if build_on else None,
        }
        call = ops.images_create(
            body=body,
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
            timeout=timeout,
        )
        return await self._client._run(call)

    async def list(
        self, *, limit: int | None = None, cursor: str | None = None, timeout: Timeout = NOT_GIVEN
    ) -> AsyncCursorPage[Any]:
        async def fetch(next_cursor: str) -> AsyncCursorPage[Any]:
            return await self.list(limit=limit, cursor=next_cursor, timeout=timeout)

        return _page(await self._client._run(ops.images_list(limit=limit, cursor=cursor, timeout=timeout)), fetch)

    async def get(self, image_id: str, *, timeout: Timeout = NOT_GIVEN) -> Any:
        return await self._client._run(ops.images_get(image_id, timeout=timeout))

    async def delete(self, image_id: str, *, timeout: Timeout = NOT_GIVEN) -> Any:
        return await self._client._run(ops.images_delete(image_id, timeout=timeout))

    async def upload_build_context(self, data: bytes | Any, *, timeout: Timeout = NOT_GIVEN) -> Any:
        """Upload a gzipped tar of the files a Dockerfile copies. Pass the
        returned ``id`` as ``build_context_id``."""
        return await self._client._run(ops.images_upload_build_context(data, timeout=timeout))


class AsyncProjects(_AsyncResource):
    async def create(
        self, *, name: str, idempotency_key: str | None = None, timeout: Timeout = NOT_GIVEN, **fields: Any
    ) -> Any:
        """Create a project. Sent once on a 5xx: a retry could make a second one."""
        call = ops.projects_create(body={"name": name, **fields}, idempotency_key=idempotency_key, timeout=timeout)
        return await self._client._run(call)

    async def list(self, *, timeout: Timeout = NOT_GIVEN) -> AsyncCursorPage[Any]:
        return _page(await self._client._run(ops.projects_list(timeout=timeout)), None)

    async def get(self, project_id: str, *, timeout: Timeout = NOT_GIVEN) -> Any:
        return await self._client._run(ops.projects_get(project_id, timeout=timeout))

    async def update(self, project_id: str, *, timeout: Timeout = NOT_GIVEN, **fields: Any) -> Any:
        return await self._client._run(ops.projects_update(project_id, body=fields, timeout=timeout))

    async def delete(self, project_id: str, *, timeout: Timeout = NOT_GIVEN) -> None:
        await self._client._run(ops.projects_delete(project_id, timeout=timeout))


class AsyncKeys(_AsyncResource):
    async def create(
        self,
        *,
        project_id: str,
        name: str,
        scopes: Sequence[str],
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        **fields: Any,
    ) -> Any:
        """Mint a key. ``secret`` is in this response only. Sent once on a 5xx."""
        body = {"project_id": project_id, "name": name, "scopes": list(scopes), **fields}
        return await self._client._run(ops.keys_create(body=body, idempotency_key=idempotency_key, timeout=timeout))

    async def list(
        self,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        include_revoked: bool | None = None,
        include_expired: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
    ) -> AsyncCursorPage[Any]:
        async def fetch(next_cursor: str) -> AsyncCursorPage[Any]:
            return await self.list(
                limit=limit,
                cursor=next_cursor,
                include_revoked=include_revoked,
                include_expired=include_expired,
                timeout=timeout,
            )

        call = ops.keys_list(
            limit=limit,
            cursor=cursor,
            include_revoked=include_revoked,
            include_expired=include_expired,
            timeout=timeout,
        )
        return _page(await self._client._run(call), fetch)

    async def get(self, key_id: str, *, timeout: Timeout = NOT_GIVEN) -> Any:
        return await self._client._run(ops.keys_get(key_id, timeout=timeout))

    async def current(self, *, timeout: Timeout = NOT_GIVEN) -> Any:
        """The key this client authenticates with (``GET /v1/key``)."""
        return await self._client._run(ops.keys_current(timeout=timeout))

    async def update(self, key_id: str, *, timeout: Timeout = NOT_GIVEN, **fields: Any) -> Any:
        return await self._client._run(ops.keys_update(key_id, body=fields, timeout=timeout))

    async def revoke(self, key_id: str, *, timeout: Timeout = NOT_GIVEN) -> None:
        await self._client._run(ops.keys_revoke(key_id, timeout=timeout))

    async def rotate(
        self, key_id: str, *, grace_period_seconds: int | None = None, timeout: Timeout = NOT_GIVEN
    ) -> Any:
        """Replace the key's secret. The new ``secret`` is in this response
        only. ``grace_period_seconds`` keeps the old secret working that long.
        Sent once on a 5xx: a second rotation would replace the new secret."""
        call = ops.keys_rotate(key_id, grace_period_seconds=grace_period_seconds, timeout=timeout)
        return await self._client._run(call)


class AsyncProviderKeys(_AsyncResource):
    async def list(self, *, timeout: Timeout = NOT_GIVEN) -> AsyncCursorPage[Any]:
        return _page(await self._client._run(ops.provider_keys_list(timeout=timeout)), None)

    async def put(
        self,
        provider: str,
        *,
        credentials: Mapping[str, Any],
        project_ids: Sequence[str] | None = None,
        timeout: Timeout = NOT_GIVEN,
    ) -> Any:
        """Store a vendor credential. Meadow checks it with the vendor first and never returns it."""
        body = {"credentials": dict(credentials), "project_ids": list(project_ids) if project_ids else None}
        return await self._client._run(ops.provider_keys_put(provider, body=body, timeout=timeout))

    async def delete(self, provider: str, *, timeout: Timeout = NOT_GIVEN) -> None:
        await self._client._run(ops.provider_keys_delete(provider, timeout=timeout))


class AsyncUsage(_AsyncResource):
    async def get(self, *, timeout: Timeout = NOT_GIVEN, **query: Any) -> Any:
        """Usage totals and series. Query fields: ``from_``, ``to``, ``bucket``,
        ``group_by``, ``project_id``, ``key_id``, ``provider``, ``model``."""
        return await self._client._run(ops.usage_get(query=query, timeout=timeout))

    async def list_requests(
        self, *, limit: int | None = None, cursor: str | None = None, timeout: Timeout = NOT_GIVEN, **query: Any
    ) -> AsyncCursorPage[Any]:
        async def fetch(next_cursor: str) -> AsyncCursorPage[Any]:
            return await self.list_requests(limit=limit, cursor=next_cursor, timeout=timeout, **query)

        call = ops.usage_list_requests(query={"limit": limit, "cursor": cursor, **query}, timeout=timeout)
        return _page(await self._client._run(call), fetch)


class AsyncBudgets(_AsyncResource):
    """The account's budget, or a project's with ``project_id``."""

    async def get(self, *, project_id: str | None = None, timeout: Timeout = NOT_GIVEN) -> Any:
        return await self._client._run(ops.budgets_get(project_id, timeout=timeout))

    async def put(
        self,
        *,
        limit_usd: float,
        reset_interval: str,
        hard_limit: bool | None = None,
        alert_thresholds: Sequence[float] | None = None,
        notification_channel: Mapping[str, Any] | None = None,
        project_id: str | None = None,
        timeout: Timeout = NOT_GIVEN,
    ) -> Any:
        """Set the budget. ``hard_limit=True`` stops spend when it is used up."""
        body: dict[str, Any] = {"limit_usd": limit_usd, "reset_interval": reset_interval}
        if hard_limit is not None:
            body["hard_limit"] = hard_limit
        if alert_thresholds is not None:
            body["alert_thresholds"] = list(alert_thresholds)
        if notification_channel is not None:
            body["notification_channel"] = dict(notification_channel)
        return await self._client._run(ops.budgets_put(project_id, body=body, timeout=timeout))

    async def delete(self, *, project_id: str | None = None, timeout: Timeout = NOT_GIVEN) -> None:
        await self._client._run(ops.budgets_delete(project_id, timeout=timeout))


class AsyncAuditLogs(_AsyncResource):
    async def list(
        self, *, limit: int | None = None, cursor: str | None = None, timeout: Timeout = NOT_GIVEN, **query: Any
    ) -> AsyncCursorPage[Any]:
        """Changes made through the API, newest first. Query fields: ``type``,
        ``project_id``, ``actor_key_id``."""

        async def fetch(next_cursor: str) -> AsyncCursorPage[Any]:
            return await self.list(limit=limit, cursor=next_cursor, timeout=timeout, **query)

        call = ops.audit_logs_list(query={"limit": limit, "cursor": cursor, **query}, timeout=timeout)
        return _page(await self._client._run(call), fetch)


__all__ = [
    "AsyncMeadow",
    "AsyncSandbox",
    "AsyncCursorPage",
    "AsyncSandboxes",
    "AsyncImages",
    "AsyncProjects",
    "AsyncKeys",
    "AsyncProviderKeys",
    "AsyncUsage",
    "AsyncBudgets",
    "AsyncAuditLogs",
    "DEFAULT_BASE_URL",
]
