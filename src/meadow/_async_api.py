"""The async client. ``_sync_api.py`` is made from this file by
``scripts/make_sync.py``: edit this one, then run the script."""

from __future__ import annotations

import asyncio
import builtins
import datetime
import ipaddress
import os
import platform
import sys
import time
import urllib.parse
from collections.abc import AsyncIterator, Callable, Mapping, Sequence
from types import TracebackType
from typing import TYPE_CHECKING, Any, Generic, TypeVar, cast

import attrs
import httpx2 as httpx

from . import _deadline
from . import _operations as ops
from ._exceptions import (
    MAX_ERROR_BODY,
    APIConnectionError,
    APITimeoutError,
    ExecStreamError,
    ExecStreamTimeoutError,
    MachineFailedError,
    MeadowError,
    NotFoundError,
    ResponseTooLargeError,
    machine_failed,
    origin,
    safe_text,
    status_error,
    stream_error,
    transport_error,
)
from ._generated.models import (
    AccessRequestReceived,
    Agent,
    AgentCredential,
    AgentCredentialVerification,
    AgentProfile,
    Attempt,
    AuditLog,
    BucketMount,
    Budget,
    BuildContext,
    BusChannel,
    BusMessage,
    CodeRunResult,
    CreatedKey,
    DesktopActionsResult,
    DesktopStream,
    EgressSecret,
    Exec,
    ExecResult,
    FileBulkReadResponse,
    FileBulkWriteResponse,
    FileContentSearchResult,
    FileEntry,
    FileFindResult,
    FileLink,
    FileLinkRevocation,
    FileReplaceResult,
    FileSearchResult,
    Generation,
    Image,
    Invite,
    InviteLink,
    Key,
    MachineAgentSignIn,
    MachineAgentSignInPool,
    MachineAgentSignInRotation,
    MachineAlwaysOnWindow,
    MachineCost,
    MachineFailureReason,
    MachineGpu,
    MachineInboxMessage,
    MachineInboxMessageMetadata,
    MachineLabels,
    MachineLogEntry,
    MachineMetrics,
    MachineNetwork,
    MachineNetworkUsage,
    MachinePersistentStorage,
    MachineProvider,
    MachineProviderSecrets,
    MachineRoute,
    MachineSecret,
    MachineSidecars,
    MachineStatusReason,
    MachineStatusSnapshot,
    MachineWorkloadIdentity,
    Member,
    Membership,
    ModalEnvironment,
    NetworkRules,
    PortAccess,
    PricingTable,
    Project,
    ProjectAlertPreferences,
    ProjectMember,
    Provider,
    ProviderKey,
    ProviderList,
    Resources,
    Retention,
    RotatedKey,
    SkippedProvider,
    Snapshot,
    SshAccess,
    UsageReport,
    UsageRequest,
    UserAPIKey,
    UserPreferences,
    Volume,
    VolumeMount,
)
from ._generated.models import Machine as MachineObject
from ._generated.models import Me as MeObject
from ._generated.types import UNSET, Unset
from ._operations import NOT_GIVEN, Call, NotGiven, Timeout, parse_response
from ._retry import DEFAULT_MAX_RETRIES, backoff, delay_before_retry, should_retry_status
from ._streaming import ExecEvent, ExecStreamParser, StreamTooLarge
from ._version import __version__

T = TypeVar("T")
DEFAULT_BASE_URL = "https://api.usemeadow.ai"
DEFAULT_MAX_RESPONSE_BYTES = 32 << 20
DEFAULT_MAX_DOWNLOAD_BYTES = 2 << 30
_ENDED = frozenset({"failed", "terminated", "terminating"})
# Snapshot statuses after which a snapshot never becomes ready.
_SNAPSHOT_ENDED = frozenset({"failed", "deleting", "deleted", "expired"})


class _Secret:
    """Holds the credential (an API key or a session token) so that
    ``repr``, ``vars()`` of the client and a serializer that walks attributes
    see ``[redacted]``, and pickling fails."""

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
        raise TypeError("a Meadow credential cannot be pickled")


class _Sent(_Secret):
    """The values a machine create sent (``ops.request_values``), kept on the
    handle it returns, so a ``MachineFailedError`` that ``wait_running``
    raises later redacts them too. Printed and pickled as ``_Secret`` is."""

    __slots__ = ("_values",)

    def __init__(self, values: tuple[str, ...]) -> None:
        super().__init__("")
        self._values = values

    @property
    def values(self) -> tuple[str, ...]:
        return self._values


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


# ASCII whitespace at either end of a credential: space, tab, LF, VT, FF and CR.
_CREDENTIAL_ENDS = " \t\n\v\f\r"


def _trim_credential(value: str | None) -> str | None:
    """``value`` without whitespace at either end, such as the newline at the
    end of a key read from a file. None stays None. Whitespace inside the
    value is kept, for ``_check_credential``."""
    return None if value is None else value.strip(_CREDENTIAL_ENDS)


def _check_credential(value: str, source: str) -> str:
    """``value``, when it can be sent as a bearer token.

    Raises:
        MeadowError: it holds a CR, LF or NUL. The message names ``source``
            and never holds the value.
    """
    if any(c in value for c in "\r\n\0"):
        # source is one of three fixed names; the value is passed only to be redacted.
        text = f"The {source} holds a line break or NUL inside it, which cannot be sent in a header"
        raise MeadowError(safe_text(text, value))
    return value


def _client_settings(
    api_key: str | None, session_token: str | None, base_url: str | None, allow_insecure_http: bool
) -> tuple[str, bool, str]:
    """The credential, whether it is a session token, and the checked base URL.

    Every credential, from an option or ``MEADOW_API_KEY``, loses spaces,
    tabs and line breaks at both ends first, so a value of only whitespace
    counts as empty. An empty ``api_key`` or ``session_token`` passed in code
    is refused: it never falls back to ``MEADOW_API_KEY``. A session token
    passed in code means ``MEADOW_API_KEY`` is not read.

    Raises:
        MeadowError: no credential, both, a credential with a CR, LF or NUL
            inside it, or an unsafe base URL.
    """
    api_key = _trim_credential(api_key)
    session_token = _trim_credential(session_token)
    if api_key and session_token:
        raise MeadowError("pass api_key or session_token to the client, not both")
    # An empty value passed in code is refused: it never falls back to MEADOW_API_KEY.
    if session_token is not None:
        credential, source = session_token, "session_token option"
    elif api_key is not None:
        credential, source = api_key, "api_key option"
    else:
        credential = _trim_credential(os.environ.get("MEADOW_API_KEY")) or ""
        source = "MEADOW_API_KEY environment variable"
    if not credential:
        raise MeadowError(
            "The api_key client option must be set either by passing api_key to the client"
            " or by setting the MEADOW_API_KEY environment variable."
            " A signed-in person's session token can be passed as session_token instead"
        )
    _check_credential(credential, source)
    base_url = base_url or os.environ.get("MEADOW_BASE_URL") or DEFAULT_BASE_URL
    return credential, session_token is not None, check_base_url(base_url, allow_insecure_http)


def user_agent() -> str:
    """``meadow-python/<version> (python <x.y.z>; <os> <arch>)``, so the server
    can tell which SDK and runtime a call came from.
    """
    return f"meadow-python/{__version__} (python {platform.python_version()}; {sys.platform} {platform.machine()})"


def _loopback(host: str) -> bool:
    """Whether ``host`` is ``localhost`` or a loopback IP address."""
    if host == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def check_base_url(base_url: str, allow_insecure_http: bool = False) -> str:
    """Check a base URL and return it without a trailing slash.

    Args:
        base_url: The URL, such as ``https://api.usemeadow.ai``. It may have a path.
        allow_insecure_http: Accept http for a host that is not loopback.

    Returns:
        ``base_url`` without a trailing slash.

    Raises:
        MeadowError: the URL could leak the key: its scheme is not https (http
            is allowed for a loopback host, or with ``allow_insecure_http``), or
            it has a user name, a password, a query or a fragment. The message
            does not repeat the URL.
    """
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
    """A client for Meadow's own API: machines, images, projects, keys, provider
    keys, usage, budgets, the audit log, and the people of an account.

    For model calls, use the official OpenAI or Anthropic SDK with
    ``base_url="https://api.usemeadow.ai/v1"`` and your Meadow key.

    Args:
        api_key: Your Meadow key (``mdw_...``). Defaults to the
            ``MEADOW_API_KEY`` environment variable. Spaces, tabs and line
            breaks at either end are dropped, so a key read from a file with
            its trailing newline works. A key with a line break or NUL inside
            raises ``MeadowError`` here.
        session_token: A signed-in person's session token, in place of
            ``api_key``, for the calls that act for a person: ``me``,
            ``members`` and ``invites``. Passing both is an error. It is
            trimmed and checked as ``api_key`` is.
        base_url: Where calls go. Defaults to ``MEADOW_BASE_URL``, then
            ``https://api.usemeadow.ai``. It must be https, except for a
            loopback host or with ``allow_insecure_http``.
        timeout: Seconds for a whole call: every attempt, the waits between
            them, and reading the answer. None for no limit.
        max_retries: Retries after the first try. 0 sends each call once.
        default_headers: Headers sent on every call. They cannot set
            ``Authorization``.
        http_client: Your own ``httpx2.AsyncClient``, for proxies or custom
            transports. The client does not close it, follows none of its
            redirects, and ignores its ``auth``.
        allow_insecure_http: Accept an http ``base_url`` that is not loopback,
            for local development.
        max_response_bytes: The largest JSON answer read, after decompression.
        max_download_bytes: The largest file ``download_file`` and
            ``download_file_to`` read.

    Raises:
        MeadowError: no credential, both credentials, an unsafe ``base_url``,
            or ``default_headers`` that set ``Authorization``.

    Every method raises ``APIStatusError``, or its subclass for the status,
    when Meadow answers with an error; ``APIConnectionError`` or
    ``APITimeoutError`` when no answer comes back; and ``MeadowError`` before
    any request for an invalid argument or id.

    Example::

        async with AsyncMeadow() as client:
            key = await client.keys.get_current()
            print(key.id, key._request_id)

    Attributes:
        machines: Machines, and the commands and files inside them.
        images: Images built from a Dockerfile.
        projects: Projects and their members.
        keys: Meadow API keys.
        snapshots: Saved machines to start new ones from.
        volumes: Named storage that outlives a machine.
        networks: Private networks shared by machines.
        egress_secrets: Secrets added to outbound HTTPS requests outside a machine.
        machine_secrets: Project secrets written into machines as env vars or files.
        providers: The machine providers and what each can run.
        provider_keys: Your stored provider keys.
        agent_credentials: Stored personal coding agent sign-ins.
        agent_profiles: Personal multi-harness agent profiles.
        user_api_keys: Personal model provider API keys.
        bus: Project message channels.
        usage: Usage records, totals, prices and retention.
        budgets: The account's and each project's budget.
        audit_logs: Changes made through the API.
        members: The people in the account. Needs a session token.
        invites: Invites to the account. Needs a session token, except ``get_link``.
        me: The signed-in person. Needs a session token.
        access_requests: Requests for access. Needs no credential.
        base_url: The base URL in use, without a trailing slash.
        timeout: The default ``timeout`` of every call.
        max_retries: The default ``max_retries`` of every call.
        max_response_bytes: The largest JSON answer read.
        max_download_bytes: The largest file read.
    """

    def __init__(
        self,
        *,
        api_key: str | None = None,
        session_token: str | None = None,
        base_url: str | None = None,
        timeout: float | None = ops.DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        http_client: httpx.AsyncClient | None = None,
        allow_insecure_http: bool = False,
        max_response_bytes: int = DEFAULT_MAX_RESPONSE_BYTES,
        max_download_bytes: int = DEFAULT_MAX_DOWNLOAD_BYTES,
    ) -> None:
        key, self._is_session, self.base_url = _client_settings(api_key, session_token, base_url, allow_insecure_http)
        self._key = _Secret(key)
        self.timeout = None if timeout is None else ops.check_seconds(timeout, "timeout")
        self.max_retries = ops.check_max_retries(max_retries)
        self.max_response_bytes = ops.check_byte_limit(max_response_bytes, "max_response_bytes")
        self.max_download_bytes = ops.check_byte_limit(max_download_bytes, "max_download_bytes")
        self._headers = {
            "User-Agent": user_agent(),
            "Accept": "application/json",
        }
        self._headers = ops.merge_headers(self._headers, ops.check_headers(default_headers, "default_headers"))
        self._owns_http = http_client is None
        self._http = http_client or httpx.AsyncClient(follow_redirects=False)
        self.machines = AsyncMachines(self)
        self.snapshots = AsyncSnapshots(self)
        self.volumes = AsyncVolumes(self)
        self.networks = AsyncNetworks(self)
        self.egress_secrets = AsyncEgressSecrets(self)
        self.machine_secrets = AsyncMachineSecrets(self)
        self.providers = AsyncProviders(self)
        self.agent_credentials = AsyncAgentCredentials(self)
        self.agent_profiles = AsyncAgentProfiles(self)
        self.user_api_keys = AsyncUserAPIKeys(self)
        self.images = AsyncImages(self)
        self.bus = AsyncBus(self)
        self.projects = AsyncProjects(self)
        self.keys = AsyncKeys(self)
        self.provider_keys = AsyncProviderKeys(self)
        self.usage = AsyncUsage(self)
        self.budgets = AsyncBudgets(self)
        self.audit_logs = AsyncAuditLogs(self)
        self.members = AsyncMembers(self)
        self.invites = AsyncInvites(self)
        self.me = AsyncMe(self)
        self.access_requests = AsyncAccessRequests(self)

    @property
    def api_key(self) -> str | None:
        """The API key, or None when the client uses a session token. It is kept
        out of ``repr``, ``vars()`` and pickling.
        """
        return None if self._is_session else self._key.value

    @property
    def session_token(self) -> str | None:
        """The session token, or None when the client uses an API key. It is kept
        out of ``repr``, ``vars()`` and pickling.
        """
        return self._key.value if self._is_session else None

    def __repr__(self) -> str:
        kind = "session_token" if self._is_session else "api_key"
        return f"{type(self).__name__}(base_url={origin(self.base_url)!r}, {kind}='[redacted]')"

    def __reduce__(self) -> Any:
        raise TypeError(f"{type(self).__name__} cannot be pickled: it holds a credential")

    async def close(self) -> None:
        """Close the connection pool. An ``http_client`` you passed in is left open.
        ``async with`` on the client calls this at the end of the block.
        """
        if self._owns_http:
            await self._http.aclose()

    async def __aenter__(self) -> AsyncMeadow:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: TracebackType | None
    ) -> None:
        await self.close()

    def _timeout(self, call: Call[Any], deadline: float | None) -> httpx.Timeout:
        """The httpx timeout of one attempt of ``call``. A command stream's
        read timeout is its ``read_timeout``, a limit on each wait for more
        bytes. Any other call gets the time left before ``deadline``.
        """
        seconds = self.timeout if isinstance(call.timeout, ops.NotGiven) else call.timeout
        if call.stream and not call.download:
            return httpx.Timeout(connect=10.0, read=call.read_timeout, write=seconds, pool=seconds)
        if deadline is not None:
            seconds = max(0.001, deadline - time.monotonic())
        return httpx.Timeout(seconds)

    def _request(self, call: Call[Any], deadline: float | None = None) -> httpx.Request:
        # A call that needs no credential sends none, also when the caller's
        # http_client has a default Authorization header.
        """The request for one attempt of ``call``. The headers are merged in this
        order, later winning: the client's, the call's, and the credential. A
        call that needs no credential sends none, also when the caller's
        ``http_client`` has a default ``Authorization`` header.
        """
        auth = {"Authorization": f"Bearer {self._key.value}"} if call.auth else {}
        request = self._http.build_request(
            call.method,
            self.base_url + call.path,
            params=call.params or None,
            json=call.json if call.content is None else None,
            content=call.content,
            headers=ops.merge_headers(self._headers, call.headers, auth),
            timeout=self._timeout(call, deadline),
        )
        if not call.auth:
            request.headers.pop("Authorization", None)
        return request

    def _deadline_for(self, call: Call[Any]) -> float | None:
        """The ``time.monotonic()`` value by which ``call`` must be done: every
        attempt, every wait between attempts and every read. None for a stream
        or a call with no timeout.
        """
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

    async def _send(
        self, call: Call[Any], *, max_retries: int | None = None, extra_headers: Mapping[str, str] | None = None
    ) -> httpx.Response:
        """Send ``call`` with the retry rules of ``meadow._retry``, all within one
        deadline, and return the answer.

        A success answer is read whole and bounded, except for a stream, which
        comes back open for the caller to read and close. An error answer is
        raised as its ``APIStatusError``.

        Args:
            call: The call to send.
            max_retries: The caller's per-call ``max_retries``.
            extra_headers: The caller's per-call ``extra_headers``.
        """
        if self._is_session:
            call.drop_auto_idempotency()
        ops.per_call(call, max_retries, extra_headers)
        retries = self.max_retries if call.max_retries is None else call.max_retries
        attempt = 0
        deadline = self._deadline_for(call)
        while True:
            request = self._request(call, deadline)
            can_retry = attempt < retries
            try:
                # auth=None: the client's credential is the only Authorization,
                # so an http_client's own auth= never adds or replaces it.
                response = await self._http.send(request, stream=True, auth=None, follow_redirects=False)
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
            error = status_error(response, raw, secret=(self._key.value, *ops.request_values(call)))
            if can_retry and should_retry_status(response.status_code, error.code, response.headers, call.safe):
                delay = delay_before_retry(attempt, response.headers)
                if delay is not None and await self._wait_before_retry(delay, deadline):
                    attempt += 1
                    continue
            raise error

    async def _run(
        self, call: Call[T], *, max_retries: int | None = None, extra_headers: Mapping[str, str] | None = None
    ) -> T:
        """Send ``call`` and return its parsed result."""
        response = await self._send(call, max_retries=max_retries, extra_headers=extra_headers)
        return parse_response(call, response, (self._key.value, *ops.request_values(call)))


class AsyncCursorPage(Generic[T]):
    """One page of a list.

    ``async for`` over a page yields every item on it and on the pages after
    it, fetching each next page as needed with the same filters and options.
    A list the API does not paginate, such as ``projects.list``, is one page.

    Example::

        page = await client.keys.list(limit=50)
        async for key in page:
            print(key.id)

    Attributes:
        data: The items on this page.
        has_more: Whether a page comes after this one.
        next_cursor: The cursor of the next page, or None.
    """

    def __init__(
        self,
        data: list[T],
        has_more: bool,
        next_cursor: str | None,
        fetch: Callable[[str], Any] | None,
        request_id: str | None = None,
    ) -> None:
        self.data = data
        self.has_more = has_more
        self.next_cursor = next_cursor
        self._fetch = fetch
        #: The ``x-request-id`` of the answer this page was read from.
        self._request_id = request_id

    def has_next_page(self) -> bool:
        """Whether a page comes after this one."""
        return bool(self.has_more and self.next_cursor and self._fetch)

    async def get_next_page(self) -> AsyncCursorPage[T]:
        """Fetch the page after this one.

        Returns:
            The next page.

        Raises:
            MeadowError: there is no next page.
        """
        if not self.has_next_page():
            raise MeadowError("no next page: has_more is false")
        assert self._fetch is not None and self.next_cursor is not None
        return cast(AsyncCursorPage[T], await self._fetch(self.next_cursor))

    async def iter_pages(self) -> AsyncIterator[AsyncCursorPage[T]]:
        """Yield this page, then each page after it, fetching them as needed."""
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


def _page(result: Any, fetch: Callable[[str], Any] | None, wrap: Callable[[Any], T]) -> AsyncCursorPage[T]:
    """A page from a generated list answer. ``wrap`` turns each item into
    what the page holds. A missing ``data`` is an empty page."""
    cursor = getattr(result, "next_cursor", None)
    cursor = cursor if isinstance(cursor, str) else None
    has_more = getattr(result, "has_more", False)
    data = getattr(result, "data", None)
    items = [wrap(item) for item in data] if isinstance(data, list) else []
    return AsyncCursorPage(items, has_more is True, cursor, fetch, getattr(result, "_request_id", None))


def _unchanged(item: T) -> T:
    """The page wrapper for a list whose items are returned as the generated models."""
    return item


class AsyncMachine:
    """A machine, and the calls that act on it.

    ``machines.create``, ``get``, ``list`` and ``update`` return this handle.
    Each field of the API's ``Machine`` object (``id``, ``status``,
    ``provider``, ...) is a typed property that reads ``data``. A field a
    newer server sends that this version has no property for is still
    readable as an attribute. ``async with`` deletes the machine at the end
    of the block, also when the block raises.

    Example::

        machine = await client.machines.get(machine_id)
        await machine.wait_running()
        await machine.upload_file("/tmp/input.txt", "hello")
        result = await machine.exec("wc -c /tmp/input.txt")
        print(result.stdout)

    Attributes:
        data: The ``meadow.types.Machine`` model this handle last read.
    """

    def __init__(self, client: AsyncMeadow, data: MachineObject, sent: tuple[str, ...] = ()) -> None:
        self._client = client
        self.data = data
        # What the create that returned this handle sent, redacted from a MachineFailedError.
        self._sent = _Sent(sent)

    if not TYPE_CHECKING:
        # A field a newer server sends that this version has no property
        # for still reads through. Type checkers see only the properties.
        def __getattr__(self, name: str) -> Any:
            return getattr(self.data, name)

    def __repr__(self) -> str:
        return f"AsyncMachine(id={self.data.id!r}, status={_status(self.data)!r})"

    @property
    def id(self) -> str:
        """The machine id (``mch_...``)."""
        return self.data.id

    @property
    def status(self) -> str:
        """``queued``, ``creating``, ``running``, ``paused``, ``terminating``,
        ``terminated`` or ``failed``, as a plain string. A newer server may send
        a status this version does not list; it comes through as written."""
        return _status(self.data)

    @property
    def project_id(self) -> str:
        """The project the machine belongs to."""
        return self.data.project_id

    @property
    def created_at(self) -> datetime.datetime:
        """When the machine was created."""
        return self.data.created_at

    @property
    def name(self) -> None | str | Unset:
        """The label you gave it."""
        return self.data.name

    @property
    def failure_reason(self) -> None | MachineFailureReason | Unset:
        """Why a ``failed`` machine failed."""
        return self.data.failure_reason

    @property
    def provider(self) -> None | MachineProvider | Unset:
        """The provider that runs the machine, once one was chosen."""
        return self.data.provider

    @property
    def provider_machine_id(self) -> None | str | Unset:
        """The provider's own id for the machine."""
        return self.data.provider_machine_id

    @property
    def attempts(self) -> list[Attempt] | Unset:
        """What happened at each provider the create tried, in order."""
        return self.data.attempts

    @property
    def skipped_providers(self) -> list[SkippedProvider] | Unset:
        """The providers the create did not try, with why."""
        return self.data.skipped_providers

    @property
    def resources(self) -> Resources | Unset:
        """The CPU and memory of the machine."""
        return self.data.resources

    @property
    def labels(self) -> MachineLabels | Unset:
        """Your key and value pairs."""
        return self.data.labels

    @property
    def ports(self) -> list[int] | Unset:
        """The ports opened at create."""
        return self.data.ports

    @property
    def ssh(self) -> bool | Unset:
        """Whether SSH was turned on at create."""
        return self.data.ssh

    @property
    def network(self) -> NetworkRules | None | Unset:
        """The outbound network rules, or None for an open network."""
        return self.data.network

    @property
    def started_at(self) -> datetime.datetime | None | Unset:
        """When the machine started running."""
        return self.data.started_at

    @property
    def expires_at(self) -> datetime.datetime | None | Unset:
        """When ``timeout_seconds`` ends the machine."""
        return self.data.expires_at

    @property
    def terminated_at(self) -> datetime.datetime | None | Unset:
        """When the machine ended."""
        return self.data.terminated_at

    @property
    def cost(self) -> MachineCost | Unset:
        """What the machine cost, once the provider has reported it."""
        return self.data.cost

    @property
    def agent(self) -> Agent | None | Unset:
        """The agent signed in at create (``codex`` or ``claude-code``), or None."""
        return self.data.agent

    @property
    def agent_sign_in(self) -> None | str | Unset:
        """The name of the agent sign-in the create used, or None."""
        return self.data.agent_sign_in

    @property
    def paused_at(self) -> datetime.datetime | None | Unset:
        """When the machine was paused, or None when it is not paused."""
        return self.data.paused_at

    @property
    def resumed_at(self) -> datetime.datetime | None | Unset:
        """When the machine was last resumed from a paused state, or None."""
        return self.data.resumed_at

    @property
    def image(self) -> None | str | Unset:
        """The image the machine runs: the one the create named, or the
        provider's default image when it named none."""
        return self.data.image

    @property
    def gpu(self) -> MachineGpu | None | Unset:
        """The GPU type and count, or None."""
        return self.data.gpu

    @property
    def os(self) -> None | str | Unset:
        """The operating system of the provider configuration that serves the machine."""
        return self.data.os

    @property
    def isolation(self) -> None | str | Unset:
        """The isolation of the provider configuration that serves the machine:
        ``container``, ``gvisor`` or ``vm``."""
        return self.data.isolation

    @property
    def region(self) -> None | str | Unset:
        """The provider's region."""
        return self.data.region

    @property
    def capabilities(self) -> list[str] | Unset:
        """The capabilities this machine can use, such as ``pause`` or ``snapshot``."""
        return self.data.capabilities

    @property
    def snapshot_id(self) -> None | str | Unset:
        """The snapshot the machine started from, or None."""
        return self.data.snapshot_id

    @property
    def volumes(self) -> list[VolumeMount] | Unset:
        """The volumes mounted at create."""
        return self.data.volumes

    @property
    def timeout_seconds(self) -> int | Unset:
        """The longest lifetime in seconds: what the create sent, or 3600. Left
        out on an always-on machine."""
        return self.data.timeout_seconds

    @property
    def idle_timeout_seconds(self) -> int | None | Unset:
        """Seconds with no activity before the machine ends (or pauses, when
        always-on): from create or ``machines.update``, or None when off."""
        return self.data.idle_timeout_seconds

    @property
    def network_usage(self) -> MachineNetworkUsage | Unset:
        """The data the machine sent and received, and whether that was measured."""
        return self.data.network_usage

    @property
    def always_on(self) -> bool | Unset:
        """Whether the machine was created with ``capabilities=["always_on"]``: no end time."""
        return self.data.always_on

    @property
    def status_reason(self) -> MachineStatusReason | None | Unset:
        """Why the machine is in its status, such as ``idle`` for a paused
        always-on machine, or None."""
        return self.data.status_reason

    @property
    def always_on_window(self) -> MachineAlwaysOnWindow | None | Unset:
        """The current 24-hour spend window of an always-on machine, or None."""
        return self.data.always_on_window

    @property
    def billing(self) -> None | str | Unset:
        """How the machine is billed: ``direct``, by the provider on your key."""
        return self.data.billing

    @property
    def agents(self) -> list[MachineAgentSignIn] | Unset:
        """The coding agent sign-ins in the machine, from create or
        ``attach_agent_sign_in``. Never a credential."""
        return self.data.agents

    @property
    def paused_delete_at(self) -> datetime.datetime | None | Unset:
        """When Meadow deletes the machine if it stays paused after a spend
        limit paused it, or None."""
        return self.data.paused_delete_at

    @property
    def provider_secrets(self) -> MachineProviderSecrets | None | Unset:
        """The provider secret names the create named, by provider. Names only, never a value."""
        return self.data.provider_secrets

    @property
    def machine_secrets(self) -> list[str] | Unset:
        """The names of the machine secrets written into this machine, at create
        or attached later. Names only, never a value."""
        return self.data.machine_secrets

    @property
    def bucket_mounts(self) -> list[BucketMount] | Unset:
        """The buckets mounted at create. Never a credential."""
        return self.data.bucket_mounts

    @property
    def workload_identity(self) -> MachineWorkloadIdentity | Unset:
        """The workload identity the create asked for."""
        return self.data.workload_identity

    @property
    def sidecars(self) -> MachineSidecars | Unset:
        """The sidecars that run next to the machine."""
        return self.data.sidecars

    @property
    def mcp_servers(self) -> list[str] | Unset:
        """The names of the MCP servers the create set up. Names only."""
        return self.data.mcp_servers

    @property
    def persistent_storage(self) -> MachinePersistentStorage | Unset:
        """The machine's persistent storage, when the create asked for it."""
        return self.data.persistent_storage

    @property
    def model_access_key_id(self) -> str | Unset:
        """The machine-bound API key id minted for ``model_access``."""
        return self.data.model_access_key_id

    @property
    def environment_id(self) -> None | str | Unset:
        """The project machine environment preset applied at create, or None."""
        return self.data.environment_id

    @property
    def no_env(self) -> bool | Unset:
        """Whether the machine permanently withholds owner environment defaults."""
        return self.data.no_env

    @property
    def auto_extend_on_prompt(self) -> bool | Unset:
        """Whether active prompt turns extend the machine's finite TTL."""
        return self.data.auto_extend_on_prompt

    @property
    def failure_summary(self) -> str | Unset:
        """A short explanation of the failure."""
        return self.data.failure_summary

    @property
    def agent_sign_in_pools(self) -> list[MachineAgentSignInPool] | Unset:
        """The sign-in pools attached to this machine."""
        return self.data.agent_sign_in_pools

    @property
    def webhook_signed(self) -> bool | Unset:
        """Whether Meadow signs webhook deliveries."""
        return self.data.webhook_signed

    @property
    def auto_extend_while_active(self) -> bool | Unset:
        """Whether activity can extend the machine lifetime."""
        return self.data.auto_extend_while_active

    @property
    def expiring_warning_seconds(self) -> int | None | Unset:
        """Seconds of notice before expiry. None uses the default."""
        return self.data.expiring_warning_seconds

    @property
    def private_owner_only(self) -> bool | Unset:
        """Whether the machine is restricted to its owning user."""
        return self.data.private_owner_only

    @property
    def owner_user_id(self) -> None | str | Unset:
        """The user who owns a private machine, or None."""
        return self.data.owner_user_id

    @property
    def queue_expires_at(self) -> datetime.datetime | None | Unset:
        """When a queued machine's capacity queue deadline passes, or None."""
        return self.data.queue_expires_at

    @property
    def queue_reason(self) -> None | str | Unset:
        """Why the machine is waiting in the capacity queue, or None."""
        return self.data.queue_reason

    @property
    def poll_after_seconds(self) -> int | None | Unset:
        """Suggested seconds to wait before polling a queued machine again, or None."""
        return self.data.poll_after_seconds

    @property
    def additional_properties(self) -> dict[str, Any]:
        """Fields the server sent that this version does not know."""
        return self.data.additional_properties

    @property
    def _request_id(self) -> str | None:
        """The ``x-request-id`` of the answer ``data`` was last read from."""
        return self.data._request_id

    async def refresh(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Read the machine again and update ``data``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            This handle.
        """
        self.data = await self._client._run(
            ops.machines_get(self.id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )
        return self

    async def get_status(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MachineStatusSnapshot:
        """Read this machine's stored status passively without touching idle
        activity or calling the provider. See ``machines.status``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The stored status snapshot.
        """
        return await self._client.machines.status(
            self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def wait_running(
        self,
        *,
        timeout: float = 300.0,
        interval: float = 1.0,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Poll until the machine is running.

        Args:
            timeout: The longest wait in seconds, every poll included. No sleep
                or poll runs past it.
            interval: Seconds between polls, above 0.
            max_retries: Retries for each poll, in place of the client's.
            extra_headers: Headers for each poll. They cannot set ``Authorization``.

        A status this version does not know counts as not running yet, so
        the poll goes on until ``timeout``.

        Returns:
            This handle, now running.

        Raises:
            MachineFailedError: the machine is ``failed``. It carries the
                ``failure_reason``, the request id and the attempts.
            MeadowError: the machine ended as ``terminating`` or
                ``terminated``, or it was not running when ``timeout`` passed. The
                message says which. Also raised, before any poll, when
                ``interval`` is not above 0.
        """
        ops.check_seconds(interval, "interval")
        deadline = time.monotonic() + timeout
        while True:
            if self.status == "running":
                return self
            if self.status == "failed":
                raise _failed_error(self._client, self.data, sent=self._sent.values)
            if self.status in _ENDED:
                raise MeadowError(safe_text(f"the machine is {self.status}: {_failure(self.data)}"))
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise _wait_ended(self.status)
            await asyncio.sleep(min(interval, remaining))
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise _wait_ended(self.status)
            client_limit = self._client.timeout
            bounded = client_limit is None or remaining < client_limit
            try:
                await self.refresh(
                    timeout=remaining if bounded else client_limit,
                    max_retries=max_retries,
                    extra_headers=extra_headers,
                )
            except APITimeoutError:
                if not bounded:
                    raise
                raise _wait_ended(self.status) from None

    async def exec(
        self,
        command: str | Sequence[str],
        *,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        timeout_seconds: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ExecResult:
        """Run a command and wait for it to end.

        It is not resent after a 5xx, a timeout or a lost connection, since a
        second send could run the command twice. A 429, a 503 the server
        marks safe, and a connection that never opened are still retried.

        Args:
            command: The command. A string runs through ``sh -c``; a list runs as
                given, with no shell.
            cwd: The working directory. Left out, the image's.
            env: Extra environment variables for this command. An empty map is
                not sent.
            user: The user name or uid to run as. Left out, the image's user.
            timeout_seconds: Kill the command after this many seconds (600 by
                default). Without ``timeout``, the client waits that long plus 30
                seconds.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            ``exit_code``, ``stdout``, ``stderr`` and ``timed_out``.

        Raises:
            ConflictError: the machine is not running.

        Example::

            result = await machine.exec(["python", "-c", "print(6 * 7)"])
            print(result.exit_code, result.stdout)
        """
        return await self._client.machines.exec(
            self.id,
            command,
            cwd=cwd,
            env=env,
            user=user,
            timeout_seconds=timeout_seconds,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def exec_background(
        self,
        command: str | Sequence[str],
        *,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        timeout_seconds: int | None = None,
        stdin: bool | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Exec:
        """Start a command and return at once, while it keeps running.

        Read its output with ``get_exec``, send it input with ``write_stdin`` and
        stop it with ``kill_exec``.

        Args:
            command: The command. A string runs through ``sh -c``; a list runs as
                given, with no shell.
            cwd: The working directory. Left out, the image's.
            env: Extra environment variables for this command. An empty map is
                not sent.
            user: The user name or uid to run as. Left out, the image's user.
            timeout_seconds: Kill the command after this many seconds. Left out,
                it runs until it exits, is killed, or the machine ends.
            stdin: Keep the command's stdin open for ``write_stdin``.
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client
                makes one, so a retry cannot start the command twice. With a
                session token none is made.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The command, with the ``id`` to pass to ``get_exec``.
        """
        return await self._client.machines.exec_background(
            self.id,
            command,
            cwd=cwd,
            env=env,
            user=user,
            timeout_seconds=timeout_seconds,
            stdin=stdin,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    def exec_stream(
        self,
        command: str | Sequence[str],
        *,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        timeout_seconds: int | None = None,
        idle_timeout: float | None | NotGiven = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncIterator[ExecEvent]:
        """Run a command and yield its output as it comes.

        Like ``exec``, it is not resent after a 5xx or a lost connection. The
        stream lasts as long as the command, but it may not go quiet for longer
        than ``idle_timeout``: Meadow sends a keepalive after 15 quiet seconds,
        so a longer silence means the connection or the server is gone. Closing
        the iterator early closes the connection. A streamed command has no
        id; run one you may need to stop or read again with
        ``exec_background`` and ``wait_exec``.

        Args:
            command: The command. A string runs through ``sh -c``; a list runs as
                given, with no shell.
            cwd: The working directory. Left out, the image's.
            env: Extra environment variables for this command. An empty map is
                not sent.
            user: The user name or uid to run as. Left out, the image's user.
            timeout_seconds: Kill the command after this many seconds (600 by default).
            idle_timeout: Seconds the stream may send no bytes (a keepalive
                counts) before ``ExecStreamTimeoutError``. Left out, 120, or
                ``timeout_seconds`` plus 30 when that is longer, for a server
                that sends no keepalives. None for no limit.
            max_retries: Retries for this call, in place of the client's.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Yields:
            ``stdout`` and ``stderr`` events, then one ``exit`` event with
            ``exit_code``.

        Raises:
            ExecStreamError: the stream sent an ``error`` event, ended without an
                ``exit`` event, or sent a line or an event over its size limit.
            ExecStreamTimeoutError: the stream sent nothing for ``idle_timeout``
                seconds. The command may still be running.
            APITimeoutError: the response headers did not come within
                ``idle_timeout`` seconds.

        Example::

            async for event in machine.exec_stream("make test"):
                if event.event == "stdout":
                    print(event.data, end="")
        """
        return self._client.machines.exec_stream(
            self.id,
            command,
            cwd=cwd,
            env=env,
            user=user,
            timeout_seconds=timeout_seconds,
            idle_timeout=idle_timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def get_exec(
        self,
        exec_id: str,
        *,
        stdout_offset: int | None = None,
        stderr_offset: int | None = None,
        wait_seconds: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Exec:
        """Read a background command of this machine and its output.

        Output is read by offset, so a dropped connection loses nothing: pass
        the offsets the previous read returned.

        Args:
            exec_id: The command id from ``exec_background``.
            stdout_offset: Return stdout from this byte on.
            stderr_offset: Return stderr from this byte on.
            wait_seconds: Hold the call up to this many seconds (at most 60) for
                new output or the end of the command. Without ``timeout``, the
                client waits that long plus 60 seconds.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The command: its ``status``, the output after the offsets, the next
            offsets, and ``exit_code`` once it has ended.
        """
        return await self._client.machines.get_exec(
            self.id,
            exec_id,
            stdout_offset=stdout_offset,
            stderr_offset=stderr_offset,
            wait_seconds=wait_seconds,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def wait_exec(
        self,
        exec_id: str,
        *,
        timeout: float | None = 300.0,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Exec:
        """Wait for a background command of this machine to end, and return it
        with all of its output. See ``client.machines.wait_exec``.

        Args:
            exec_id: The command id from ``exec_background``.
            timeout: The longest wait in seconds, every read included. None for
                no limit.
            max_retries: Retries for each read, in place of the client's.
            extra_headers: Headers for each read. They cannot set ``Authorization``.

        Returns:
            The command's final state, with ``stdout`` and ``stderr`` holding
            all of the output Meadow kept.

        Raises:
            MeadowError: the command was still running when ``timeout`` passed.
                It keeps running.

        Example::

            started = await machine.exec_background("make test", timeout_seconds=1800)
            done = await machine.wait_exec(started.id, timeout=1800)
            print(done.status, done.exit_code, done.stdout)
        """
        return await self._client.machines.wait_exec(
            self.id, exec_id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def kill_exec(
        self,
        exec_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Exec:
        """Stop a background command of this machine and the processes it left
        running. Calling it twice, or on a command that has ended, is not an
        error.

        Args:
            exec_id: The command id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The command's final state.
        """
        return await self._client.machines.kill_exec(
            self.id, exec_id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def pause(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Pause the machine and update ``data``. Its files stay; its processes
        end. Only a machine created with ``capabilities=["pause"]`` can pause.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            This handle, now ``paused``.

        Raises:
            BadRequestError: the machine cannot pause (code ``unsupported``).
            ConflictError: the machine is not running.
        """
        self.data = (
            await self._client.machines.pause(
                self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
            )
        ).data
        return self

    async def resume(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Start a paused machine again and update ``data``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            This handle, now ``running``.

        Raises:
            ConflictError: the machine is not paused.
        """
        self.data = (
            await self._client.machines.resume(
                self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
            )
        ).data
        return self

    async def snapshot(
        self,
        *,
        memory: bool | None = None,
        end_machine: bool | None = None,
        name: str | None = None,
        ttl_seconds: int | None = None,
        wait: bool = False,
        wait_timeout_seconds: int | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Snapshot:
        """Save this machine's files as a snapshot. See ``machines.snapshot``.

        Args:
            memory: Also save memory and running processes (Modal and E2B).
            end_machine: End this machine once the snapshot is saved (needed
                for a memory snapshot on Modal).
            name: A label for people.
            ttl_seconds: Delete the snapshot after this many seconds. Left out,
                a files-only snapshot is kept 30 days.
            wait: Hold the call until the snapshot is ``ready`` or ``failed``.
            wait_timeout_seconds: The longest the server holds a ``wait`` call
                (600 by default).
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the
                client makes one. With a session token none is made.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The snapshot, usually ``creating``: ``snapshots.wait_ready(snapshot.id)``.
        """
        return await self._client.machines.snapshot(
            self.id,
            memory=memory,
            end_machine=end_machine,
            name=name,
            ttl_seconds=ttl_seconds,
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def get_desktop_screen(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> bytes:
        """A PNG of this machine's screen. See ``machines.get_desktop_screen``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The PNG image's bytes.
        """
        return await self._client.machines.get_desktop_screen(
            self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def get_desktop_stream(
        self,
        *,
        ttl_seconds: int | None = None,
        view_only: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> DesktopStream:
        """A short-lived link to this machine's live desktop. See
        ``machines.get_desktop_stream``.

        Args:
            ttl_seconds: How long the link works, from 60 to 14400 seconds (900
                by default).
            view_only: True for a link that shows the desktop and drops all input.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The link. Its ``url``, ``websocket_url`` and ``ticket`` are credentials.
        """
        return await self._client.machines.get_desktop_stream(
            self.id,
            ttl_seconds=ttl_seconds,
            view_only=view_only,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def send_desktop_input(
        self,
        type: str,
        *,
        x: int | None = None,
        y: int | None = None,
        to_x: int | None = None,
        to_y: int | None = None,
        direction: str | None = None,
        amount: int | None = None,
        text: str | None = None,
        keys: Sequence[str] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Send one click, drag, scroll, text or key press to this machine's
        desktop. See ``machines.send_desktop_input``.

        Args:
            type: ``click``, ``drag``, ``scroll``, ``text`` or ``key``.
            x: The x position, for ``click``, ``drag`` and ``scroll``.
            y: The y position, for ``click``, ``drag`` and ``scroll``.
            to_x: Where a ``drag`` ends, x.
            to_y: Where a ``drag`` ends, y.
            direction: ``up``, ``down``, ``left`` or ``right``, for ``scroll``.
            amount: How far to scroll, 1 or more.
            text: The text to type, for ``text``.
            keys: The keys to press together, for ``key``, such as ``["ctrl", "c"]``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client.machines.send_desktop_input(
            self.id,
            type,
            x=x,
            y=y,
            to_x=to_x,
            to_y=to_y,
            direction=direction,
            amount=amount,
            text=text,
            keys=keys,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def upload_file(
        self,
        path: str,
        data: bytes | str | Any,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Write a file into the machine.

        Args:
            path: The absolute path in the machine. With ``archive="tar"``, the
                directory to unpack into.
            data: The content: bytes, text (sent as UTF-8) or a binary file object.
                It is read whole before the call is sent.
            archive: ``"tar"`` to send a tar stream that is unpacked into ``path``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Raises:
            MeadowError: ``data`` could not be read. The cause is on ``raw_error``.
        """
        await self._client.machines.upload_file(
            self.id,
            path,
            data,
            archive=archive,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def download_file(
        self,
        path: str,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> bytes:
        """Read a file from the machine into memory.

        Args:
            path: The absolute path in the machine.
            archive: ``"tar"`` to read the directory ``path`` as a tar stream.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The file's bytes.

        Raises:
            ResponseTooLargeError: the file is larger than the client's
                ``max_download_bytes``. Use ``download_file_to`` for a large file.
        """
        return await self._client.machines.download_file(
            self.id, path, archive=archive, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def download_file_to(
        self,
        path: str,
        destination: Any,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> int:
        """Write a file from the machine to a binary file object, chunk by chunk.

        The file is never held in memory whole. A short write is retried with
        the rest of the chunk.

        Args:
            path: The absolute path in the machine.
            destination: A binary file object with ``write``, such as
                ``open(name, "wb")``.
            archive: ``"tar"`` to read the directory ``path`` as a tar stream.
            timeout: Seconds for the connection and each read, in place of the
                client's ``timeout``. It does not bound the whole download.
            max_retries: Retries for this call, in place of the client's.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The number of bytes written.

        Raises:
            ResponseTooLargeError: the file is larger than ``max_download_bytes``.
                What was read so far has been written.
            MeadowError: ``destination`` raised, or took no bytes. The cause of a
                raise is on ``raw_error``.

        Example::

            with open("results.tar", "wb") as out:
                await machine.download_file_to("/work", out, archive="tar")
        """
        return await self._client.machines.download_file_to(
            self.id,
            path,
            destination,
            archive=archive,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def delete(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete the machine. A machine that is already gone is not an error.

        When the provider is slow, Meadow finishes the teardown in the background
        and ``data`` is updated to the ``terminating`` machine.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        result = await self._client.machines.delete(
            self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )
        if result is not None:
            self.data = result.data

    async def revoke_ssh_access(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """End every SSH credential of this machine. See ``machines.revoke_ssh_access``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client.machines.revoke_ssh_access(
            self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def publish_port(
        self,
        port: int,
        *,
        ttl_seconds: int | None = None,
        cors_origins: Sequence[str] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> PortAccess:
        """Make a port of this machine public. See ``machines.publish_port``.

        Args:
            port: The port inside the machine, from 1 to 65535.
            ttl_seconds: End the public access after this many seconds, from 60 to 3600.
            cors_origins: Browser origins allowed to read the port's responses from another site, such as
                ``https://app.example.com``. At most 10.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The public URL and when it ends.
        """
        return await self._client.machines.publish_port(
            self.id,
            port,
            ttl_seconds=ttl_seconds,
            cors_origins=cors_origins,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def unpublish_port(
        self,
        port: int,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Make a public port of this machine private again. See ``machines.unpublish_port``.

        Args:
            port: The port inside the machine, from 1 to 65535.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client.machines.unpublish_port(
            self.id, port, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def fork(
        self,
        *,
        count: int | None = None,
        name: str | None = None,
        labels: Mapping[str, str] | None = None,
        volumes: Sequence[Mapping[str, Any]] | None = None,
        resources: Mapping[str, Any] | None = None,
        wait: bool = False,
        wait_timeout_seconds: int | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> list[AsyncMachine]:
        """Copy this machine into ``count`` new machines. See ``machines.fork``.

        Args:
            count: How many forks to make, from 1 to 20. Left out, 1.
            name: A label for people, for every fork.
            labels: Labels for every fork.
            volumes: Volumes to mount on every fork, as on ``create``. The source's volumes are not mounted unless you
                name them here.
            resources: The size of every fork in place of the source's (Boat only).
            wait: Hold the call until every fork is ``running`` or ``failed``.
            wait_timeout_seconds: The longest the server holds a ``wait`` call (300 by default).
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client makes one. With a session token none
                is made.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The forks, in order: ``running`` with ``wait=True``, else usually ``creating``.
        """
        return await self._client.machines.fork(
            self.id,
            count=count,
            name=name,
            labels=labels,
            volumes=volumes,
            resources=resources,
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def recover(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Recover this machine and update ``data``. See ``machines.recover``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            This handle.
        """
        self.data = (
            await self._client.machines.recover(
                self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
            )
        ).data
        return self

    async def attach_agent_sign_in(
        self,
        *,
        agent: str,
        sign_in: str | None = None,
        pool: Mapping[str, Any] | None = None,
        expected_generation: int | None = None,
        replace: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Sign a coding agent in to this machine and update ``data``. See ``machines.attach_agent_sign_in``.

        Args:
            agent: ``codex``, ``claude-code`` or ``antigravity``.
            sign_in: The name of the stored sign-in. Left out, the one no create has used for longest (``default`` for
                ``codex``).
            pool: Select sign-ins by names or set all_owned to True.
            expected_generation: Require this sign-in generation.
            replace: True replaces a sign-in of the same agent already in the machine.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            This handle.
        """
        self.data = (
            await self._client.machines.attach_agent_sign_in(
                self.id,
                agent=agent,
                sign_in=sign_in,
                pool=pool,
                expected_generation=expected_generation,
                replace=replace,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )
        ).data
        return self

    async def attach_machine_secret(
        self,
        name: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Write one of the project's machine secrets into this machine and
        update ``data``. See ``machines.attach_machine_secret``.

        Args:
            name: The name of the stored machine secret to attach.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            This handle.
        """
        self.data = (
            await self._client.machines.attach_machine_secret(
                self.id,
                name,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )
        ).data
        return self

    async def logs(
        self,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        stream: str | None = None,
        level: str | None = None,
        search: str | None = None,
        direction: str | None = None,
        tail: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[MachineLogEntry]:
        """Read this machine's logs. See ``machines.logs``.

        Args:
            limit: The page size, from 1 to 1000.
            cursor: The ``next_cursor`` of the previous page.
            stream: Only ``stdout``, ``stderr`` or ``system`` lines.
            level: Only lines of this level.
            search: Only lines that hold this text.
            direction: ``forward`` (oldest first) or ``backward``.
            tail: Start from the newest lines.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The first page. ``async for`` over it yields every line.
        """
        return await self._client.machines.logs(
            self.id,
            limit=limit,
            cursor=cursor,
            stream=stream,
            level=level,
            search=search,
            direction=direction,
            tail=tail,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def metrics(
        self,
        *,
        start: datetime.datetime | None = None,
        end: datetime.datetime | None = None,
        cached_only: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MachineMetrics:
        """Read this machine's CPU, memory and disk use. See ``machines.metrics``.

        Args:
            start: The start of a range of samples, where the provider keeps them.
            end: The end of that range.
            cached_only: When True, return only cached control-plane pressure and
                metrics state without calling the provider or running a guest script.
                Cannot be combined with ``start`` or ``end``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The latest reading, and samples when a range was asked for.
        """
        return await self._client.machines.metrics(
            self.id,
            start=start,
            end=end,
            cached_only=cached_only,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def reload_volumes(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Reload this machine's volumes. See ``machines.reload_volumes``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client.machines.reload_volumes(
            self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def run_code(
        self,
        code: str,
        *,
        language: str = "python",
        context_id: str | None = None,
        new_context: bool | None = None,
        cwd: str | None = None,
        timeout_seconds: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> CodeRunResult:
        """Run code in this machine's code interpreter. See ``machines.run_code``.

        Args:
            code: The code to run.
            language: ``python``, ``javascript``, ``typescript``, ``r``, ``java`` or ``bash``.
            context_id: Run in a context an earlier call made with ``new_context``.
            new_context: Make a new context, run the code in it and return its id.
            cwd: The working directory.
            timeout_seconds: How long the code may run, from 1 to 600 seconds. Left out, 60. Without ``timeout``, the
                client waits that long plus 30 seconds.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The output, the rich results and the error the code raised, if any.
        """
        return await self._client.machines.run_code(
            self.id,
            code,
            language=language,
            context_id=context_id,
            new_context=new_context,
            cwd=cwd,
            timeout_seconds=timeout_seconds,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def desktop_actions(
        self,
        actions: Sequence[Mapping[str, Any]],
        *,
        wait_ms: int | None = None,
        screenshot_after: bool | None = None,
        format: str | None = None,
        quality: int | None = None,
        scale: float | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> DesktopActionsResult:
        """Send desktop inputs to this machine in one call. See ``machines.desktop_actions``.

        Args:
            actions: The inputs, such as ``[{"type": "click", "x": 10, "y": 20}, {"type": "text", "text": "hello"}]``.
            wait_ms: Milliseconds to wait after the actions, before the screenshot.
            screenshot_after: Return a screenshot taken after the actions.
            format: ``png`` or ``jpeg`` for the screenshot.
            quality: The JPEG quality.
            scale: Scale the screenshot by this factor.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            How many actions were sent, and the screenshot when asked for.
        """
        return await self._client.machines.desktop_actions(
            self.id,
            actions,
            wait_ms=wait_ms,
            screenshot_after=screenshot_after,
            format=format,
            quality=quality,
            scale=scale,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def delete_file(
        self,
        path: str,
        *,
        recursive: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete a file or directory in this machine. See ``machines.delete_file``.

        Args:
            path: The absolute path.
            recursive: Delete a directory and everything in it.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client.machines.delete_file(
            self.id, path, recursive=recursive, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def list_files(
        self,
        path: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[FileEntry]:
        """List a directory in this machine. See ``machines.list_files``.

        Args:
            path: The absolute path of the directory.
            limit: The page size.
            cursor: The ``next_cursor`` of the previous page.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The first page. ``async for`` over it yields every entry.
        """
        return await self._client.machines.list_files(
            self.id,
            path,
            limit=limit,
            cursor=cursor,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def stat_file(
        self,
        path: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileEntry:
        """Read a file's details in this machine. See ``machines.stat_file``.

        Args:
            path: The absolute path.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The entry.
        """
        return await self._client.machines.stat_file(
            self.id, path, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def move_file(
        self,
        path: str,
        to: str,
        *,
        overwrite: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Move a file in this machine. See ``machines.move_file``.

        Args:
            path: The absolute path to move.
            to: The new absolute path.
            overwrite: Replace what is at ``to``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client.machines.move_file(
            self.id,
            path,
            to,
            overwrite=overwrite,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def make_directory(
        self,
        path: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Make a directory in this machine. See ``machines.make_directory``.

        Args:
            path: The absolute path.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client.machines.make_directory(
            self.id, path, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def chmod_file(
        self,
        path: str,
        mode: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Set the mode of a file in this machine. See ``machines.chmod_file``.

        Args:
            path: The absolute path.
            mode: The octal mode, such as ``"755"``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client.machines.chmod_file(
            self.id, path, mode, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def set_file_permissions(
        self,
        path: str,
        *,
        mode: str | None = None,
        owner: str | None = None,
        group: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Set a file's permissions in this machine. See ``machines.set_file_permissions``.

        Args:
            path: The absolute path.
            mode: The octal mode, such as ``"644"``.
            owner: The new owner.
            group: The new group.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client.machines.set_file_permissions(
            self.id,
            path,
            mode=mode,
            owner=owner,
            group=group,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def create_symlink(
        self,
        path: str,
        target: str,
        *,
        overwrite: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Make a symbolic link in this machine. See ``machines.create_symlink``.

        Args:
            path: Where the link goes.
            target: What the link points to.
            overwrite: Replace a file or link at ``path``. A directory is never replaced.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client.machines.create_symlink(
            self.id,
            path,
            target,
            overwrite=overwrite,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def copy_file(
        self,
        path: str,
        to: str,
        *,
        overwrite: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Copy a file in this machine. See ``machines.copy_file``.

        Args:
            path: The absolute path to copy.
            to: The absolute path of the copy.
            overwrite: Replace what is at ``to``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client.machines.copy_file(
            self.id,
            path,
            to,
            overwrite=overwrite,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def search_file_contents(
        self,
        path: str,
        query: str,
        *,
        limit: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileContentSearchResult:
        """Search file contents in this machine. See ``machines.search_file_contents``.

        Args:
            path: The directory to search.
            query: The text to find.
            limit: The most matches to return.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The matches.
        """
        return await self._client.machines.search_file_contents(
            self.id, path, query, limit=limit, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def search_files(
        self,
        path: str,
        *,
        pattern: str | None = None,
        type: str | None = None,
        exclude_dirs: Sequence[str] | None = None,
        exclude_hidden: bool | None = None,
        fuzzy: bool | None = None,
        limit: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileSearchResult:
        """Find files by name in this machine. See ``machines.search_files``.

        Args:
            path: The directory to search.
            pattern: A file name glob, or a fuzzy query with ``fuzzy``.
            type: Only ``file`` or ``directory``.
            exclude_dirs: Directory names to skip.
            exclude_hidden: Skip hidden files and directories.
            fuzzy: Read ``pattern`` as a fuzzy query.
            limit: The most matches to return.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The matches.
        """
        return await self._client.machines.search_files(
            self.id,
            path,
            pattern=pattern,
            type=type,
            exclude_dirs=exclude_dirs,
            exclude_hidden=exclude_hidden,
            fuzzy=fuzzy,
            limit=limit,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def find_in_files(
        self,
        path: str,
        query: str,
        *,
        case_sensitive: bool | None = None,
        file_pattern: str | None = None,
        exclude_dirs: Sequence[str] | None = None,
        context_lines: int | None = None,
        limit: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileFindResult:
        """Find text in this machine's files. See ``machines.find_in_files``.

        Args:
            path: The directory to search.
            query: The text to find.
            case_sensitive: Match case.
            file_pattern: Only files whose name matches this glob.
            exclude_dirs: Directory names to skip.
            context_lines: Lines of context around each match.
            limit: The most matches to return.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The matches.
        """
        return await self._client.machines.find_in_files(
            self.id,
            path,
            query,
            case_sensitive=case_sensitive,
            file_pattern=file_pattern,
            exclude_dirs=exclude_dirs,
            context_lines=context_lines,
            limit=limit,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def replace_in_files(
        self,
        files: Sequence[str],
        pattern: str,
        new_value: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileReplaceResult:
        """Replace text in this machine's files. See ``machines.replace_in_files``.

        Args:
            files: The absolute paths of the files.
            pattern: The text to replace.
            new_value: The text to put in its place.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            What happened in each file.
        """
        return await self._client.machines.replace_in_files(
            self.id, files, pattern, new_value, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def write_files(
        self,
        files: Sequence[Mapping[str, Any]],
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileBulkWriteResponse:
        """Write several files in this machine. See ``machines.write_files``.

        Args:
            files: Each ``{"path": ..., "content": ...}``, or with ``content_base64`` in place of ``content`` for bytes.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            What happened to each file.
        """
        return await self._client.machines.write_files(
            self.id, files, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def read_files(
        self,
        paths: Sequence[str],
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileBulkReadResponse:
        """Read several files of this machine. See ``machines.read_files``.

        Args:
            paths: The absolute paths.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Each file's content, or why it could not be read.
        """
        return await self._client.machines.read_files(
            self.id, paths, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def sign_file_link(
        self,
        path: str,
        *,
        operation: str = "read",
        max_bytes: int | None = None,
        ttl_seconds: int | None = None,
        direct: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileLink:
        """Make a signed link to a file of this machine. See ``machines.sign_file_link``.

        Args:
            path: The absolute path.
            operation: ``read`` (``GET``) or ``write`` (``PUT``).
            max_bytes: The most bytes a ``write`` may send.
            ttl_seconds: How long the link works.
            direct: Ask for the provider's own link. The project needs ``allow_direct_signed_file_urls``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The URL, the method it takes and when it ends. Treat the URL as a secret.
        """
        return await self._client.machines.sign_file_link(
            self.id,
            path,
            operation=operation,
            max_bytes=max_bytes,
            ttl_seconds=ttl_seconds,
            direct=direct,
            timeout=timeout,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def revoke_file_links(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileLinkRevocation:
        """End every signed file link of this machine. See ``machines.revoke_file_links``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            How many links were ended.
        """
        return await self._client.machines.revoke_file_links(
            self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def __aenter__(self) -> AsyncMachine:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: TracebackType | None
    ) -> None:
        await self.delete()


def _machine_body(
    *,
    image: str | None,
    image_id: str | None,
    name: str | None,
    resources: Mapping[str, Any] | None,
    env: Mapping[str, str] | None,
    timeout_seconds: int | None,
    idle_timeout_seconds: int | None,
    ports: Sequence[int] | None,
    ssh: bool | None,
    network: Mapping[str, Any] | None,
    provider: Mapping[str, Any] | None,
    labels: Mapping[str, str] | None,
    registry_auth: Mapping[str, Any] | None,
    webhook_url: str | None,
    capabilities: Sequence[str] | None,
    snapshot_id: str | None,
    agent: str | None,
    agent_sign_in: str | None,
    agents: Sequence[Mapping[str, Any]] | None,
    profile: str | None,
    private_network_id: str | None,
    egress_secrets: Sequence[str] | None,
    machine_secrets: Sequence[str] | None,
    model_access: Mapping[str, Any] | None,
    ttl_seconds: int | None,
    no_auto_stop: bool | None,
    environment: str | None,
    no_env: bool | None,
    auto_extend_on_prompt: bool | None,
    auto_extend_while_active: bool | None,
    expiring_warning_seconds: int | None,
    queue_timeout_seconds: int | None,
    private_owner_only: bool | None,
    allow_reserved_lease: bool | None,
    gpu: str | Mapping[str, Any] | None,
    isolation: str | None,
    os: str | None,
    volumes: Sequence[Mapping[str, Any]] | None,
    reservation: Mapping[str, Any] | None,
) -> dict[str, Any]:
    """The body of a machine create, and of a route preview, which takes the same."""
    # An empty map or list here is read by the server as left out, so it
    # is not sent. Fields where empty and left out differ (``build_on``,
    # ``project_ids``, ``model_access``) are sent as written.
    return {
        "image": image,
        "image_id": image_id,
        "name": name,
        "resources": dict(resources) if resources else None,
        "env": dict(env) if env else None,
        "timeout_seconds": timeout_seconds,
        "ttl_seconds": ttl_seconds,
        "no_auto_stop": no_auto_stop,
        "environment": environment,
        "no_env": no_env,
        "auto_extend_on_prompt": auto_extend_on_prompt,
        "auto_extend_while_active": auto_extend_while_active,
        "expiring_warning_seconds": expiring_warning_seconds,
        "idle_timeout_seconds": idle_timeout_seconds,
        "queue_timeout_seconds": queue_timeout_seconds,
        "ports": list(ports) if ports else None,
        "ssh": ssh,
        "network": dict(network) if network else None,
        "provider": dict(provider) if provider else None,
        "labels": dict(labels) if labels else None,
        "registry_auth": dict(registry_auth) if registry_auth else None,
        "webhook_url": webhook_url,
        "capabilities": list(capabilities) if capabilities else None,
        "snapshot_id": snapshot_id,
        "agent": agent,
        "agent_sign_in": agent_sign_in,
        "agents": [dict(a) for a in agents] if agents else None,
        "profile": profile,
        "private_network_id": private_network_id,
        "egress_secrets": list(egress_secrets) if egress_secrets else None,
        "machine_secrets": list(machine_secrets) if machine_secrets else None,
        "model_access": dict(model_access) if model_access is not None else None,
        "private_owner_only": private_owner_only,
        "allow_reserved_lease": allow_reserved_lease,
        "gpu": dict(gpu) if isinstance(gpu, Mapping) else gpu,
        "isolation": isolation,
        "os": os,
        "volumes": [dict(v) for v in volumes] if volumes else None,
        "reservation": dict(reservation) if reservation else None,
    }


def _wait_ended(status: str) -> MeadowError:
    """The error for a machine that was not running when its wait ended."""
    return MeadowError(safe_text(f"the machine is still {status} after the wait ended"))


def _status(data: Any) -> str:
    """The machine status as a plain string, or ``""`` when it is missing."""
    status = getattr(data, "status", None)
    return getattr(status, "value", status) or ""


def _failure(data: Any) -> str:
    """The machine's ``failure_reason`` as text, for an error message."""
    reason = getattr(data, "failure_reason", None)
    return str(getattr(reason, "value", reason) or "no failure_reason")


def _failed_error(
    client: AsyncMeadow,
    data: Any,
    *,
    sent: tuple[str, ...] = (),
    request_id: str | None = None,
    started: list[str] | None = None,
    failed_count: int = 1,
) -> MachineFailedError:
    """The ``MachineFailedError`` for a ``failed`` machine model. Its text and
    fields redact the client's credential and ``sent``, the values the create
    sent, since a provider can echo an env value or a registry password."""
    reason = getattr(data, "failure_reason", None)
    attempts = getattr(data, "attempts", None)
    return machine_failed(
        machine_id=getattr(data, "id", None),
        code=getattr(reason, "value", reason),
        request_id=request_id or getattr(data, "_request_id", None),
        attempts=[a.to_dict() for a in attempts] if isinstance(attempts, list) else [],
        started_machine_ids=started,
        failed_count=failed_count,
        secret=(client._key.value, *sent),
    )


def _check_batch(client: AsyncMeadow, batch: Any, sent: tuple[str, ...]) -> list[Any]:
    """The machines of a batch answer, in ``index`` order, or the
    ``MachineFailedError`` for its first failed copy when any copy failed or
    was not created. The error lists the copies that did start."""
    items = sorted(batch.data, key=lambda item: item.index)
    request_id = getattr(batch, "_request_id", None)
    started: list[str] = []
    failed: list[Any] = []
    machines: list[Any] = []
    for item in items:
        machine = item.machine if not isinstance(item.machine, Unset) else None
        if machine is not None and _status(machine) != "failed":
            machine._request_id = request_id
            started.append(machine.id)
            machines.append(machine)
        else:
            failed.append(item)
    if not failed:
        return machines
    first = failed[0]
    machine = first.machine if not isinstance(first.machine, Unset) else None
    if machine is not None:
        raise _failed_error(
            client, machine, sent=sent, request_id=request_id, started=started, failed_count=len(failed)
        )
    error = first.error if not isinstance(first.error, Unset) else None
    raise machine_failed(
        machine_id=None,
        code=getattr(error, "code", None),
        request_id=request_id,
        attempts=[],
        error_message=getattr(error, "message", None),
        started_machine_ids=started,
        failed_count=len(failed),
        secret=(client._key.value, *sent),
    )


class _AsyncResource:
    """The base of every resource group: it holds the client the group sends through."""

    def __init__(self, client: AsyncMeadow) -> None:
        self._client = client


class AsyncMachines(_AsyncResource):
    """Machines, and the commands and files inside them: ``client.machines``.

    Most methods are also on the ``AsyncMachine`` handle that ``create`` and
    ``get`` return, without the ``machine_id`` argument.
    """

    async def create(
        self,
        *,
        image: str | None = None,
        image_id: str | None = None,
        snapshot_id: str | None = None,
        name: str | None = None,
        resources: Mapping[str, Any] | None = None,
        gpu: str | Mapping[str, Any] | None = None,
        env: Mapping[str, str] | None = None,
        timeout_seconds: int | None = None,
        idle_timeout_seconds: int | None = None,
        ports: Sequence[int] | None = None,
        ssh: bool | None = None,
        capabilities: Sequence[str] | None = None,
        isolation: str | None = None,
        os: str | None = None,
        reservation: Mapping[str, Any] | None = None,
        network: Mapping[str, Any] | None = None,
        provider: Mapping[str, Any] | None = None,
        volumes: Sequence[Mapping[str, Any]] | None = None,
        agent: str | None = None,
        agent_sign_in: str | None = None,
        agents: Sequence[Mapping[str, Any]] | None = None,
        profile: str | None = None,
        private_network_id: str | None = None,
        egress_secrets: Sequence[str] | None = None,
        machine_secrets: Sequence[str] | None = None,
        model_access: Mapping[str, Any] | None = None,
        ttl_seconds: int | None = None,
        no_auto_stop: bool | None = None,
        environment: str | None = None,
        no_env: bool | None = None,
        auto_extend_on_prompt: bool | None = None,
        auto_extend_while_active: bool | None = None,
        expiring_warning_seconds: int | None = None,
        queue_timeout_seconds: int | None = None,
        private_owner_only: bool | None = None,
        allow_reserved_lease: bool | None = None,
        labels: Mapping[str, str] | None = None,
        registry_auth: Mapping[str, Any] | None = None,
        webhook_url: str | None = None,
        wait: bool = False,
        wait_timeout_seconds: int | None = None,
        idempotency_key: str | None = None,
        extra_body: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Create a machine.

        An empty ``env``, ``labels``, ``ports``, ``network``, ``resources``,
        ``provider``, ``capabilities``, ``volumes`` or ``registry_auth`` is not
        sent: the API reads it as left out. ``async with`` on the returned
        machine deletes it at the end of the block, also when the block raises.

        Args:
            image: The registry image to run, with its tag, such as
                ``python:3.12-slim``, or the id of a Meadow image (``img_...``).
                Leave ``image``, ``image_id`` and ``snapshot_id`` all out for the
                provider's default image: ``daytonaio/sandbox:0.11.0`` on
                Daytona, which has the desktop packages, and
                ``python:3.12-slim`` on Modal. E2B has no default image.
            image_id: An image made with ``images.create`` or
                ``images.register``, in place of ``image``.
            snapshot_id: Start from this snapshot (``snap_...``) in place of an
                image. The machine runs on the snapshot's provider and key.
                Leave ``resources`` out to get the snapshot's size.
            name: A label for people. It need not be unique.
            resources: The size, such as ``{"cpu": 1, "memory_mb": 1024}``.
                Left out, the API's default is 2 CPU and 4096 MB.
            gpu: One GPU of a type, such as ``"H100"``, or
                ``{"type": ["H100"], "count": 2}``. The same as ``resources``'s
                ``gpu``; when both are sent they must be equal.
            env: Environment variables for every command in the machine. The API
                never returns them.
            timeout_seconds: The longest lifetime, from 1 to 86400 seconds. The
                machine ends when it passes, also when your program has died.
            idle_timeout_seconds: End the machine after this many seconds with no
                call for it and no background command running.
            ports: Ports inside the machine to reach from outside. They cannot be
                added later. Read the address with ``get_port_access``.
            ssh: Make the machine reachable over SSH. It cannot be turned on
                later. Read the address and key with ``create_ssh_access``.
            capabilities: Names the provider must offer, such as ``["pause"]``,
                ``["ssh"]``, ``["docker"]`` or ``["desktop"]``. Only providers
                with all of them are tried. ``providers.list()`` lists them.
                ``["always_on"]``, with ``timeout_seconds`` left out, makes a
                machine with no end time (it needs the ``sandbox-always-on``
                feature and room in the project's ``max_always_on_machines``).
            isolation: ``host``, ``container``, ``gvisor`` or ``vm``: only
                provider configurations with this isolation or stronger are
                tried. Bare ``isolation="host"`` can still route to paid
                providers. To target an enrolled BYOC machine only, pass both
                ``isolation="host"`` and ``provider={"only": ["byoc"]}`` (for
                one-shot BYOC nodes, pass a startup ``command`` with no
                ``workdir`` via ``extra_body``).
            os: Only provider configurations that run this operating system are
                tried: ``linux`` or ``macos``. Enabled per-second macOS
                providers run without lease consent. Enrolled BYOC Macs also
                run without lease consent when targeted explicitly with
                ``isolation="host"`` and ``provider={"only": ["byoc"]}``.
                Providers with a 24-hour minimum lease (such as Daytona or
                InstaBox) require ``allow_reserved_lease=True`` or
                ``reservation={"accept_minimum_charge": True}``.
            reservation: ``{"accept_minimum_charge": True}`` with ``os="macos"``:
                explicit consent for a 24-hour reserved Mac lease (equivalent to
                ``allow_reserved_lease=True``). Charged in full even if the
                machine ends early or never starts, or reuses a Mac the project
                already bought. Not needed for per-second macOS providers or
                enrolled BYOC Macs.
            network: Outbound network rules, such as
                ``{"allow_domains": ["pypi.org"]}``. Left out, the network is open.
            provider: Which providers to try and how, such as
                ``{"only": ["daytona"]}``. It takes ``order``, ``only``,
                ``ignore`` (providers never to try), ``allow_fallbacks``,
                ``sort``, ``create_timeout_seconds`` and ``options`` (settings
                per provider).
            volumes: Volumes to mount, at most 8, each
                ``{"id": "vol_...", "path": "/data"}``, with ``"read_only": True``
                to mount it read-only (only Modal can). The first create that
                mounts a volume binds it to one provider and key. Every later
                create that mounts it runs only there, with no fallback to
                another provider.
            agent: ``codex``, ``claude-code`` or ``antigravity``: Meadow signs the agent in with a
                sign-in stored by ``agent_credentials.put`` before the machine is
                ``running``. Meadow does not install the agent.
            agent_sign_in: The name of the Claude Code sign-in to use. Left out,
                the one no create has used for longest.
            agents: One to three agents to sign in side by side, each
                ``{"agent": "codex"}`` with an optional ``"sign_in"`` name. Use it
                in place of ``agent`` and ``agent_sign_in``: the API refuses both.
            profile: Name of one of your personal agent profiles stored with
                ``agent_profiles.create``. Mutually exclusive with ``agent``,
                ``agent_sign_in`` and ``agents``.
            private_network_id: A network made with ``networks.create`` for the
                machine to join. Only the network's provider is tried.
            egress_secrets: Names of egress secrets stored with
                ``egress_secrets.set``. The provider adds each secret's header to
                outbound HTTPS requests to its hosts, so the value never enters
                the machine.
            machine_secrets: Names of project machine secrets stored with
                ``machine_secrets.set`` to write into the machine as env vars or
                mode 0600 files (at most 10). Needs the ``machine_secrets`` scope.
            model_access: Mint a machine-bound API key scoped to ``models`` and
                inject standard model SDK env vars. Pass ``{}`` to inherit the
                calling key's bounds.
            ttl_seconds: Longest lifetime in seconds, equivalent to
                ``timeout_seconds``. Mutually exclusive with ``timeout_seconds``
                and ``no_auto_stop``.
            no_auto_stop: Request an always-on machine with no auto-stop where
                allowed by spend limits and project policy.
            environment: Name or id of a project machine environment preset to
                apply at create.
            no_env: Permanently isolate this machine from owner env vars, secret
                files, GitHub access, agent sign-ins and repo setup scripts.
            auto_extend_while_active: Allow recent machine activity to extend its lifetime.
            expiring_warning_seconds: Seconds of notice for the machine.expiring webhook.
            auto_extend_on_prompt: Allow active prompt turns to extend this
                machine's finite TTL within spend limits and TTL caps.
            queue_timeout_seconds: Opt-in capacity queue deadline in seconds
                (1 to 86400). Requires an ``Idempotency-Key``.
            private_owner_only: Restrict machine access to the owning user.
            allow_reserved_lease: Allow 24-hour reserved macOS leases alongside
                per-second macOS providers (equivalent to
                ``reservation={"accept_minimum_charge": True}``). Leave
                ``False`` or unset for per-second macOS providers and enrolled
                BYOC Macs.
            labels: Your own key and value pairs. ``list(label=...)`` filters on them.
            registry_auth: ``{"username": ..., "password": ...}`` for a private ``image``.
            webhook_url: Where to send this machine's status events, in place of
                the project's.
            wait: Hold the call until the machine is ``running`` or ``failed``.
                Without it the machine comes back ``creating``: call
                ``wait_running`` before you use it.
            wait_timeout_seconds: The longest the server holds a ``wait`` call
                (300 by default, at most 900). Without ``timeout``, the client
                waits that long plus 30 seconds.
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client
                makes one, and every retry sends the same one, so a retry cannot
                start a second machine. With a session token none is made.
            extra_body: Fields to add to the JSON body, for a field this version
                has no argument for.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The machine: ``running`` with ``wait=True``, else usually ``creating``.

        Raises:
            MachineFailedError: the answer's machine is ``failed``, with or
                without ``wait``. It carries the machine id, the
                ``failure_reason`` as ``code``, the request id and the attempts.
                The failed machine runs nothing and costs nothing.
            BadRequestError: no provider can serve the create (code
                ``no_eligible_provider``; ``details`` says why each was left out).
            UnprocessableEntityError: no stored provider key can serve the
                create (code ``no_provider_key``).
            MeadowError: an empty ``idempotency_key``.

        Example::

            async with await client.machines.create(image="python:3.12-slim", wait=True) as machine:
                result = await machine.exec("python --version")
        """
        body = _machine_body(
            image=image,
            image_id=image_id,
            name=name,
            resources=resources,
            env=env,
            timeout_seconds=timeout_seconds,
            idle_timeout_seconds=idle_timeout_seconds,
            ports=ports,
            ssh=ssh,
            network=network,
            provider=provider,
            labels=labels,
            registry_auth=registry_auth,
            webhook_url=webhook_url,
            capabilities=capabilities,
            snapshot_id=snapshot_id,
            agent=agent,
            agent_sign_in=agent_sign_in,
            agents=agents,
            profile=profile,
            private_network_id=private_network_id,
            egress_secrets=egress_secrets,
            machine_secrets=machine_secrets,
            model_access=model_access,
            ttl_seconds=ttl_seconds,
            no_auto_stop=no_auto_stop,
            environment=environment,
            no_env=no_env,
            auto_extend_on_prompt=auto_extend_on_prompt,
            auto_extend_while_active=auto_extend_while_active,
            expiring_warning_seconds=expiring_warning_seconds,
            queue_timeout_seconds=queue_timeout_seconds,
            private_owner_only=private_owner_only,
            allow_reserved_lease=allow_reserved_lease,
            gpu=gpu,
            isolation=isolation,
            os=os,
            volumes=volumes,
            reservation=reservation,
        )
        call = ops.machines_create(
            body=body,
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
            timeout=timeout,
            extra_body=extra_body,
        )
        data = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        sent = ops.request_values(call)
        if _status(data) == "failed":
            raise _failed_error(self._client, data, sent=sent)
        return AsyncMachine(self._client, data, sent)

    async def create_batch(
        self,
        *,
        count: int,
        image: str | None = None,
        image_id: str | None = None,
        snapshot_id: str | None = None,
        name: str | None = None,
        resources: Mapping[str, Any] | None = None,
        gpu: str | Mapping[str, Any] | None = None,
        env: Mapping[str, str] | None = None,
        timeout_seconds: int | None = None,
        idle_timeout_seconds: int | None = None,
        ports: Sequence[int] | None = None,
        ssh: bool | None = None,
        capabilities: Sequence[str] | None = None,
        isolation: str | None = None,
        os: str | None = None,
        reservation: Mapping[str, Any] | None = None,
        network: Mapping[str, Any] | None = None,
        provider: Mapping[str, Any] | None = None,
        volumes: Sequence[Mapping[str, Any]] | None = None,
        agent: str | None = None,
        agent_sign_in: str | None = None,
        agents: Sequence[Mapping[str, Any]] | None = None,
        profile: str | None = None,
        private_network_id: str | None = None,
        egress_secrets: Sequence[str] | None = None,
        machine_secrets: Sequence[str] | None = None,
        model_access: Mapping[str, Any] | None = None,
        ttl_seconds: int | None = None,
        no_auto_stop: bool | None = None,
        environment: str | None = None,
        no_env: bool | None = None,
        auto_extend_on_prompt: bool | None = None,
        auto_extend_while_active: bool | None = None,
        expiring_warning_seconds: int | None = None,
        queue_timeout_seconds: int | None = None,
        private_owner_only: bool | None = None,
        allow_reserved_lease: bool | None = None,
        labels: Mapping[str, str] | None = None,
        registry_auth: Mapping[str, Any] | None = None,
        webhook_url: str | None = None,
        wait: bool = False,
        wait_timeout_seconds: int | None = None,
        idempotency_key: str | None = None,
        extra_body: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> list[AsyncMachine]:
        """Create ``count`` copies of a machine in one call, such as several
        machines from one snapshot.

        The limits and caps are checked for the whole batch, and one
        ``Idempotency-Key`` covers it. Each copy is its own machine with its
        own status: one copy can fail while the others run.

        Args:
            count: How many copies, from 1 to 20.
            image: The registry image to run, with its tag, such as
                ``python:3.12-slim``, or the id of a Meadow image (``img_...``).
                Leave ``image``, ``image_id`` and ``snapshot_id`` all out for the
                provider's default image: ``daytonaio/sandbox:0.11.0`` on
                Daytona, which has the desktop packages, and
                ``python:3.12-slim`` on Modal. E2B has no default image.
            image_id: An image made with ``images.create`` or
                ``images.register``, in place of ``image``.
            snapshot_id: Start from this snapshot (``snap_...``) in place of an
                image. The machine runs on the snapshot's provider and key.
                Leave ``resources`` out to get the snapshot's size.
            name: A label for people. It need not be unique.
            resources: The size, such as ``{"cpu": 1, "memory_mb": 1024}``.
                Left out, the API's default is 2 CPU and 4096 MB.
            gpu: One GPU of a type, such as ``"H100"``, or
                ``{"type": ["H100"], "count": 2}``. The same as ``resources``'s
                ``gpu``; when both are sent they must be equal.
            env: Environment variables for every command in the machine. The API
                never returns them.
            timeout_seconds: The longest lifetime, from 1 to 86400 seconds. The
                machine ends when it passes, also when your program has died.
            idle_timeout_seconds: End the machine after this many seconds with no
                call for it and no background command running.
            ports: Ports inside the machine to reach from outside. They cannot be
                added later. Read the address with ``get_port_access``.
            ssh: Make the machine reachable over SSH. It cannot be turned on
                later. Read the address and key with ``create_ssh_access``.
            capabilities: Names the provider must offer, such as ``["pause"]``,
                ``["ssh"]``, ``["docker"]`` or ``["desktop"]``. Only providers
                with all of them are tried. ``providers.list()`` lists them.
                ``["always_on"]``, with ``timeout_seconds`` left out, makes a
                machine with no end time (it needs the ``sandbox-always-on``
                feature and room in the project's ``max_always_on_machines``).
            isolation: ``host``, ``container``, ``gvisor`` or ``vm``: only
                provider configurations with this isolation or stronger are
                tried. Bare ``isolation="host"`` can still route to paid
                providers. To target an enrolled BYOC machine only, pass both
                ``isolation="host"`` and ``provider={"only": ["byoc"]}`` (for
                one-shot BYOC nodes, pass a startup ``command`` with no
                ``workdir`` via ``extra_body``).
            os: Only provider configurations that run this operating system are
                tried: ``linux`` or ``macos``. Enabled per-second macOS
                providers run without lease consent. Enrolled BYOC Macs also
                run without lease consent when targeted explicitly with
                ``isolation="host"`` and ``provider={"only": ["byoc"]}``.
                Providers with a 24-hour minimum lease (such as Daytona or
                InstaBox) require ``allow_reserved_lease=True`` or
                ``reservation={"accept_minimum_charge": True}``.
            reservation: ``{"accept_minimum_charge": True}`` with ``os="macos"``:
                explicit consent for a 24-hour reserved Mac lease (equivalent to
                ``allow_reserved_lease=True``). Charged in full even if the
                machine ends early or never starts, or reuses a Mac the project
                already bought. Not needed for per-second macOS providers or
                enrolled BYOC Macs.
            network: Outbound network rules, such as
                ``{"allow_domains": ["pypi.org"]}``. Left out, the network is open.
            provider: Which providers to try and how, such as
                ``{"only": ["daytona"]}``. It takes ``order``, ``only``,
                ``ignore`` (providers never to try), ``allow_fallbacks``,
                ``sort``, ``create_timeout_seconds`` and ``options`` (settings
                per provider).
            volumes: Volumes to mount, at most 8, each
                ``{"id": "vol_...", "path": "/data"}``, with ``"read_only": True``
                to mount it read-only (only Modal can). The first create that
                mounts a volume binds it to one provider and key. Every later
                create that mounts it runs only there, with no fallback to
                another provider.
            agent: ``codex``, ``claude-code`` or ``antigravity``: Meadow signs the agent in with a
                sign-in stored by ``agent_credentials.put`` before the machine is
                ``running``. Meadow does not install the agent.
            agent_sign_in: The name of the Claude Code sign-in to use. Left out,
                the one no create has used for longest.
            agents: One to three agents to sign in side by side, each
                ``{"agent": "codex"}`` with an optional ``"sign_in"`` name. Use it
                in place of ``agent`` and ``agent_sign_in``: the API refuses both.
            profile: Name of one of your personal agent profiles stored with
                ``agent_profiles.create``. Mutually exclusive with ``agent``,
                ``agent_sign_in`` and ``agents``.
            private_network_id: A network made with ``networks.create`` for the
                machine to join. Only the network's provider is tried.
            egress_secrets: Names of egress secrets stored with
                ``egress_secrets.set``. The provider adds each secret's header to
                outbound HTTPS requests to its hosts, so the value never enters
                the machine.
            machine_secrets: Names of project machine secrets stored with
                ``machine_secrets.set`` to write into each copy (at most 10).
                Needs the ``machine_secrets`` scope.
            model_access: Mint a machine-bound API key scoped to ``models`` and
                inject standard model SDK env vars. Pass ``{}`` to inherit the
                calling key's bounds.
            ttl_seconds: Longest lifetime in seconds, equivalent to
                ``timeout_seconds``. Mutually exclusive with ``timeout_seconds``
                and ``no_auto_stop``.
            no_auto_stop: Request an always-on machine with no auto-stop where
                allowed by spend limits and project policy.
            environment: Name or id of a project machine environment preset to
                apply at create.
            no_env: Permanently isolate this machine from owner env vars, secret
                files, GitHub access, agent sign-ins and repo setup scripts.
            auto_extend_while_active: Allow recent machine activity to extend its lifetime.
            expiring_warning_seconds: Seconds of notice for the machine.expiring webhook.
            auto_extend_on_prompt: Allow active prompt turns to extend this
                machine's finite TTL within spend limits and TTL caps.
            queue_timeout_seconds: Opt-in capacity queue deadline in seconds
                (1 to 86400). Requires an ``Idempotency-Key``.
            private_owner_only: Restrict machine access to the owning user.
            allow_reserved_lease: Allow 24-hour reserved macOS leases alongside
                per-second macOS providers (equivalent to
                ``reservation={"accept_minimum_charge": True}``). Leave
                ``False`` or unset for per-second macOS providers and enrolled
                BYOC Macs.
            labels: Your own key and value pairs. ``list(label=...)`` filters on them.
            registry_auth: ``{"username": ..., "password": ...}`` for a private ``image``.
            webhook_url: Where to send this machine's status events, in place of
                the project's.
            wait: Hold the call until every copy is ``running`` or ``failed``.
                Without it the copies come back ``creating``.
            wait_timeout_seconds: The longest the server holds a ``wait`` call
                (300 by default, at most 900). Without ``timeout``, the client
                waits that long plus 30 seconds.
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client
                makes one, so a retry cannot start a second batch. With a session
                token none is made.
            extra_body: Fields to add to the JSON body.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The copies, in batch order.

        Raises:
            MachineFailedError: a copy is ``failed``, or the batch has an
                ``error`` in place of a copy. The error describes the first
                failed copy. Its ``started_machine_ids`` lists the copies that did
                not fail: they keep running, and cost money, until you delete
                them, for example with
                ``for sid in err.started_machine_ids: client.machines.delete(sid)``.
            BadRequestError: no provider can serve the create (code
                ``no_eligible_provider``).
            UnprocessableEntityError: no stored provider key can serve the
                create (code ``no_provider_key``).

        Example::

            copies = await client.machines.create_batch(count=3, snapshot_id=snapshot.id, wait=True)
        """
        body = _machine_body(
            image=image,
            image_id=image_id,
            name=name,
            resources=resources,
            env=env,
            timeout_seconds=timeout_seconds,
            idle_timeout_seconds=idle_timeout_seconds,
            ports=ports,
            ssh=ssh,
            network=network,
            provider=provider,
            labels=labels,
            registry_auth=registry_auth,
            webhook_url=webhook_url,
            capabilities=capabilities,
            snapshot_id=snapshot_id,
            agent=agent,
            agent_sign_in=agent_sign_in,
            agents=agents,
            profile=profile,
            private_network_id=private_network_id,
            egress_secrets=egress_secrets,
            machine_secrets=machine_secrets,
            model_access=model_access,
            ttl_seconds=ttl_seconds,
            no_auto_stop=no_auto_stop,
            environment=environment,
            no_env=no_env,
            auto_extend_on_prompt=auto_extend_on_prompt,
            auto_extend_while_active=auto_extend_while_active,
            expiring_warning_seconds=expiring_warning_seconds,
            queue_timeout_seconds=queue_timeout_seconds,
            private_owner_only=private_owner_only,
            allow_reserved_lease=allow_reserved_lease,
            gpu=gpu,
            isolation=isolation,
            os=os,
            volumes=volumes,
            reservation=reservation,
        )
        call = ops.machines_create_batch(
            body={**body, "count": count},
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
            timeout=timeout,
            extra_body=extra_body,
        )
        batch = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        sent = ops.request_values(call)
        return [AsyncMachine(self._client, data, sent) for data in _check_batch(self._client, batch, sent)]

    async def preview_route(
        self,
        *,
        image: str | None = None,
        image_id: str | None = None,
        snapshot_id: str | None = None,
        name: str | None = None,
        resources: Mapping[str, Any] | None = None,
        gpu: str | Mapping[str, Any] | None = None,
        env: Mapping[str, str] | None = None,
        timeout_seconds: int | None = None,
        idle_timeout_seconds: int | None = None,
        ports: Sequence[int] | None = None,
        ssh: bool | None = None,
        capabilities: Sequence[str] | None = None,
        isolation: str | None = None,
        os: str | None = None,
        reservation: Mapping[str, Any] | None = None,
        network: Mapping[str, Any] | None = None,
        provider: Mapping[str, Any] | None = None,
        volumes: Sequence[Mapping[str, Any]] | None = None,
        agent: str | None = None,
        agent_sign_in: str | None = None,
        agents: Sequence[Mapping[str, Any]] | None = None,
        profile: str | None = None,
        private_network_id: str | None = None,
        egress_secrets: Sequence[str] | None = None,
        machine_secrets: Sequence[str] | None = None,
        model_access: Mapping[str, Any] | None = None,
        ttl_seconds: int | None = None,
        no_auto_stop: bool | None = None,
        environment: str | None = None,
        no_env: bool | None = None,
        auto_extend_on_prompt: bool | None = None,
        auto_extend_while_active: bool | None = None,
        expiring_warning_seconds: int | None = None,
        queue_timeout_seconds: int | None = None,
        private_owner_only: bool | None = None,
        allow_reserved_lease: bool | None = None,
        labels: Mapping[str, str] | None = None,
        registry_auth: Mapping[str, Any] | None = None,
        webhook_url: str | None = None,
        extra_body: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MachineRoute:
        """Show where a create with these fields would go, without creating anything.

        It takes the fields of ``create``, reserves nothing and calls no provider.

        Args:
            image: The registry image to run, with its tag, such as
                ``python:3.12-slim``, or the id of a Meadow image (``img_...``).
                Leave ``image``, ``image_id`` and ``snapshot_id`` all out for the
                provider's default image: ``daytonaio/sandbox:0.11.0`` on
                Daytona, which has the desktop packages, and
                ``python:3.12-slim`` on Modal. E2B has no default image.
            image_id: An image made with ``images.create`` or
                ``images.register``, in place of ``image``.
            snapshot_id: Start from this snapshot (``snap_...``) in place of an
                image. The machine runs on the snapshot's provider and key.
                Leave ``resources`` out to get the snapshot's size.
            name: A label for people. It need not be unique.
            resources: The size, such as ``{"cpu": 1, "memory_mb": 1024}``.
                Left out, the API's default is 2 CPU and 4096 MB.
            gpu: One GPU of a type, such as ``"H100"``, or
                ``{"type": ["H100"], "count": 2}``. The same as ``resources``'s
                ``gpu``; when both are sent they must be equal.
            env: Environment variables for every command in the machine. The API
                never returns them.
            timeout_seconds: The longest lifetime, from 1 to 86400 seconds. The
                machine ends when it passes, also when your program has died.
            idle_timeout_seconds: End the machine after this many seconds with no
                call for it and no background command running.
            ports: Ports inside the machine to reach from outside. They cannot be
                added later. Read the address with ``get_port_access``.
            ssh: Make the machine reachable over SSH. It cannot be turned on
                later. Read the address and key with ``create_ssh_access``.
            capabilities: Names the provider must offer, such as ``["pause"]``,
                ``["ssh"]``, ``["docker"]`` or ``["desktop"]``. Only providers
                with all of them are tried. ``providers.list()`` lists them.
                ``["always_on"]``, with ``timeout_seconds`` left out, makes a
                machine with no end time (it needs the ``sandbox-always-on``
                feature and room in the project's ``max_always_on_machines``).
            isolation: ``host``, ``container``, ``gvisor`` or ``vm``: only
                provider configurations with this isolation or stronger are
                tried. Bare ``isolation="host"`` can still route to paid
                providers. To target an enrolled BYOC machine only, pass both
                ``isolation="host"`` and ``provider={"only": ["byoc"]}`` (for
                one-shot BYOC nodes, pass a startup ``command`` with no
                ``workdir`` via ``extra_body``).
            os: Only provider configurations that run this operating system are
                tried: ``linux`` or ``macos``. Enabled per-second macOS
                providers run without lease consent. Enrolled BYOC Macs also
                run without lease consent when targeted explicitly with
                ``isolation="host"`` and ``provider={"only": ["byoc"]}``.
                Providers with a 24-hour minimum lease (such as Daytona or
                InstaBox) require ``allow_reserved_lease=True`` or
                ``reservation={"accept_minimum_charge": True}``.
            reservation: ``{"accept_minimum_charge": True}`` with ``os="macos"``:
                explicit consent for a 24-hour reserved Mac lease (equivalent to
                ``allow_reserved_lease=True``). Charged in full even if the
                machine ends early or never starts, or reuses a Mac the project
                already bought. Not needed for per-second macOS providers or
                enrolled BYOC Macs.
            network: Outbound network rules, such as
                ``{"allow_domains": ["pypi.org"]}``. Left out, the network is open.
            provider: Which providers to try and how, such as
                ``{"only": ["daytona"]}``. It takes ``order``, ``only``,
                ``ignore`` (providers never to try), ``allow_fallbacks``,
                ``sort``, ``create_timeout_seconds`` and ``options`` (settings
                per provider).
            volumes: Volumes to mount, at most 8, each
                ``{"id": "vol_...", "path": "/data"}``, with ``"read_only": True``
                to mount it read-only (only Modal can). The first create that
                mounts a volume binds it to one provider and key. Every later
                create that mounts it runs only there, with no fallback to
                another provider.
            agent: ``codex``, ``claude-code`` or ``antigravity``: Meadow signs the agent in with a
                sign-in stored by ``agent_credentials.put`` before the machine is
                ``running``. Meadow does not install the agent.
            agent_sign_in: The name of the Claude Code sign-in to use. Left out,
                the one no create has used for longest.
            agents: One to three agents to sign in side by side, each
                ``{"agent": "codex"}`` with an optional ``"sign_in"`` name. Use it
                in place of ``agent`` and ``agent_sign_in``: the API refuses both.
            profile: Name of one of your personal agent profiles stored with
                ``agent_profiles.create``. Mutually exclusive with ``agent``,
                ``agent_sign_in`` and ``agents``.
            private_network_id: A network made with ``networks.create`` for the
                machine to join. Only the network's provider is tried.
            egress_secrets: Names of egress secrets stored with
                ``egress_secrets.set``. The provider adds each secret's header to
                outbound HTTPS requests to its hosts, so the value never enters
                the machine.
            machine_secrets: Names of project machine secrets stored with
                ``machine_secrets.set`` to write into the machine (at most 10).
                Needs the ``machine_secrets`` scope.
            model_access: Mint a machine-bound API key scoped to ``models`` and
                inject standard model SDK env vars. Pass ``{}`` to inherit the
                calling key's bounds.
            ttl_seconds: Longest lifetime in seconds, equivalent to
                ``timeout_seconds``. Mutually exclusive with ``timeout_seconds``
                and ``no_auto_stop``.
            no_auto_stop: Request an always-on machine with no auto-stop where
                allowed by spend limits and project policy.
            environment: Name or id of a project machine environment preset to
                apply at create.
            no_env: Permanently isolate this machine from owner env vars, secret
                files, GitHub access, agent sign-ins and repo setup scripts.
            auto_extend_while_active: Allow recent machine activity to extend its lifetime.
            expiring_warning_seconds: Seconds of notice for the machine.expiring webhook.
            auto_extend_on_prompt: Allow active prompt turns to extend this
                machine's finite TTL within spend limits and TTL caps.
            queue_timeout_seconds: Opt-in capacity queue deadline in seconds
                (1 to 86400). Requires an ``Idempotency-Key``.
            private_owner_only: Restrict machine access to the owning user.
            allow_reserved_lease: Allow 24-hour reserved macOS leases alongside
                per-second macOS providers (equivalent to
                ``reservation={"accept_minimum_charge": True}``). Leave
                ``False`` or unset for per-second macOS providers and enrolled
                BYOC Macs.
            labels: Your own key and value pairs. ``list(label=...)`` filters on them.
            registry_auth: ``{"username": ..., "password": ...}`` for a private ``image``.
            webhook_url: Where to send this machine's status events, in place of
                the project's.
            extra_body: Fields to add to the JSON body.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The providers a create would try, in order, in ``candidates``, and
            the ones it would leave out, with why, in ``excluded``.
        """
        body = _machine_body(
            image=image,
            image_id=image_id,
            name=name,
            resources=resources,
            env=env,
            timeout_seconds=timeout_seconds,
            idle_timeout_seconds=idle_timeout_seconds,
            ports=ports,
            ssh=ssh,
            network=network,
            provider=provider,
            labels=labels,
            registry_auth=registry_auth,
            webhook_url=webhook_url,
            capabilities=capabilities,
            snapshot_id=snapshot_id,
            agent=agent,
            agent_sign_in=agent_sign_in,
            agents=agents,
            profile=profile,
            private_network_id=private_network_id,
            egress_secrets=egress_secrets,
            machine_secrets=machine_secrets,
            model_access=model_access,
            ttl_seconds=ttl_seconds,
            no_auto_stop=no_auto_stop,
            environment=environment,
            no_env=no_env,
            auto_extend_on_prompt=auto_extend_on_prompt,
            auto_extend_while_active=auto_extend_while_active,
            expiring_warning_seconds=expiring_warning_seconds,
            queue_timeout_seconds=queue_timeout_seconds,
            private_owner_only=private_owner_only,
            allow_reserved_lease=allow_reserved_lease,
            gpu=gpu,
            isolation=isolation,
            os=os,
            volumes=volumes,
            reservation=reservation,
        )
        call = ops.machines_preview_route(body=body, timeout=timeout, extra_body=extra_body)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def get(
        self,
        machine_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Read a machine.

        Args:
            machine_id: The machine id (``mch_...``).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The machine.

        Raises:
            NotFoundError: no machine in this project has this id.
        """
        return AsyncMachine(
            self._client,
            await self._client._run(
                ops.machines_get(machine_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
            ),
        )

    async def status(
        self,
        machine_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MachineStatusSnapshot:
        """Read a machine's stored status passively.

        This call never updates ``last_activity_at``, never acquires a lease,
        and never calls the provider. Use it for passive polling when you want
        ``idle_timeout_seconds`` to keep firing.

        Args:
            machine_id: The machine id (``mch_...``).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The stored status snapshot.

        Raises:
            NotFoundError: no machine in this project has this id.
        """
        return await self._client._run(
            ops.machines_status(machine_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def list(
        self,
        *,
        status: str | None = None,
        active_only: bool | None = None,
        label: Sequence[str] | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[AsyncMachine]:
        """List machines, newest first.

        Args:
            status: Only machines with this status: ``queued``, ``creating``,
                ``running``, ``paused``, ``terminating``, ``terminated`` or
                ``failed``.
            active_only: Set to True to return only active (non-terminal)
                machines: ``queued``, ``creating``, ``running``, ``paused`` or
                ``terminating``.
            label: Only machines with every one of these labels, each written
                ``key=value``.
            limit: The page size, from 1 to 200.
            cursor: The ``next_cursor`` of the previous page. Left out for the
                first page.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The first page. ``async for`` over it yields every machine and fetches
            the next pages as needed, with the same filters and options.

        Example::

            async for machine in await client.machines.list(status="running"):
                print(machine.id, machine.created_at)
        """

        async def fetch(next_cursor: str) -> AsyncCursorPage[AsyncMachine]:
            return await self.list(
                status=status,
                active_only=active_only,
                label=label,
                limit=limit,
                cursor=next_cursor,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )

        call = ops.machines_list(
            status=status, active_only=active_only, label=label, limit=limit, cursor=cursor, timeout=timeout
        )
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers),
            fetch,
            lambda data: AsyncMachine(self._client, data),
        )

    async def update(
        self,
        machine_id: str,
        *,
        network: Mapping[str, Any] | None | NotGiven = NOT_GIVEN,
        resources: Mapping[str, Any] | None = None,
        extend_by_seconds: int | None = None,
        timeout_seconds: int | None = None,
        idle_timeout_seconds: int | None | NotGiven = NOT_GIVEN,
        labels: Mapping[str, str] | None = None,
        extra_body: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Change a machine. Only the arguments you pass are sent, so a
        field you leave out keeps its value.

        Args:
            machine_id: The machine id.
            network: The new rule set, which replaces the old one as a whole.
                None opens the network. Left out, the rules stay.
            resources: A new size, such as ``{"cpu": 4, "memory_mb": 8192}``
                (behind the ``sandbox-resize`` feature).
            extend_by_seconds: Add seconds to the current lifetime. Automatic retries are disabled.
            timeout_seconds: The new total lifetime in seconds from
                ``started_at``. It can only grow (behind the
                ``sandbox-extend-lifetime`` feature).
            idle_timeout_seconds: The new idle timeout in seconds. None sends
                null, which turns the idle timeout off. Left out, it stays as it
                is. Works on a running or paused machine.
            labels: Labels that replace yours as a whole. ``{}`` clears them
                (behind the ``sandbox-labels`` feature).
            extra_body: Fields to add to the JSON body, for a field this version
                has no argument for, such as ``env``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The machine after the change.

        Raises:
            ConflictError: the machine is not in a state that accepts the change.
        """
        body = _not_none(
            resources=dict(resources) if resources is not None else None,
            extend_by_seconds=extend_by_seconds,
            timeout_seconds=timeout_seconds,
            labels=dict(labels) if labels is not None else None,
        )
        if not isinstance(network, NotGiven):
            # The API replaces the whole rule set and takes no null: ``{}`` is
            # the open network, which is what None asks for.
            body["network"] = dict(network) if network is not None else {}
        if not isinstance(idle_timeout_seconds, NotGiven):
            body["idle_timeout_seconds"] = idle_timeout_seconds
        call = ops.machines_update(machine_id, body=body, extra_body=extra_body, timeout=timeout)
        if "extend_by_seconds" in call.json:
            max_retries = 0
        return AsyncMachine(
            self._client, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        )

    async def wait_running(
        self,
        machine_id: str,
        *,
        timeout: float = 300.0,
        interval: float = 1.0,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Poll a machine until it is running.

        The same as ``(await client.machines.get(machine_id)).wait_running()``,
        with ``timeout`` bounding the first read too.

        Args:
            machine_id: The machine id.
            timeout: The longest wait in seconds, every poll included. No sleep or
                poll runs past it.
            interval: Seconds between polls, above 0.
            max_retries: Retries for each poll, in place of the client's.
            extra_headers: Headers for each poll. They cannot set ``Authorization``.

        Returns:
            The running machine.

        Raises:
            MeadowError: the machine ended as ``failed``, ``terminating`` or
                ``terminated``, or it was not running when ``timeout`` passed.
                Also raised, before any request, when ``interval`` is not above 0.
        """
        ops.check_seconds(interval, "interval")
        deadline = time.monotonic() + timeout
        client_limit = self._client.timeout
        bounded = client_limit is None or timeout < client_limit
        try:
            machine = await self.get(
                machine_id,
                timeout=timeout if bounded else client_limit,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )
        except APITimeoutError:
            if not bounded:
                raise
            raise _wait_ended("creating") from None
        return await machine.wait_running(
            timeout=max(0.0, deadline - time.monotonic()),
            interval=interval,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def delete(
        self,
        machine_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine | None:
        """Delete a machine. A 404 with the code ``machine_not_found`` is not
        an error: the machine is already gone. Any other 404, such as one for a
        wrong ``base_url`` path, raises NotFoundError.

        Args:
            machine_id: The machine id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            None when the machine is gone (204), or the machine in
            ``terminating`` when the provider is slow and Meadow finishes the
            teardown in the background (202).
        """
        try:
            data = await self._client._run(
                ops.machines_delete(machine_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
            )
        except NotFoundError as err:
            if err.code != "machine_not_found":
                raise
            return None
        return None if data is None else AsyncMachine(self._client, data)

    async def exec(
        self,
        machine_id: str,
        command: str | Sequence[str],
        *,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        timeout_seconds: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ExecResult:
        """Run a command and wait for it to end.

        It is not resent after a 5xx, a timeout or a lost connection, since a
        second send could run the command twice. A 429, a 503 the server
        marks safe, and a connection that never opened are still retried.

        Args:
            machine_id: The machine id.
            command: The command. A string runs through ``sh -c``; a list runs as
                given, with no shell.
            cwd: The working directory. Left out, the image's.
            env: Extra environment variables for this command. An empty map is
                not sent.
            user: The user name or uid to run as. Left out, the image's user.
            timeout_seconds: Kill the command after this many seconds (600 by
                default). Without ``timeout``, the client waits that long plus 30
                seconds.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            ``exit_code``, ``stdout``, ``stderr`` and ``timed_out``.

        Raises:
            ConflictError: the machine is not running.

        Example::

            result = await client.machines.exec(machine_id, ["python", "-c", "print(6 * 7)"])
            print(result.exit_code, result.stdout)
        """
        body = {
            "command": ops.command_body(command),
            "cwd": cwd,
            "env": dict(env) if env else None,
            "user": user,
            "timeout_seconds": timeout_seconds,
        }
        call = ops.machines_exec(machine_id, body=body, idempotency_key=None, timeout=timeout)
        return cast(ExecResult, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers))

    async def exec_background(
        self,
        machine_id: str,
        command: str | Sequence[str],
        *,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        timeout_seconds: int | None = None,
        stdin: bool | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Exec:
        """Start a command and return at once, while it keeps running.

        Read its output with ``get_exec``, send it input with ``write_stdin`` and
        stop it with ``kill_exec``.

        Args:
            machine_id: The machine id.
            command: The command. A string runs through ``sh -c``; a list runs as
                given, with no shell.
            cwd: The working directory. Left out, the image's.
            env: Extra environment variables for this command. An empty map is
                not sent.
            user: The user name or uid to run as. Left out, the image's user.
            timeout_seconds: Kill the command after this many seconds. Left out,
                it runs until it exits, is killed, or the machine ends.
            stdin: Keep the command's stdin open for ``write_stdin``.
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client
                makes one, so a retry cannot start the command twice. With a
                session token none is made.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The command, with the ``id`` to pass to ``get_exec``.
        """
        body = {
            "command": ops.command_body(command),
            "cwd": cwd,
            "env": dict(env) if env else None,
            "user": user,
            "timeout_seconds": timeout_seconds,
            "stdin": stdin,
            "background": True,
        }
        call = ops.machines_exec(machine_id, body=body, idempotency_key=idempotency_key, timeout=timeout)
        return cast(Exec, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers))

    async def exec_stream(
        self,
        machine_id: str,
        command: str | Sequence[str],
        *,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        timeout_seconds: int | None = None,
        idle_timeout: float | None | NotGiven = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncIterator[ExecEvent]:
        """Run a command and yield its output as it comes.

        Like ``exec``, it is not resent after a 5xx or a lost connection. The
        stream lasts as long as the command, but it may not go quiet for longer
        than ``idle_timeout``: Meadow sends a keepalive after 15 quiet seconds,
        so a longer silence means the connection or the server is gone. Closing
        the iterator early closes the connection. A streamed command has no
        id; run one you may need to stop or read again with
        ``exec_background`` and ``wait_exec``.

        Args:
            machine_id: The machine id.
            command: The command. A string runs through ``sh -c``; a list runs as
                given, with no shell.
            cwd: The working directory. Left out, the image's.
            env: Extra environment variables for this command. An empty map is
                not sent.
            user: The user name or uid to run as. Left out, the image's user.
            timeout_seconds: Kill the command after this many seconds (600 by default).
            idle_timeout: Seconds the stream may send no bytes (a keepalive
                counts) before ``ExecStreamTimeoutError``. Left out, 120, or
                ``timeout_seconds`` plus 30 when that is longer, for a server
                that sends no keepalives. None for no limit.
            max_retries: Retries for this call, in place of the client's.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Yields:
            ``stdout`` and ``stderr`` events, then one ``exit`` event with
            ``exit_code``.

        Raises:
            ExecStreamError: the stream sent an ``error`` event, ended without an
                ``exit`` event, or sent a line or an event over its size limit.
            ExecStreamTimeoutError: the stream sent nothing for ``idle_timeout``
                seconds. The command may still be running.
            APITimeoutError: the response headers did not come within
                ``idle_timeout`` seconds.

        Example::

            async for event in client.machines.exec_stream(machine_id, "make test"):
                if event.event == "stdout":
                    print(event.data, end="")
        """
        body = {
            "command": ops.command_body(command),
            "cwd": cwd,
            "env": dict(env) if env else None,
            "user": user,
            "timeout_seconds": timeout_seconds,
        }
        idle = ops.stream_idle_timeout(idle_timeout, timeout_seconds)
        call = ops.machines_exec(
            machine_id, body=body, idempotency_key=None, timeout=None, stream=True, read_timeout=idle
        )
        response = await self._client._send(call, max_retries=max_retries, extra_headers=extra_headers)
        parser = ExecStreamParser()
        exited = False
        try:
            async for chunk in _body_chunks(response, limit=None, deadline=None):
                for event in parser.feed(chunk):
                    exited = _check_event(event, self._client, call) or exited
                    yield event
            for event in parser.finish():
                exited = _check_event(event, self._client, call) or exited
                yield event
        except StreamTooLarge as err:
            raise ExecStreamError(err.safe_message) from None
        except APITimeoutError:
            # A stream's only timeout is its read timeout, so this is a
            # silence of idle seconds.
            raise ExecStreamTimeoutError(idle_timeout=cast(float, idle)) from None
        finally:
            await _close_quietly(response)
        if not exited:
            raise ExecStreamError("the exec stream ended without an exit event")

    async def get_exec(
        self,
        machine_id: str,
        exec_id: str,
        *,
        stdout_offset: int | None = None,
        stderr_offset: int | None = None,
        wait_seconds: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Exec:
        """Read a background command and its output.

        Output is read by offset, so a dropped connection loses nothing: pass
        the offsets the previous read returned.

        Args:
            machine_id: The machine id.
            exec_id: The command id from ``exec_background``.
            stdout_offset: Return stdout from this byte on.
            stderr_offset: Return stderr from this byte on.
            wait_seconds: Hold the call up to this many seconds for new output or
                the end of the command. Without ``timeout``, the client waits that
                long plus 60 seconds.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The command: its ``status``, the output after the offsets, the next
            offsets, and ``exit_code`` once it has ended.
        """
        call = ops.machines_get_exec(
            machine_id,
            exec_id,
            stdout_offset=stdout_offset,
            stderr_offset=stderr_offset,
            wait_seconds=wait_seconds,
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def kill_exec(
        self,
        machine_id: str,
        exec_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Exec:
        """Stop a background command and the processes it left running. Calling
        it twice, or on a command that has ended, is not an error.

        Args:
            machine_id: The machine id.
            exec_id: The command id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The command's final state.
        """
        return await self._client._run(
            ops.machines_kill_exec(machine_id, exec_id, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def wait_exec(
        self,
        machine_id: str,
        exec_id: str,
        *,
        timeout: float | None = 300.0,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Exec:
        """Wait for a background command to end, and return it with all of its
        output.

        It reads the command with ``get_exec`` in a loop, each read held by the
        server for up to 60 seconds (``wait_seconds``), and passes on the
        offsets, so a dropped connection loses nothing. Any status but
        ``running`` is final. The output is kept in memory: Meadow keeps at
        most 16 MiB of each stream.

        Args:
            machine_id: The machine id.
            exec_id: The command id from ``exec_background``.
            timeout: The longest wait in seconds, every read included. None for
                no limit. The last read can end up to a second after it. A read
                that fails after the client's retries ends the wait with its
                error, so a stalled connection is bounded by the client's
                ``timeout`` for each read.
            max_retries: Retries for each read, in place of the client's.
            extra_headers: Headers for each read. They cannot set ``Authorization``.

        Returns:
            The command's final state, with ``stdout`` and ``stderr`` holding
            all of the output Meadow kept, and ``stdout_truncated`` or
            ``stderr_truncated`` set when any read had it set.

        Raises:
            MeadowError: the command was still running when ``timeout`` passed.
                It keeps running: wait again, or stop it with ``kill_exec``.
                Also raised, before any read, when ``timeout`` is not above 0.

        Example::

            started = await client.machines.exec_background(machine_id, "make test")
            done = await client.machines.wait_exec(machine_id, started.id, timeout=1800)
            print(done.status, done.exit_code, done.stdout)
        """
        if timeout is not None:
            ops.check_seconds(timeout, "timeout")
        deadline = None if timeout is None else time.monotonic() + timeout
        stdout: list[str] = []
        stderr: list[str] = []
        stdout_offset = stderr_offset = 0
        truncated = {"stdout": False, "stderr": False}
        while True:
            wait = ops.EXEC_WAIT_SECONDS
            if deadline is not None:
                # At least 1, so the server holds each read and the last
                # second before the deadline is not a busy loop.
                wait = max(1, min(ops.EXEC_WAIT_SECONDS, int(deadline - time.monotonic())))
            current = await self.get_exec(
                machine_id,
                exec_id,
                stdout_offset=stdout_offset,
                stderr_offset=stderr_offset,
                wait_seconds=wait,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )
            out = current.stdout if isinstance(current.stdout, str) else ""
            err = current.stderr if isinstance(current.stderr, str) else ""
            stdout.append(out)
            stderr.append(err)
            if isinstance(current.stdout_offset, int):
                stdout_offset = current.stdout_offset
            if isinstance(current.stderr_offset, int):
                stderr_offset = current.stderr_offset
            truncated["stdout"] = truncated["stdout"] or current.stdout_truncated is True
            truncated["stderr"] = truncated["stderr"] or current.stderr_truncated is True
            if _status(current) != "running":
                # One read returns at most 1 MiB of each stream: read on
                # until both come back empty.
                if out or err:
                    continue
                final = attrs.evolve(
                    current,
                    stdout="".join(stdout),
                    stderr="".join(stderr),
                    stdout_truncated=truncated["stdout"] or UNSET,
                    stderr_truncated=truncated["stderr"] or UNSET,
                )
                final.additional_properties = dict(current.additional_properties)
                final._request_id = current._request_id
                return final
            if deadline is not None and time.monotonic() >= deadline:
                raise MeadowError("the command was still running when the wait ended; it keeps running")

    async def write_stdin(
        self,
        machine_id: str,
        exec_id: str,
        data: str,
        *,
        close: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Send input to a background command started with ``stdin=True``.

        It is not resent after a 5xx, a timeout or a lost connection, since a
        second send could deliver the input twice.

        Args:
            machine_id: The machine id.
            exec_id: The command id.
            data: The text to write.
            close: Close stdin after this write.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client._run(
            ops.machines_write_stdin(machine_id, exec_id, data=data, close=close, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def pause(
        self,
        machine_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Pause a machine. Its files stay; its processes end. Exec, files,
        ports and SSH return 409 until ``resume``. Only a machine created with
        ``capabilities=["pause"]`` can pause. A paused machine still counts
        toward ``max_machines``.

        Args:
            machine_id: The machine id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The machine, ``paused``, with ``paused_at`` set.

        Raises:
            BadRequestError: the machine cannot pause (code ``unsupported``).
            ConflictError: the machine is not running.
        """
        call = ops.machines_pause(machine_id, timeout=timeout)
        return AsyncMachine(
            self._client, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        )

    async def resume(
        self,
        machine_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Start a paused machine again, with the files it had. Processes start fresh.

        Args:
            machine_id: The machine id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The machine, ``running``.

        Raises:
            ConflictError: the machine is not paused.
        """
        call = ops.machines_resume(machine_id, timeout=timeout)
        return AsyncMachine(
            self._client, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        )

    async def snapshot(
        self,
        machine_id: str,
        *,
        memory: bool | None = None,
        end_machine: bool | None = None,
        name: str | None = None,
        ttl_seconds: int | None = None,
        wait: bool = False,
        wait_timeout_seconds: int | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Snapshot:
        """Save a running machine's files as a snapshot, to start new machines
        from with ``create(snapshot_id=...)`` or ``create_batch``. The source
        keeps running unless ``end_machine`` is set. A machine created with
        ``agent`` cannot be snapshotted.

        Args:
            machine_id: The machine id. It must be ``running``.
            memory: Also save memory and running processes. Modal needs
                ``end_machine=True`` with it; E2B does not.
            end_machine: End the source machine once the snapshot is saved.
            name: A label for people.
            ttl_seconds: Delete the snapshot after this many seconds, from 1 to
                31536000. Left out, a files-only snapshot is kept 30 days.
            wait: Hold the call until the snapshot is ``ready`` or ``failed``.
            wait_timeout_seconds: The longest the server holds a ``wait`` call
                (600 by default, at most 1800). Without ``timeout``, the client
                waits that long plus 30 seconds.
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client
                makes one, so a retry cannot save a second snapshot. With a
                session token none is made.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The snapshot, ``creating`` until the provider has saved it. Call
            ``snapshots.wait_ready(snapshot.id)`` before you start from it.

        Raises:
            ConflictError: the machine is not running.
        """
        body = {"memory": memory, "end_machine": end_machine, "name": name, "ttl_seconds": ttl_seconds}
        call = ops.machines_snapshot(
            machine_id,
            body=body,
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def get_desktop_screen(
        self,
        machine_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> bytes:
        """A PNG of a machine's screen. Meadow starts the desktop on the first
        desktop call. Available on providers with the ``desktop`` capability
        (check ``providers.list()``), on an image with desktop packages when
        the provider runs custom images (such as Daytona's default image).

        Args:
            machine_id: The machine id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The PNG image's bytes.

        Raises:
            BadRequestError: the machine has no desktop (code ``unsupported``;
                ``details`` names the missing capability or packages).
        """
        call = ops.machines_get_desktop_screen(machine_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def get_desktop_stream(
        self,
        machine_id: str,
        *,
        ttl_seconds: int | None = None,
        view_only: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> DesktopStream:
        """A short-lived bearer link that opens a machine's live desktop, for a
        person or an agent to watch it or take over. Anyone who holds the link
        can use it until ``expires_at``: do not log it. Available on providers
        with the ``desktop_stream`` capability across Linux and macOS (check
        ``providers.list()``); it needs the account's ``desktop-stream``
        feature.

        Args:
            machine_id: The machine id.
            ttl_seconds: How long the link works, from 60 to 14400 seconds (900
                by default). Meadow shortens it to the machine's remaining
                lifetime.
            view_only: True for a link that shows the desktop and drops all input.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The link: ``kind`` is ``meadow_proxy`` (``url`` opens Meadow's viewer
            page, and ``websocket_url`` with ``ticket`` serves your own VNC
            client), ``novnc_page`` or ``vnc_websocket``. ``expires_at`` and
            ``view_only`` say what it allows. Its ``url``, ``websocket_url`` and
            ``ticket`` are credentials.

        Raises:
            FeatureDisabledError: the ``desktop-stream`` feature is off for the account.
            BadRequestError: the machine has no live desktop (code ``unsupported``).
        """
        call = ops.machines_get_desktop_stream(
            machine_id, ttl_seconds=ttl_seconds, view_only=view_only, timeout=timeout
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def send_desktop_input(
        self,
        machine_id: str,
        type: str,
        *,
        x: int | None = None,
        y: int | None = None,
        to_x: int | None = None,
        to_y: int | None = None,
        direction: str | None = None,
        amount: int | None = None,
        text: str | None = None,
        keys: Sequence[str] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Send one click, drag, scroll, text or key press to a machine's desktop.

        It is not resent after a 5xx, a timeout or a lost connection, since a
        second send would click or type again.

        Args:
            machine_id: The machine id.
            type: ``click``, ``drag``, ``scroll``, ``text`` or ``key``.
            x: The x position, for ``click``, ``drag`` and ``scroll``.
            y: The y position, for ``click``, ``drag`` and ``scroll``.
            to_x: Where a ``drag`` ends, x.
            to_y: Where a ``drag`` ends, y.
            direction: ``up``, ``down``, ``left`` or ``right``, for ``scroll``.
            amount: How far to scroll, 1 or more.
            text: The text to type, for ``text``.
            keys: The keys to press together, for ``key``, such as ``["ctrl", "c"]``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Raises:
            BadRequestError: the machine has no desktop (code ``unsupported``).
        """
        body = {
            "type": type,
            "x": x,
            "y": y,
            "to_x": to_x,
            "to_y": to_y,
            "direction": direction,
            "amount": amount,
            "text": text,
            "keys": _list(keys),
        }
        call = ops.machines_send_desktop_input(machine_id, body=body, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def get_port_access(
        self,
        machine_id: str,
        port: int,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> PortAccess:
        """The address of a port opened with ``create(ports=...)``.

        Args:
            machine_id: The machine id.
            port: The port inside the machine, from 1 to 65535.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The ``url`` to reach the port, and the ``headers`` to send with every
            request to it. Together they are a credential: do not log them.

        Raises:
            BadRequestError: the port was not listed in ``ports`` at create.
            MeadowError: ``port`` is not an integer from 1 to 65535. No request
                is sent.
        """
        return await self._client._run(
            ops.machines_get_port_access(machine_id, port, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def create_ssh_access(
        self,
        machine_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> SshAccess:
        """The SSH address and credential of a machine created with ``ssh=True``.

        Args:
            machine_id: The machine id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            ``host``, ``port``, ``username`` and, where the provider uses one,
            ``private_key``. It is a credential until ``expires_at``: do not log
            it. Each call returns a new one.

        Raises:
            NotFoundError: the machine was created without ``ssh=True``
                (``ssh_not_enabled``), or does not exist.
        """
        return await self._client._run(
            ops.machines_create_ssh(machine_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def upload_file(
        self,
        machine_id: str,
        path: str,
        data: bytes | str | Any,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Write a file into the machine.

        Args:
            machine_id: The machine id.
            path: The absolute path in the machine. With ``archive="tar"``, the
                directory to unpack into.
            data: The content: bytes, text (sent as UTF-8) or a binary file object.
                It is read whole before the call is sent.
            archive: ``"tar"`` to send a tar stream that is unpacked into ``path``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Raises:
            MeadowError: ``data`` could not be read. The cause is on ``raw_error``.
        """
        call = ops.machines_upload_file(machine_id, path=path, data=data, archive=archive, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def download_file(
        self,
        machine_id: str,
        path: str,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> bytes:
        """Read a file from the machine into memory.

        Args:
            machine_id: The machine id.
            path: The absolute path in the machine.
            archive: ``"tar"`` to read the directory ``path`` as a tar stream.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The file's bytes.

        Raises:
            ResponseTooLargeError: the file is larger than the client's
                ``max_download_bytes``. Use ``download_file_to`` for a large file.
        """
        call = ops.machines_download_file(machine_id, path=path, archive=archive, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def download_file_to(
        self,
        machine_id: str,
        path: str,
        destination: Any,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> int:
        """Write a file from the machine to a binary file object, chunk by chunk.

        The file is never held in memory whole. A short write is retried with
        the rest of the chunk.

        Args:
            machine_id: The machine id.
            path: The absolute path in the machine.
            destination: A binary file object with ``write``, such as
                ``open(name, "wb")``.
            archive: ``"tar"`` to read the directory ``path`` as a tar stream.
            timeout: Seconds for the connection and each read, in place of the
                client's ``timeout``. It does not bound the whole download.
            max_retries: Retries for this call, in place of the client's.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The number of bytes written.

        Raises:
            ResponseTooLargeError: the file is larger than ``max_download_bytes``.
                What was read so far has been written.
            MeadowError: ``destination`` raised, or took no bytes. The cause of a
                raise is on ``raw_error``.

        Example::

            with open("results.tar", "wb") as out:
                await client.machines.download_file_to(machine_id, "/work", out, archive="tar")
        """
        call = ops.machines_download_file(machine_id, path=path, archive=archive, timeout=timeout, stream=True)
        response = await self._client._send(call, max_retries=max_retries, extra_headers=extra_headers)
        written = 0
        try:
            async for chunk in _body_chunks(response, limit=self._client.max_download_bytes, deadline=None):
                _write_all(destination, chunk)
                written += len(chunk)
        finally:
            await _close_quietly(response)
        return written

    async def revoke_ssh_access(
        self,
        machine_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """End every SSH credential of a machine that ``create_ssh_access`` gave out.

        Args:
            machine_id: The machine id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        call = ops.machines_revoke_ssh(machine_id, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def publish_port(
        self,
        machine_id: str,
        port: int,
        *,
        ttl_seconds: int | None = None,
        cors_origins: Sequence[str] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> PortAccess:
        """Make a port of a running machine reachable by anyone who has its URL, with no header.

        The port must have been in ``ports`` at create, and the project needs ``allow_public_ports``.
        ``get_port_access`` gives a private link instead.

        Args:
            machine_id: The machine id.
            port: The port inside the machine, from 1 to 65535.
            ttl_seconds: End the public access after this many seconds, from 60 to 3600.
            cors_origins: Browser origins allowed to read the port's responses from another site, such as
                ``https://app.example.com``. At most 10.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The public URL and when it ends.

        Raises:
            PermissionDeniedError: the project does not allow public ports
                (code ``public_ports_not_allowed``).
            BadRequestError: the port is reserved or was not listed at create.
        """
        call = ops.machines_publish_port(
            machine_id,
            port,
            body=_not_none(public=True, ttl_seconds=ttl_seconds, cors_origins=_list(cors_origins)),
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def unpublish_port(
        self,
        machine_id: str,
        port: int,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Make a public port of a machine private again. Calling it on a private port is not an error.

        Args:
            machine_id: The machine id.
            port: The port inside the machine, from 1 to 65535.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        call = ops.machines_unpublish_port(machine_id, port, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def fork(
        self,
        machine_id: str,
        *,
        count: int | None = None,
        name: str | None = None,
        labels: Mapping[str, str] | None = None,
        volumes: Sequence[Mapping[str, Any]] | None = None,
        resources: Mapping[str, Any] | None = None,
        wait: bool = False,
        wait_timeout_seconds: int | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> builtins.list[AsyncMachine]:
        """Copy a running machine into ``count`` new machines. The source keeps running.

        Modal copies the files; E2B also copies memory and running processes. Another provider raises BadRequestError
        (code ``unsupported``). Every retry sends the same ``Idempotency-Key``, so a retry cannot make more forks.

        Args:
            machine_id: The machine id.
            count: How many forks to make, from 1 to 20. Left out, 1.
            name: A label for people, for every fork.
            labels: Labels for every fork.
            volumes: Volumes to mount on every fork, as on ``create``. The source's volumes are not mounted unless you
                name them here.
            resources: The size of every fork in place of the source's (Boat only).
            wait: Hold the call until every fork is ``running`` or ``failed``.
            wait_timeout_seconds: The longest the server holds a ``wait`` call (300 by default).
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client makes one. With a session token none
                is made.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The forks, in order: ``running`` with ``wait=True``, else usually ``creating``.

        Raises:
            MachineFailedError: a fork failed or was not made. It lists the forks
                that did start in ``started_machine_ids``.
            BadRequestError: the provider cannot fork (code ``unsupported``).
        """
        call = ops.machines_fork(
            machine_id,
            body=_not_none(
                count=count,
                name=name,
                labels=_dict(labels),
                volumes=[dict(v) for v in volumes] if volumes is not None else None,
                resources=_dict(resources),
            ),
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
            timeout=timeout,
        )
        batch = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        sent = ops.request_values(call)
        return [AsyncMachine(self._client, data, sent) for data in _check_batch(self._client, batch, sent)]

    async def recover(
        self,
        machine_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Ask the provider to recover a machine from an error state it can recover from.

        A machine that is already healthy comes back unchanged.

        Off by default, behind the ``sandbox-recover`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The machine.

        Raises:
            BadRequestError: the provider cannot recover it (code ``unsupported``).
        """
        call = ops.machines_recover(machine_id, timeout=timeout)
        return AsyncMachine(
            self._client, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        )

    async def send_inbox_message(
        self,
        machine_id: str,
        *,
        body: Any,
        sender: str | None = None,
        ttl_seconds: int | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MachineInboxMessage:
        """Send a JSON value to the machine inbox.

        Args:
            machine_id: The machine id.
            body: The JSON payload.
            sender: The sender name.
            ttl_seconds: How long to keep the message in seconds.
            idempotency_key: Reuse this key to retry the same request.
            timeout: Seconds to wait for this call. None removes the limit.
            max_retries: Retries for this call.
            extra_headers: Headers to send with this call.
        """
        call = ops.machines_send_inbox_message(
            machine_id,
            body={"body": body, **_not_none(sender=sender, ttl_seconds=ttl_seconds)},
            idempotency_key=idempotency_key,
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list_inbox_messages(
        self,
        machine_id: str,
        *,
        limit: int = 50,
        include_acked: bool = False,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[MachineInboxMessage]:
        """List unexpired messages. By default, omit acknowledged messages.

        Args:
            machine_id: The machine id.
            limit: The maximum number of results.
            include_acked: Include acknowledged messages.
            timeout: Seconds to wait for this call. None removes the limit.
            max_retries: Retries for this call.
            extra_headers: Headers to send with this call.
        """
        call = ops.machines_list_inbox_messages(machine_id, limit=limit, include_acked=include_acked, timeout=timeout)
        result = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        return _page(result, None, _unchanged)

    async def ack_inbox_message(
        self,
        machine_id: str,
        message_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MachineInboxMessageMetadata:
        """Acknowledge a message and return its metadata.

        Args:
            machine_id: The machine id.
            message_id: The inbox message id.
            timeout: Seconds to wait for this call. None removes the limit.
            max_retries: Retries for this call.
            extra_headers: Headers to send with this call.
        """
        call = ops.machines_ack_inbox_message(machine_id, message_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def detach_agent_sign_in(
        self,
        machine_id: str,
        agent: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Remove an agent sign-in from a machine.

        Args:
            machine_id: The machine id.
            agent: The coding agent name.
            timeout: Seconds to wait for this call. None removes the limit.
            max_retries: Retries for this call.
            extra_headers: Headers to send with this call.
        """
        call = ops.machines_detach_agent_sign_in(machine_id, agent, timeout=timeout)
        return AsyncMachine(
            self._client, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        )

    async def rotate_agent_sign_in(
        self,
        machine_id: str,
        *,
        agent: str,
        expected_generation: int,
        reason: str,
        sign_in: str | None = None,
        report_seq: int | None = None,
        retry_after_seconds: int | None = None,
        report_only: bool | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MachineAgentSignInRotation:
        """Switch to another sign-in in the pool or report a rate limit.

        Args:
            machine_id: The machine id.
            agent: The coding agent name.
            expected_generation: The current sign-in generation.
            reason: Use manual or rate_limited.
            sign_in: The next sign-in to use.
            report_seq: The report sequence number.
            retry_after_seconds: Seconds until the sign-in can be tried again.
            report_only: Report a rate limit without switching sign-ins.
            idempotency_key: Reuse this key to retry the same request.
            timeout: Seconds to wait for this call. None removes the limit.
            max_retries: Retries for this call.
            extra_headers: Headers to send with this call.
        """
        call = ops.machines_rotate_agent_sign_in(
            machine_id,
            body=_not_none(
                agent=agent,
                expected_generation=expected_generation,
                reason=reason,
                sign_in=sign_in,
                report_seq=report_seq,
                retry_after_seconds=retry_after_seconds,
                report_only=report_only,
            ),
            idempotency_key=idempotency_key,
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def attach_agent_sign_in(
        self,
        machine_id: str,
        *,
        agent: str,
        sign_in: str | None = None,
        pool: Mapping[str, Any] | None = None,
        expected_generation: int | None = None,
        replace: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Sign a coding agent in to a running machine without making it again.

        Meadow writes a sign-in stored with ``agent_credentials.put``. Meadow does not install the agent. A machine that
        holds a sign-in cannot be snapshotted or forked.

        Args:
            machine_id: The machine id.
            agent: ``codex``, ``claude-code`` or ``antigravity``.
            sign_in: The name of the stored sign-in. Left out, the one no create has used for longest (``default`` for
                ``codex``).
            pool: Select sign-ins by names or set all_owned to True.
            expected_generation: Require this sign-in generation.
            replace: True replaces a sign-in of the same agent already in the machine.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The machine, with the agent in ``agents``.

        Raises:
            ConflictError: the machine is not running, or the agent is already
                signed in and ``replace`` is not True.
        """
        call = ops.machines_attach_agent_sign_in(
            machine_id,
            body=_not_none(
                agent=agent, sign_in=sign_in, pool=pool, expected_generation=expected_generation, replace=replace
            ),
            timeout=timeout,
        )
        return AsyncMachine(
            self._client, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        )

    async def attach_machine_secret(
        self,
        machine_id: str,
        name: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Write one of the project's machine secrets into a running machine
        without recreating it.

        A ``file`` secret is uploaded to its path under ``$HOME`` with mode
        0600. An ``env`` secret updates the machine's default environment on
        providers that support runtime env updates (Daytona). Once a secret is
        attached, snapshots, forks and persistent Mac copies are refused.

        Args:
            machine_id: The machine id.
            name: The name of the stored machine secret to attach.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The machine, with the secret name in ``machine_secrets``.

        Raises:
            ConflictError: the machine is not running or already holds the secret.
        """
        call = ops.machines_attach_secret(machine_id, name=name, timeout=timeout)
        return AsyncMachine(
            self._client, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        )

    async def logs(
        self,
        machine_id: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        stream: str | None = None,
        level: str | None = None,
        search: str | None = None,
        direction: str | None = None,
        tail: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[MachineLogEntry]:
        """Read a machine's logs from its provider, oldest first.

        Off by default, behind the ``sandbox-logs`` feature flag: while it is off the call raises FeatureDisabledError.

        Args:
            machine_id: The machine id.
            limit: The page size, from 1 to 1000.
            cursor: The ``next_cursor`` of the previous page.
            stream: Only ``stdout``, ``stderr`` or ``system`` lines.
            level: Only lines of this level.
            search: Only lines that hold this text.
            direction: ``forward`` (oldest first) or ``backward``.
            tail: Start from the newest lines.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The first page. ``async for`` over it yields every line.
        """

        async def fetch(next_cursor: str) -> AsyncCursorPage[MachineLogEntry]:
            return await self.logs(
                machine_id,
                limit=limit,
                stream=stream,
                level=level,
                search=search,
                direction=direction,
                tail=tail,
                cursor=next_cursor,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )

        call = ops.machines_logs(
            machine_id,
            limit=limit,
            cursor=cursor,
            stream=stream,
            level=level,
            search=search,
            direction=direction,
            tail=tail,
            timeout=timeout,
        )
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers), fetch, _unchanged
        )

    async def metrics(
        self,
        machine_id: str,
        *,
        start: datetime.datetime | None = None,
        end: datetime.datetime | None = None,
        cached_only: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MachineMetrics:
        """Read a machine's CPU, memory and disk use.

        Off by default, behind the ``sandbox-metrics`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            start: The start of a range of samples, where the provider keeps them.
            end: The end of that range.
            cached_only: When True, return only cached control-plane pressure and
                metrics state without calling the provider or running a guest script.
                Cannot be combined with ``start`` or ``end``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The latest reading, and samples when a range was asked for.
        """
        call = ops.machines_metrics(machine_id, start=start, end=end, cached_only=cached_only, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def reload_volumes(
        self,
        machine_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Reload every volume mounted in a running machine, so commits made by other machines show. The call waits for
        the reload (up to 55 seconds on Modal). Only Modal can. Behind the ``volume-reload`` feature flag.

        Args:
            machine_id: The machine id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Raises:
            ConflictError: a file on a volume is open in the machine.
        """
        call = ops.machines_reload_volumes(machine_id, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def run_code(
        self,
        machine_id: str,
        code: str,
        *,
        language: str = "python",
        context_id: str | None = None,
        new_context: bool | None = None,
        cwd: str | None = None,
        timeout_seconds: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> CodeRunResult:
        """Run code in a machine's code interpreter and wait for the result.

        E2B runs every language; Daytona runs ``python``, ``javascript`` and ``typescript``. It is sent once after a
        5xx, a timeout or a lost connection: a retry could run the code twice. Meadow does not log or store the code or
        its output.

        Off by default, behind the ``sandbox-code-interpreter`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            code: The code to run.
            language: ``python``, ``javascript``, ``typescript``, ``r``, ``java`` or ``bash``.
            context_id: Run in a context an earlier call made with ``new_context``.
            new_context: Make a new context, run the code in it and return its id.
            cwd: The working directory.
            timeout_seconds: How long the code may run, from 1 to 600 seconds. Left out, 60. Without ``timeout``, the
                client waits that long plus 30 seconds.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The output, the rich results and the error the code raised, if any.

        Example::

            result = await client.machines.run_code(machine_id, "print(1 + 1)")
            print(result.stdout)
        """
        call = ops.machines_run_code(
            machine_id,
            body=_not_none(
                language=language,
                code=code,
                context_id=context_id,
                new_context=new_context,
                cwd=cwd,
                timeout_seconds=timeout_seconds,
            ),
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def desktop_actions(
        self,
        machine_id: str,
        actions: Sequence[Mapping[str, Any]],
        *,
        wait_ms: int | None = None,
        screenshot_after: bool | None = None,
        format: str | None = None,
        quality: int | None = None,
        scale: float | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> DesktopActionsResult:
        """Send up to 20 desktop inputs in order, in one call, and optionally take a screenshot after them. Each action
        takes the fields of ``send_desktop_input``. It is sent once after a 5xx, a timeout or a lost connection: a retry
        would click or type again.

        Args:
            machine_id: The machine id.
            actions: The inputs, such as ``[{"type": "click", "x": 10, "y": 20}, {"type": "text", "text": "hello"}]``.
            wait_ms: Milliseconds to wait after the actions, before the screenshot.
            screenshot_after: Return a screenshot taken after the actions.
            format: ``png`` or ``jpeg`` for the screenshot.
            quality: The JPEG quality.
            scale: Scale the screenshot by this factor.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            How many actions were sent, and the screenshot when asked for.
        """
        call = ops.machines_desktop_actions(
            machine_id,
            body=_not_none(
                actions=[dict(a) for a in actions],
                wait_ms=wait_ms,
                screenshot_after=screenshot_after,
                format=format,
                quality=quality,
                scale=scale,
            ),
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete_file(
        self,
        machine_id: str,
        path: str,
        *,
        recursive: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete a file or directory in a machine.

        Off by default, behind the ``sandbox-file-ops`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: The absolute path.
            recursive: Delete a directory and everything in it.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        call = ops.files_delete(machine_id, path=path, recursive=recursive, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list_files(
        self,
        machine_id: str,
        path: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[FileEntry]:
        """List a directory in a machine.

        Off by default, behind the ``sandbox-file-ops`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: The absolute path of the directory.
            limit: The page size.
            cursor: The ``next_cursor`` of the previous page.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The first page. ``async for`` over it yields every entry.
        """

        async def fetch(next_cursor: str) -> AsyncCursorPage[FileEntry]:
            return await self.list_files(
                machine_id,
                path,
                limit=limit,
                cursor=next_cursor,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )

        call = ops.files_list(machine_id, path=path, limit=limit, cursor=cursor, timeout=timeout)
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers), fetch, _unchanged
        )

    async def stat_file(
        self,
        machine_id: str,
        path: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileEntry:
        """Read the type, size, mode and time of a file in a machine.

        Off by default, behind the ``sandbox-file-ops`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: The absolute path.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The entry.
        """
        call = ops.files_stat(machine_id, path=path, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def move_file(
        self,
        machine_id: str,
        path: str,
        to: str,
        *,
        overwrite: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Move or rename a file or directory in a machine.

        Off by default, behind the ``sandbox-file-ops`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: The absolute path to move.
            to: The new absolute path.
            overwrite: Replace what is at ``to``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        call = ops.files_move(machine_id, path=path, to=to, overwrite=overwrite, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def make_directory(
        self,
        machine_id: str,
        path: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Make a directory in a machine, with any missing parents. A directory already there is not an error.

        Off by default, behind the ``sandbox-file-ops`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: The absolute path.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        call = ops.files_mkdir(machine_id, path=path, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def chmod_file(
        self,
        machine_id: str,
        path: str,
        mode: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Set the mode of a file in a machine.

        Off by default, behind the ``sandbox-file-ops`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: The absolute path.
            mode: The octal mode, such as ``"755"``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        call = ops.files_chmod(machine_id, path=path, mode=mode, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def set_file_permissions(
        self,
        machine_id: str,
        path: str,
        *,
        mode: str | None = None,
        owner: str | None = None,
        group: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Set the mode, owner or group of a file in a machine.

        Off by default, behind the ``sandbox-file-ops-extras`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: The absolute path.
            mode: The octal mode, such as ``"644"``.
            owner: The new owner.
            group: The new group.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        call = ops.files_set_permissions(
            machine_id, body=_not_none(path=path, mode=mode, owner=owner, group=group), timeout=timeout
        )
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def create_symlink(
        self,
        machine_id: str,
        path: str,
        target: str,
        *,
        overwrite: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Make a symbolic link in a machine, with any missing parent directories.

        Off by default, behind the ``sandbox-file-extras`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: Where the link goes.
            target: What the link points to.
            overwrite: Replace a file or link at ``path``. A directory is never replaced.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        call = ops.files_symlink(
            machine_id, body=_not_none(path=path, target=target, overwrite=overwrite), timeout=timeout
        )
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def copy_file(
        self,
        machine_id: str,
        path: str,
        to: str,
        *,
        overwrite: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Copy a file or directory in a machine, without following links.

        Off by default, behind the ``sandbox-file-extras`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: The absolute path to copy.
            to: The absolute path of the copy.
            overwrite: Replace what is at ``to``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        call = ops.files_copy(machine_id, body=_not_none(path=path, to=to, overwrite=overwrite), timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def search_file_contents(
        self,
        machine_id: str,
        path: str,
        query: str,
        *,
        limit: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileContentSearchResult:
        """Find the files under a directory of a machine whose text holds ``query``.

        Off by default, behind the ``sandbox-file-ops`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: The directory to search.
            query: The text to find.
            limit: The most matches to return.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The matches.
        """
        call = ops.files_search_contents(machine_id, path=path, query=query, limit=limit, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def search_files(
        self,
        machine_id: str,
        path: str,
        *,
        pattern: str | None = None,
        type: str | None = None,
        exclude_dirs: Sequence[str] | None = None,
        exclude_hidden: bool | None = None,
        fuzzy: bool | None = None,
        limit: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileSearchResult:
        """Find files under a directory of a machine by name.

        Off by default, behind the ``sandbox-file-ops-extras`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: The directory to search.
            pattern: A file name glob, or a fuzzy query with ``fuzzy``.
            type: Only ``file`` or ``directory``.
            exclude_dirs: Directory names to skip.
            exclude_hidden: Skip hidden files and directories.
            fuzzy: Read ``pattern`` as a fuzzy query.
            limit: The most matches to return.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The matches.
        """
        call = ops.files_search(
            machine_id,
            body=_not_none(
                path=path,
                pattern=pattern,
                type=type,
                exclude_dirs=_list(exclude_dirs),
                exclude_hidden=exclude_hidden,
                fuzzy=fuzzy,
                limit=limit,
            ),
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def find_in_files(
        self,
        machine_id: str,
        path: str,
        query: str,
        *,
        case_sensitive: bool | None = None,
        file_pattern: str | None = None,
        exclude_dirs: Sequence[str] | None = None,
        context_lines: int | None = None,
        limit: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileFindResult:
        """Find lines that hold ``query`` in the files under a directory of a machine, with lines of context.

        Off by default, behind the ``sandbox-file-ops-extras`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: The directory to search.
            query: The text to find.
            case_sensitive: Match case.
            file_pattern: Only files whose name matches this glob.
            exclude_dirs: Directory names to skip.
            context_lines: Lines of context around each match.
            limit: The most matches to return.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The matches.
        """
        call = ops.files_find(
            machine_id,
            body=_not_none(
                path=path,
                query=query,
                case_sensitive=case_sensitive,
                file_pattern=file_pattern,
                exclude_dirs=_list(exclude_dirs),
                context_lines=context_lines,
                limit=limit,
            ),
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def replace_in_files(
        self,
        machine_id: str,
        files: Sequence[str],
        pattern: str,
        new_value: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileReplaceResult:
        """Replace text in files of a machine. It is sent once after a 5xx, a timeout or a lost connection: a retry
        could replace again.

        Off by default, behind the ``sandbox-file-ops-extras`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            files: The absolute paths of the files.
            pattern: The text to replace.
            new_value: The text to put in its place.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            What happened in each file.
        """
        call = ops.files_replace(
            machine_id, body={"files": list(files), "pattern": pattern, "new_value": new_value}, timeout=timeout
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def write_files(
        self,
        machine_id: str,
        files: Sequence[Mapping[str, Any]],
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileBulkWriteResponse:
        """Write several files in a machine in one call.

        Off by default, behind the ``sandbox-file-ops-extras`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            files: Each ``{"path": ..., "content": ...}``, or with ``content_base64`` in place of ``content`` for bytes.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            What happened to each file.
        """
        call = ops.files_write_many(machine_id, files=files, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def read_files(
        self,
        machine_id: str,
        paths: Sequence[str],
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileBulkReadResponse:
        """Read several files of a machine in one call.

        Off by default, behind the ``sandbox-file-ops-extras`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            paths: The absolute paths.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Each file's content, or why it could not be read.
        """
        call = ops.files_read_many(machine_id, paths=paths, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def sign_file_link(
        self,
        machine_id: str,
        path: str,
        *,
        operation: str = "read",
        max_bytes: int | None = None,
        ttl_seconds: int | None = None,
        direct: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileLink:
        """Make a short-lived URL that reads or writes one file of a machine with no API key.

        Off by default, behind the ``sandbox-signed-file-urls`` feature flag: while it is off the call raises
        FeatureDisabledError.

        Args:
            machine_id: The machine id.
            path: The absolute path.
            operation: ``read`` (``GET``) or ``write`` (``PUT``).
            max_bytes: The most bytes a ``write`` may send.
            ttl_seconds: How long the link works.
            direct: Ask for the provider's own link. The project needs ``allow_direct_signed_file_urls``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The URL, the method it takes and when it ends. Treat the URL as a secret.
        """
        call = ops.files_sign_link(
            machine_id,
            body=_not_none(path=path, operation=operation, max_bytes=max_bytes, ttl_seconds=ttl_seconds, direct=direct),
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def revoke_file_links(
        self,
        machine_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileLinkRevocation:
        """End every signed file link of a machine.

        Args:
            machine_id: The machine id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            How many links were ended.
        """
        call = ops.files_revoke_links(machine_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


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
            raise MeadowError("could not write to the download destination", raw_error=err) from None
        if not isinstance(count, int) or isinstance(count, bool) or count <= 0:
            raise MeadowError("the download destination made no progress; the download is incomplete")
        view = view[count:]


def _check_event(event: ExecEvent, client: AsyncMeadow, call: Call[Any]) -> bool:
    """True for the exit event. An error event, or an exit event without an
    integer ``exit_code`` from 0 to 255, ends the stream with ExecStreamError.
    The key is read from the client here, so no stream frame holds it."""
    if event.event == "error":
        raise stream_error(event, (client._key.value, *ops.request_values(call)))
    if event.event != "exit":
        return False
    code = event.data.get("exit_code") if isinstance(event.data, dict) else None
    if isinstance(code, bool) or not isinstance(code, int) or not 0 <= code <= 255:
        raise ExecStreamError("the exec stream sent an exit event without a valid exit_code")
    return True


class AsyncBus(_AsyncResource):
    """Project message channels."""

    async def create_channel(
        self,
        *,
        name: str,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> BusChannel:
        """Create a channel in this project.

        Args:
            name: The new channel name.
            timeout: Seconds to wait for this call. None removes the limit.
            max_retries: Retries for this call.
            extra_headers: Headers to send with this call.
        """
        call = ops.bus_create_channel(body=_not_none(name=name), timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list_channels(
        self,
        *,
        limit: int = 100,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[BusChannel]:
        """List channels in this project.

        Args:
            limit: The maximum number of results.
            timeout: Seconds to wait for this call. None removes the limit.
            max_retries: Retries for this call.
            extra_headers: Headers to send with this call.
        """
        call = ops.bus_list_channels(limit=limit, timeout=timeout)
        result = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        return _page(result, None, _unchanged)

    async def post_message(
        self,
        channel: str,
        *,
        body: str,
        sender: str | None = None,
        ttl_seconds: int | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> BusMessage:
        """Post a text message to a channel.

        Args:
            channel: The channel name.
            body: The message text.
            sender: The sender name.
            ttl_seconds: How long to keep the message in seconds.
            idempotency_key: Reuse this key to retry the same request.
            timeout: Seconds to wait for this call. None removes the limit.
            max_retries: Retries for this call.
            extra_headers: Headers to send with this call.
        """
        call = ops.bus_post_message(
            channel,
            body=_not_none(body=body, sender=sender, ttl_seconds=ttl_seconds),
            idempotency_key=idempotency_key,
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list_messages(
        self,
        channel: str,
        *,
        limit: int = 50,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[BusMessage]:
        """List messages in a channel.

        Args:
            channel: The channel name.
            limit: The maximum number of results.
            timeout: Seconds to wait for this call. None removes the limit.
            max_retries: Retries for this call.
            extra_headers: Headers to send with this call.
        """
        call = ops.bus_list_messages(channel, limit=limit, timeout=timeout)
        result = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        return _page(result, None, _unchanged)

    async def delete_channel(
        self,
        channel: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete a project bus channel and its messages.

        Args:
            channel: The channel name.
            timeout: Seconds to wait for this call. None removes the limit.
            max_retries: Retries for this call.
            extra_headers: Headers to send with this call.
        """
        await self._client._run(
            ops.bus_delete_channel(channel, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )


class AsyncNetworks(_AsyncResource):
    """Private networks that let a project's machines reach each other: ``client.networks``.

    Pass a network's id as ``private_network_id`` to ``machines.create``.
    """

    async def create(
        self,
        *,
        name: str,
        provider: str,
        provider_key_id: str | None = None,
        accept_provider_wide_mesh: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MachineNetwork:
        """Make a private network.

        It is sent once after a 5xx, a timeout or a lost connection: a retry
        could make a second network.

        Args:
            name: A label for people.
            provider: The provider every member runs on: ``modal``, ``daytona``,
                ``primeintellect`` or ``munito``.
            provider_key_id: The stored provider key every member uses. Left
                out, Meadow picks one.
            accept_provider_wide_mesh: Must be True for ``modal``: every machine
                in the key's Modal workspace and region can reach the members.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The network.
        """
        body = _not_none(
            name=name,
            provider=provider,
            provider_key_id=provider_key_id,
            accept_provider_wide_mesh=accept_provider_wide_mesh,
        )
        call = ops.networks_create(body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[MachineNetwork]:
        """List the project's networks.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Every network, on one page.
        """
        call = ops.networks_list(timeout=timeout)
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers), None, _unchanged
        )

    async def get(
        self,
        network_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MachineNetwork:
        """Read a network and its members.

        Args:
            network_id: The network id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The network.
        """
        call = ops.networks_get(network_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete(
        self,
        network_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete a network.

        Args:
            network_id: The network id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Raises:
            ConflictError: a machine still uses the network.
        """
        call = ops.networks_delete(network_id, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncEgressSecrets(_AsyncResource):
    """Secrets the provider adds to a machine's outbound HTTPS requests, outside
    the machine, so the value never enters it: ``client.egress_secrets``.

    Name them in ``egress_secrets`` of ``machines.create``. The API never
    returns a value.
    """

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[EgressSecret]:
        """List the project's egress secrets, without their values.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Every egress secret, on one page.
        """
        call = ops.egress_secrets_list(timeout=timeout)
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers), None, _unchanged
        )

    async def set(
        self,
        name: str,
        *,
        value: str,
        hosts: Sequence[str],
        header: str | None = None,
        json_field: str | None = None,
        keys_may_use: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> EgressSecret:
        """Store an egress secret, or replace the one of that name.

        Args:
            name: The secret's name: 1 to 64 of ``a-z``, ``0-9``, ``_`` and ``-``.
            value: The secret. It is never returned.
            hosts: The exact host names it is sent to, lowercase.
            header: The HTTP header the provider sets, such as ``Authorization``.
                Send exactly one of ``header`` and ``json_field``.
            json_field: A top-level JSON body field to set in place of a header
                (Blaxel only).
            keys_may_use: Let an API key with the ``egress_secrets`` scope name
                the secret in a create.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The secret, without its value.
        """
        body = _not_none(
            value=value, hosts=list(hosts), header=header, json_field=json_field, keys_may_use=keys_may_use
        )
        call = ops.egress_secrets_set(name, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete(
        self,
        name: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete an egress secret.

        Args:
            name: The secret's name.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        call = ops.egress_secrets_delete(name, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncMachineSecrets(_AsyncResource):
    """Project secrets written into machines as environment variables or mode
    0600 files under ``$HOME``: ``client.machine_secrets``.

    Name them in ``machine_secrets`` of ``machines.create`` or attach one to a
    running machine with ``attach``. The API never returns a value.
    """

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[MachineSecret]:
        """List the project's machine secrets, without their values.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Every machine secret, on one page.
        """
        call = ops.machine_secrets_list(timeout=timeout)
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers), None, _unchanged
        )

    async def set(
        self,
        name: str,
        *,
        value: str,
        kind: str,
        target: str,
        keys_may_use: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MachineSecret:
        """Store a machine secret, or replace the one of that name.

        Args:
            name: The secret's name: 1 to 64 of ``a-z``, ``0-9``, ``_`` and ``-``.
            value: The secret value Meadow writes into the machine. Never returned.
            kind: ``env`` for an environment variable, or ``file`` for a mode
                0600 file under ``$HOME``.
            target: For ``env``, the variable name such as ``GH_TOKEN``. For
                ``file``, a path relative to ``$HOME`` such as ``.config/bk.yaml``.
            keys_may_use: Let an API key with the ``machines`` and
                ``machine_secrets`` scopes name or attach the secret. Default false.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The secret metadata, without its value.
        """
        body = _not_none(value=value, kind=kind, target=target, keys_may_use=keys_may_use)
        call = ops.machine_secrets_set(name, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete(
        self,
        name: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete a machine secret.

        Args:
            name: The secret's name.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        call = ops.machine_secrets_delete(name, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def attach(
        self,
        machine_id: str,
        name: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncMachine:
        """Attach a stored machine secret to a running machine. See
        ``machines.attach_machine_secret``.

        Args:
            machine_id: The machine id.
            name: The name of the stored machine secret to attach.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The machine, with the secret name in ``machine_secrets``.

        Raises:
            ConflictError: the machine is not running or already holds the secret.
        """
        return await self._client.machines.attach_machine_secret(
            machine_id, name, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )


class AsyncSnapshots(_AsyncResource):
    """Snapshots: saved machine files to start new machines from: ``client.snapshots``.

    Make one with ``machines.snapshot``. A snapshot stays on the provider and
    provider key of its machine, and a machine started from it runs there too.
    """

    async def list(
        self,
        *,
        machine_id: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[Snapshot]:
        """List the project's snapshots, newest first.

        Args:
            machine_id: Only the snapshots of this machine.
            limit: The page size, from 1 to 200.
            cursor: The ``next_cursor`` of the previous page.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The first page. ``async for`` over it yields every snapshot.
        """

        async def fetch(next_cursor: str) -> AsyncCursorPage[Snapshot]:
            return await self.list(
                machine_id=machine_id,
                limit=limit,
                cursor=next_cursor,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )

        call = ops.snapshots_list(machine_id=machine_id, limit=limit, cursor=cursor, timeout=timeout)
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers), fetch, _unchanged
        )

    async def get(
        self,
        snapshot_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Snapshot:
        """Read a snapshot.

        Args:
            snapshot_id: The snapshot id (``snap_...``).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The snapshot. ``status`` is ``creating``, ``ready``, ``failed``,
            ``deleting``, ``deleted`` or ``expired``.

        Raises:
            NotFoundError: no snapshot in this project has this id.
        """
        return await self._client._run(
            ops.snapshots_get(snapshot_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def delete(
        self,
        snapshot_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Snapshot | None:
        """Delete a snapshot and its copy at the provider. Machines started
        from it keep running.

        Args:
            snapshot_id: The snapshot id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            None when the snapshot is gone (204), or the snapshot while the
            provider copy is being removed (``deleting``) or when a copy may
            remain (``vendor_copies_may_remain``).
        """
        return await self._client._run(
            ops.snapshots_delete(snapshot_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def wait_ready(
        self,
        snapshot_id: str,
        *,
        timeout: float = 600.0,
        interval: float = 2.0,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Snapshot:
        """Poll a snapshot until it is ``ready``.

        A status this version does not know counts as not ready yet, so the
        poll goes on until ``timeout``.

        Args:
            snapshot_id: The snapshot id.
            timeout: The longest wait in seconds, every poll included.
            interval: Seconds between polls, above 0.
            max_retries: Retries for each poll, in place of the client's.
            extra_headers: Headers for each poll. They cannot set ``Authorization``.

        Returns:
            The snapshot, ``ready``.

        Raises:
            MeadowError: the snapshot is ``failed`` (the message has its
                ``error``), ``deleting``, ``deleted`` or ``expired``, or it was
                not ready when ``timeout`` passed. Also raised, before any
                request, when ``interval`` is not above 0.
        """
        ops.check_seconds(interval, "interval")
        deadline = time.monotonic() + timeout
        status = "creating"
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise MeadowError(safe_text(f"the snapshot {snapshot_id} is still {status} after the wait ended"))
            client_limit = self._client.timeout
            bounded = client_limit is None or remaining < client_limit
            try:
                snapshot = await self.get(
                    snapshot_id,
                    timeout=remaining if bounded else client_limit,
                    max_retries=max_retries,
                    extra_headers=extra_headers,
                )
            except APITimeoutError:
                if not bounded:
                    raise
                raise MeadowError(
                    safe_text(f"the snapshot {snapshot_id} is still {status} after the wait ended")
                ) from None
            status = str(snapshot.status)
            if status == "ready":
                return snapshot
            if status in _SNAPSHOT_ENDED:
                detail = snapshot.error if isinstance(snapshot.error, str) and snapshot.error else "no error"
                raise MeadowError(safe_text(f"the snapshot {snapshot_id} is {status}: {detail}"))
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise MeadowError(safe_text(f"the snapshot {snapshot_id} is still {status} after the wait ended"))
            await asyncio.sleep(min(interval, remaining))


class AsyncVolumes(_AsyncResource):
    """Volumes: named storage that outlives a machine: ``client.volumes``.

    Mount one with ``machines.create(volumes=[{"id": ..., "path": "/data"}])``.
    The first create that mounts a volume binds it to one provider and
    provider key, and every later create that mounts it runs there. A
    snapshot of a machine does not include its volumes.
    """

    async def create(
        self,
        *,
        name: str,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Volume:
        """Create a volume. It calls no provider: the volume is ``unbound``
        until a machine create mounts it.

        Args:
            name: 1 to 64 characters, unique in the project among volumes that
                are not deleted.
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client
                makes one, so a retry cannot make a second volume. With a session
                token none is made.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The volume, ``unbound``.

        Raises:
            ConflictError: the name is in use.
        """
        call = ops.volumes_create(name=name, idempotency_key=idempotency_key, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list(
        self,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[Volume]:
        """List the project's volumes, newest first.

        Args:
            limit: The page size, from 1 to 200.
            cursor: The ``next_cursor`` of the previous page.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The first page. ``async for`` over it yields every volume.
        """

        async def fetch(next_cursor: str) -> AsyncCursorPage[Volume]:
            return await self.list(
                limit=limit, cursor=next_cursor, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
            )

        call = ops.volumes_list(limit=limit, cursor=cursor, timeout=timeout)
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers), fetch, _unchanged
        )

    async def get(
        self,
        volume_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Volume:
        """Read a volume.

        Args:
            volume_id: The volume id (``vol_...``).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The volume. ``status`` is ``unbound``, ``bound`` (a create chose its
            provider), ``ready`` (the provider made it), ``deleting`` or
            ``deleted``.

        Raises:
            NotFoundError: no volume in this project has this id.
        """
        return await self._client._run(
            ops.volumes_get(volume_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def delete(
        self,
        volume_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Volume | None:
        """Delete a volume and its files at the provider.

        Args:
            volume_id: The volume id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            None when the volume is deleted (204), or the volume with
            ``status`` ``deleting`` while the provider delete is under way
            (202): Meadow keeps trying in the background, and ``get`` shows
            when it is ``deleted``.

        Raises:
            ConflictError: a machine that has not ended mounts it, including one
                that is ``creating`` or ``paused``. Delete the machine first.
        """
        return await self._client._run(
            ops.volumes_delete(volume_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )


class AsyncProviders(_AsyncResource):
    """The machine providers, what each can run, and whether your project has a
    usable key for it: ``client.providers``."""

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderList:
        """List the machine providers.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            ``providers``, each with its ``configurations`` (isolation, operating
            systems, GPU types, capabilities) and ``access``, and
            ``capabilities``, the meaning of each capability name.
        """
        return await self._client._run(
            ops.providers_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def get(
        self,
        provider: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Provider:
        """Read one machine provider.

        Args:
            provider: The provider, such as ``daytona``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The provider and its configurations.

        Raises:
            NotFoundError: no provider has this name.
        """
        return await self._client._run(
            ops.providers_get(provider, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )


class AsyncAgentCredentials(_AsyncResource):
    """Agent sign-ins of the project: ``client.agent_credentials``.

    A stored sign-in lets ``machines.create(agent=...)`` start a machine with
    the agent signed in: ``codex`` (the ``~/.codex/auth.json`` that
    ``codex login`` writes) or ``claude-code`` (a token from
    ``claude setup-token``). Meadow encrypts the credential and never returns
    it. A Claude Code sign-in belongs to the person who stored it.
    """

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[AgentCredential]:
        """List the project's stored sign-ins, without their credentials.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Every sign-in, in one page, each with ``agent``, ``name``, ``last4``
            and ``last_used_at``.
        """
        result = await self._client._run(
            ops.agent_credentials_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )
        return _page(result, None, _unchanged)

    async def verify(
        self,
        credential_id: str,
        *,
        model: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AgentCredentialVerification:
        """Check a stored sign-in with its provider.

        Args:
            credential_id: The stored sign-in id.
            model: The model to use for the check.
            timeout: Seconds to wait for this call. None removes the limit.
            max_retries: Retries for this call.
            extra_headers: Headers to send with this call.
        """
        call = ops.agent_credentials_verify(credential_id, body=_not_none(model=model), timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def put(
        self,
        agent: str,
        credential: str,
        *,
        name: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AgentCredential:
        """Store a sign-in, replacing one of the same agent and name.

        Args:
            agent: ``codex`` or ``claude-code``.
            credential: For ``codex``, the text of ``~/.codex/auth.json``; for
                ``claude-code``, the token ``claude setup-token`` prints.
            name: The sign-in's name, 1 to 64 of ``a-z``, ``0-9``, ``_`` and
                ``-``. Left out, the sign-in named ``default``. A project holds
                up to 20 Claude Code sign-ins.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The stored sign-in, without its credential.

        Raises:
            ConflictError: the project already holds 20 Claude Code sign-ins
                (code ``agent_sign_in_limit_reached``).
        """
        call = ops.agent_credentials_put(agent, name, credential=credential, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete(
        self,
        agent: str,
        *,
        name: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete a stored sign-in.

        Args:
            agent: ``codex`` or ``claude-code``.
            name: The sign-in's name. Left out, the one named ``default``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client._run(
            ops.agent_credentials_delete(agent, name, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def rename(
        self,
        agent: str,
        name: str,
        *,
        new_name: str,
        expected_updated_at: datetime.datetime | str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AgentCredential:
        """Rename one of your stored coding agent sign-ins in place.

        Args:
            agent: ``codex``, ``claude-code`` or ``antigravity``.
            name: The current sign-in name.
            new_name: The new sign-in name, 1 to 64 of ``a-z``, ``0-9``, ``_``
                and ``-``.
            expected_updated_at: Optional ``updated_at`` timestamp for
                optimistic concurrency. Returns 409 if the sign-in changed.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The renamed sign-in, without its credential.
        """
        call = ops.agent_credentials_rename(
            agent,
            name,
            new_name=new_name,
            expected_updated_at=expected_updated_at,
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncAgentProfiles(_AsyncResource):
    """Personal multi-harness agent profiles: ``client.agent_profiles``.

    Profiles belong strictly to the calling user across every project they can
    access in the account. Pass a profile name to ``machines.create(profile=...)``.
    """

    async def create(
        self,
        *,
        name: str,
        harnesses: Mapping[str, Any],
        is_default: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AgentProfile:
        """Create a personal agent harness profile.

        It is sent once after a 5xx, a timeout or a lost connection: a retry
        after a lost answer would return 409 conflict.

        Args:
            name: The profile name, 1 to 64 of ``a-z``, ``0-9``, ``_`` and ``-``.
            harnesses: Map of harness slug (``claude-code``, ``codex``,
                ``antigravity``, ``opencode``) to its configuration.
            is_default: When True, marks this profile as your default profile
                and clears any previous default.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The created profile.
        """
        call = ops.agent_profiles_create(name=name, harnesses=harnesses, is_default=is_default, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[AgentProfile]:
        """List your personal agent harness profiles, default first.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Every profile you own, in one page.
        """
        result = await self._client._run(
            ops.agent_profiles_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )
        return _page(result, None, _unchanged)

    async def get(
        self,
        profile: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AgentProfile:
        """Read one of your personal agent harness profiles by name.

        Args:
            profile: The profile name.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The profile.
        """
        call = ops.agent_profiles_get(profile, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def update(
        self,
        profile: str,
        *,
        name: str | None = None,
        is_default: bool | None = None,
        harnesses: Mapping[str, Any] | None = None,
        expected_updated_at: datetime.datetime | str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AgentProfile:
        """Update one of your personal agent harness profiles.

        Args:
            profile: The current profile name.
            name: Optional new profile name.
            is_default: Optional flag to set or clear whether this profile is
                your default.
            harnesses: Optional replacement map of harness slug to
                configuration.
            expected_updated_at: Optional ``updated_at`` timestamp for
                optimistic concurrency. Returns 409 if the profile changed.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The updated profile.
        """
        call = ops.agent_profiles_update(
            profile,
            name=name,
            is_default=is_default,
            harnesses=harnesses,
            expected_updated_at=expected_updated_at,
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete(
        self,
        profile: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete one of your personal agent harness profiles by name.

        Args:
            profile: The profile name.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client._run(
            ops.agent_profiles_delete(profile, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )


class AsyncUserAPIKeys(_AsyncResource):
    """Personal model provider API keys: ``client.user_api_keys``.

    Personal API keys belong strictly to the calling user across every project
    they can access in the account. Meadow encrypts each key and never returns
    the secret.
    """

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[UserAPIKey]:
        """List your stored personal model provider API keys, without secrets.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Every personal API key you store, in one page.
        """
        result = await self._client._run(
            ops.user_api_keys_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )
        return _page(result, None, _unchanged)

    async def put(
        self,
        provider: str,
        credentials: str | Mapping[str, Any],
        *,
        name: str | None = None,
        create_only: bool | None = None,
        expected_updated_at: datetime.datetime | str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> UserAPIKey:
        """Store or replace a personal model provider API key.

        Args:
            provider: Provider slug: ``anthropic``, ``openai``, ``google``,
                ``openrouter``, ``xai``, ``deepseek``, ``vertex``, ``bedrock``
                or ``azure``.
            credentials: Plain API key string for single-key providers, or a
                credentials mapping for ``vertex``, ``bedrock`` or ``azure``.
            name: Optional key name, 1 to 64 of ``a-z``, ``0-9``, ``_`` and
                ``-``. Left out, stores under ``default``.
            create_only: When True, return 409 if a key already exists under
                this provider and name. Cannot be combined with
                ``expected_updated_at``.
            expected_updated_at: Optional ``updated_at`` timestamp for
                optimistic concurrency. Cannot be combined with
                ``create_only``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The stored personal API key metadata, without the secret.
        """
        call = ops.user_api_keys_put(
            provider,
            name,
            credentials=credentials,
            create_only=create_only,
            expected_updated_at=expected_updated_at,
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete(
        self,
        provider: str,
        *,
        name: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete a stored personal model provider API key.

        Args:
            provider: Provider slug: ``anthropic``, ``openai``, ``google``,
                ``openrouter``, ``xai``, ``deepseek``, ``vertex``, ``bedrock``
                or ``azure``.
            name: Optional key name. Left out, deletes the key named
                ``default``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client._run(
            ops.user_api_keys_delete(provider, name, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )


class AsyncImages(_AsyncResource):
    """Images to start machines from: built from a Dockerfile, or registered
    from images you already have at a provider: ``client.images``."""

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
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Image:
        """Build an image from a Dockerfile.

        It is sent once after a 5xx, a timeout or a lost connection: a retry
        could start a second build. A 429 is still retried.

        Args:
            dockerfile: The Dockerfile text, at most 512 KiB. Not a path.
            name: A label for people.
            build_context_id: The ``id`` from ``create_build_context``, for the
                local files the Dockerfile copies.
            registry_auth: ``{"username": ..., "password": ...}`` for a private
                base image. An empty map is not sent.
            rebuild: Build again even when an image with these inputs exists.
            build_on: The providers to build on now. ``[]`` builds on none now;
                left out, every provider the project can use.
            wait: Hold the call until the builds end.
            wait_timeout_seconds: The longest the server holds a ``wait`` call
                (600 by default). Without ``timeout``, the client waits that long
                plus 30 seconds.
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client
                makes one. With a session token none is made.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The image, with one entry in ``builds`` per provider. Pass its ``id``
            to ``machines.create(image_id=...)``.
        """
        body = {
            "dockerfile": dockerfile,
            "name": name,
            "build_context_id": build_context_id,
            "registry_auth": dict(registry_auth) if registry_auth else None,
            "rebuild": rebuild,
            "build_on": list(build_on) if build_on is not None else None,
        }
        call = ops.images_create(
            body=body,
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def register(
        self,
        *,
        builds: Sequence[Mapping[str, Any]],
        name: str | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Image:
        """Register images you already have at a provider, in place of building
        one. Meadow checks each with your provider key. Deleting a registered
        image deletes only Meadow's record, never the provider's image.

        Args:
            builds: One or two of ``{"provider": ..., "provider_image_ref": ...}``:
                a Daytona snapshot name or id, a Modal image id, or an E2B
                template.
            name: A label for people.
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client
                makes one. With a session token none is made.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The image, with each build ``ready`` and ``registered`` true. Pass its
            ``id`` to ``machines.create(image_id=...)``.
        """
        body = {"builds": [dict(build) for build in builds], "name": name}
        call = ops.images_create(
            body=body, wait=False, wait_timeout_seconds=None, idempotency_key=idempotency_key, timeout=timeout
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list(
        self,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[Image]:
        """List the images of the key's project, newest first.

        Args:
            limit: The page size.
            cursor: The ``next_cursor`` of the previous page.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The first page. ``async for`` over it yields every image.
        """

        async def fetch(next_cursor: str) -> AsyncCursorPage[Image]:
            return await self.list(
                limit=limit, cursor=next_cursor, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
            )

        result = await self._client._run(
            ops.images_list(limit=limit, cursor=cursor, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )
        return _page(result, fetch, _unchanged)

    async def get(
        self,
        image_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Image:
        """Read an image and its builds.

        Args:
            image_id: The image id (``img_...``).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The image.

        Raises:
            NotFoundError: no image in this project has this id.
        """
        return await self._client._run(
            ops.images_get(image_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def delete(
        self,
        image_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Image | None:
        """Delete an image and its provider copies.

        Args:
            image_id: The image id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            None when the image is gone (204), or the image while the provider
            copies are being removed (202).
        """
        return await self._client._run(
            ops.images_delete(image_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def create_build_context(
        self,
        data: bytes | Any,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> BuildContext:
        """Upload the local files a Dockerfile copies.

        Args:
            data: A gzipped tar of the files, as bytes or a binary file object.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The build context. Pass its ``id`` to ``create(build_context_id=...)``.
            It expires 24 hours after its last use.

        Raises:
            MeadowError: ``data`` could not be read. The cause is on ``raw_error``.
        """
        return await self._client._run(
            ops.images_create_build_context(data, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )


class AsyncProjects(_AsyncResource):
    """Projects, the unit that keys, machines and images belong to: ``client.projects``."""

    async def create(
        self,
        *,
        name: str,
        webhook_url: str | None = None,
        max_machines: int | None = None,
        routing: Mapping[str, Any] | None = None,
        default_output_cap: int | None = None,
        max_egress_gb: float | None = None,
        max_always_on_machines: int | None = None,
        idempotency_key: str | None = None,
        extra_body: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Project:
        """Create a project.

        It is sent once after a 5xx, a timeout or a lost connection: a retry
        could make a second project. A 429 is still retried.

        Args:
            name: A name for people. It need not be unique.
            webhook_url: Where to send the events of machines that set no
                ``webhook_url`` of their own. It must be https.
            max_machines: The most machines of this project alive at once.
            routing: Defaults for every request made with this project's keys,
                such as ``{"models": {"sort": "price", "max_price": {"prompt": 1,
                "completion": 4}}}``. ``models`` takes the fields of a model
                call's ``provider`` (``order``, ``only``, ``ignore``,
                ``allow_fallbacks``, ``sort``, ``max_price`` in US dollars per
                million tokens) and ``per_model`` overrides. An entry of
                ``order``, ``only`` or ``ignore`` is a provider (``anthropic``) or
                one of its keys (``anthropic:batch``). ``machines`` and ``lock``
                are the machine defaults and the lock.
            default_output_cap: The output token limit Meadow sends with a
                model call that sets none, for every key of the project. A
                key's own ``default_output_cap`` wins.
            max_egress_gb: The most GB a machine of the project may send out.
            max_always_on_machines: The most always-on machines at once (0,
                the API's default, allows none).
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client
                makes one. With a session token none is made.
            extra_body: Fields to add to the JSON body.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The project. Its ``webhook_secret`` is in this answer only.
        """
        body = _not_none(
            name=name,
            webhook_url=webhook_url,
            max_machines=max_machines,
            routing=_dict(routing),
            default_output_cap=default_output_cap,
            max_egress_gb=max_egress_gb,
            max_always_on_machines=max_always_on_machines,
        )
        call = ops.projects_create(
            body={**body, **(extra_body or {})}, idempotency_key=idempotency_key, timeout=timeout
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[Project]:
        """List the projects of the account, oldest first.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Every project, in one page. ``webhook_secret`` is never included.
        """
        return _page(
            await self._client._run(
                ops.projects_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
            ),
            None,
            _unchanged,
        )

    async def get(
        self,
        project_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Project:
        """Read a project.

        Args:
            project_id: The project id (``prj_...``).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The project.

        Raises:
            NotFoundError: no project has this id.
        """
        return await self._client._run(
            ops.projects_get(project_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def update(
        self,
        project_id: str,
        *,
        name: str | None = None,
        webhook_url: str | None | NotGiven = NOT_GIVEN,
        max_machines: int | None | NotGiven = NOT_GIVEN,
        routing: Mapping[str, Any] | None = None,
        default_output_cap: int | None | NotGiven = NOT_GIVEN,
        max_egress_gb: float | None | NotGiven = NOT_GIVEN,
        max_always_on_machines: int | None = None,
        rotate_webhook_secret: bool | None = None,
        restricted: bool | None = None,
        extra_body: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Project:
        """Change a project. Only the fields you pass are sent.

        A call that rotates the webhook secret is sent once after a 5xx, a
        timeout or a lost connection; any other update is retried.

        Args:
            project_id: The project id.
            name: The new name. None sends nothing.
            webhook_url: The new webhook URL. None sends null, which removes it.
            max_machines: The new cap. None sends null, which removes it.
            default_output_cap: The new default output token limit. None sends
                null, which removes it.
            max_egress_gb: The new egress cap in GB. None sends null, which removes it.
            max_always_on_machines: The new cap on always-on machines. None
                sends nothing.
            routing: The new routing, which replaces the old one as a whole.
                It takes the fields of ``create``'s ``routing``.
                None sends nothing.
            rotate_webhook_secret: True replaces the webhook secret. The new one
                is in this answer only, and the old one keeps working for 24 hours.
            restricted: True shows the project only to owners, admins and the
                people added with ``add_member``.
            extra_body: Fields to add to the JSON body.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The project.
        """
        body = {
            **_not_none(
                name=name,
                routing=_dict(routing),
                rotate_webhook_secret=rotate_webhook_secret,
                restricted=restricted,
                max_always_on_machines=max_always_on_machines,
            ),
            **_passed(
                webhook_url=webhook_url,
                max_machines=max_machines,
                default_output_cap=default_output_cap,
                max_egress_gb=max_egress_gb,
            ),
            **(extra_body or {}),
        }
        return await self._client._run(
            ops.projects_update(project_id, body=body, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def delete(
        self,
        project_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete a project and every API key in it. This cannot be undone.

        Args:
            project_id: The project id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Raises:
            ConflictError: the project still has live machines or images. The
                message says what; nothing was removed.
        """
        await self._client._run(
            ops.projects_delete(project_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def list_members(
        self,
        project_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[ProjectMember]:
        """List the people added to a project, oldest first.

        Needs the ``admin`` scope, or the session of an ``owner`` or ``admin``.

        Args:
            project_id: The project id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Every member, in one page.
        """
        call = ops.projects_list_members(project_id, timeout=timeout)
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers), None, _unchanged
        )

    async def add_member(
        self,
        project_id: str,
        user_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProjectMember:
        """Add a person of the account to a project, so they see it while it is
        restricted. Adding a person who is already there changes nothing.

        Needs the ``admin`` scope, or the session of an ``owner`` or ``admin``.

        Args:
            project_id: The project id.
            user_id: The person's user id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The project member.

        Raises:
            NotFoundError: the person is not in the account (``member_not_found``).
        """
        call = ops.projects_add_member(project_id, user_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def remove_member(
        self,
        project_id: str,
        user_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Remove a person from a project. The keys they minted in it as a
        ``member`` or ``viewer`` are revoked.

        Needs the ``admin`` scope, or the session of an ``owner`` or ``admin``.

        Args:
            project_id: The project id.
            user_id: The person's user id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        call = ops.projects_remove_member(project_id, user_id, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def get_alert_preferences(
        self,
        project_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProjectAlertPreferences:
        """Read the project's alert preferences catalog, channel masters,
        destination readiness, and effective delivery states.

        Needs the ``admin`` scope, or a dashboard session of ``viewer`` or above.

        Args:
            project_id: The project id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The project's resolved alert preferences.
        """
        call = ops.projects_get_alert_preferences(project_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def set_alert_preferences(
        self,
        project_id: str,
        *,
        revision: str,
        channels: Mapping[str, Any],
        overrides: Sequence[Mapping[str, Any]] = (),
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProjectAlertPreferences:
        """Replace the project's email and webhook master switches and sparse
        per-event alert overrides. Omitted events revert to catalog defaults.

        Needs the ``admin`` scope, or a dashboard session of ``admin`` or ``owner``.

        Args:
            project_id: The project id.
            revision: Opaque revision token from the latest read or write.
            channels: Master switches (``{"email": bool, "webhook": bool}``).
            overrides: Sparse list of per-event overrides.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The saved project alert preferences.
        """
        body = {"revision": revision, "channels": dict(channels), "overrides": [dict(o) for o in overrides]}
        call = ops.projects_set_alert_preferences(project_id, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncKeys(_AsyncResource):
    """Meadow API keys: ``client.keys``."""

    async def create(
        self,
        *,
        project_id: str,
        name: str | None = None,
        scopes: Sequence[str] | None = None,
        allowed_models: Sequence[str] | None = None,
        allowed_providers: Sequence[str] | None = None,
        allowed_machine_providers: Sequence[str] | None = None,
        expires_at: str | datetime.datetime | None = None,
        max_requests: int | None = None,
        max_tokens: int | None = None,
        limit: float | None = None,
        model_limit: float | None = None,
        machine_limit: float | None = None,
        limit_action: str | None = None,
        max_machines: int | None = None,
        limit_reset: str | None = None,
        default_output_cap: int | None = None,
        max_egress_gb: float | None = None,
        tool_hold: str | None = None,
        machine_scope: str | None = None,
        zdr: bool | None = None,
        spend_headers: bool | None = None,
        idempotency_key: str | None = None,
        extra_body: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> CreatedKey:
        """Mint a key. A field left as None is not sent; ``0`` and ``[]`` are sent
        as written.

        It is sent once after a 5xx, a timeout or a lost connection: a retry
        could mint a second key. A 429 is still retried.

        Args:
            project_id: The project the key belongs to.
            name: A label for people.
            scopes: Any of ``models``, ``machines``, ``admin``,
                ``egress_secrets``, ``machine_secrets`` and ``workload_identity``.
                Left out, the key gets the minting key's ``models`` and
                ``machines`` scopes.
            allowed_models: The model ids the key may call. Left out, any.
            allowed_providers: The model providers its calls may go to. Left out, any.
            allowed_machine_providers: The machine providers it may use. Left out, any.
            expires_at: When the key stops working, as a datetime or an ISO 8601
                string. Left out, never.
            max_requests: The most model requests per period.
            max_tokens: The most model tokens, input plus output, per period.
            limit: The most US dollars the key may spend per period, on model
                calls and machines together.
            model_limit: The most US dollars the key may spend on model calls per
                period, on top of ``limit``. Machines never count against it.
            machine_limit: The most US dollars the key may spend on machines per
                period, on top of ``limit``. Model calls never count against it.
                ``limit_action`` acts when it is spent, as for ``limit``.
            limit_action: What happens to running machines when ``limit`` or
                ``machine_limit`` is spent. ``stop_machines`` deletes them, and
                ``pause_machines`` pauses them when the provider supports pause
                (falling back to delete otherwise); left out, they keep running.
                It never acts on ``model_limit``.
            max_machines: The most machines alive at once, counting those of
                every key minted from this one.
            limit_reset: ``daily``, ``weekly`` or ``monthly``: when the counters go
                back to zero. Left out, the period is the key's whole life.
            default_output_cap: The output token limit Meadow sends with a
                model call that sets none. It wins over the project's. On a key
                with a dollar ``limit`` it can also lower what a call holds.
            max_egress_gb: The most GB a machine of this key may send out.
                Meadow enforces it once the account's ``sandbox-egress-cap``
                feature is on.
            tool_hold: How a dollar limit holds for server tools: ``strict``
                (the default) or ``estimated``.
            machine_scope: ``own`` limits the key to machines it or its child
                keys create.
            zdr: True enforces zero data retention for model calls on this key
                and its child keys.
            spend_headers: True emits ``x-meadow-key-*`` spend headers on model
                responses when spend tracking is active.
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client
                makes one. With a session token none is made.
            extra_body: Fields to add to the JSON body.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The key. Its ``secret`` is in this answer only: store it now.

        Example::

            key = await client.keys.create(project_id=project_id, name="ci", scopes=["machines"])
            print(key.secret)
        """
        body = _not_none(
            project_id=project_id,
            name=name,
            scopes=_list(scopes),
            allowed_models=_list(allowed_models),
            allowed_providers=_list(allowed_providers),
            allowed_machine_providers=_list(allowed_machine_providers),
            expires_at=_iso_time(expires_at),
            max_requests=max_requests,
            max_tokens=max_tokens,
            limit=limit,
            model_limit=model_limit,
            machine_limit=machine_limit,
            limit_action=limit_action,
            max_machines=max_machines,
            limit_reset=limit_reset,
            default_output_cap=default_output_cap,
            max_egress_gb=max_egress_gb,
            tool_hold=tool_hold,
            machine_scope=machine_scope,
            zdr=zdr,
            spend_headers=spend_headers,
        )
        call = ops.keys_create(body={**body, **(extra_body or {})}, idempotency_key=idempotency_key, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list(
        self,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        include_revoked: bool | None = None,
        include_expired: bool | None = None,
        project_id: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[Key]:
        """List the keys of every project in the account, oldest first. Revoked
        and expired keys are included unless you filter them out.

        Args:
            limit: The page size.
            cursor: The ``next_cursor`` of the previous page.
            include_revoked: Include revoked keys.
            include_expired: Include expired keys.
            project_id: Return only keys belonging to this project.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The first page. ``async for`` over it yields every key.
        """

        async def fetch(next_cursor: str) -> AsyncCursorPage[Key]:
            return await self.list(
                limit=limit,
                cursor=next_cursor,
                include_revoked=include_revoked,
                include_expired=include_expired,
                project_id=project_id,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )

        call = ops.keys_list(
            limit=limit,
            cursor=cursor,
            include_revoked=include_revoked,
            include_expired=include_expired,
            project_id=project_id,
            timeout=timeout,
        )
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers), fetch, _unchanged
        )

    async def get(
        self,
        key_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Key:
        """Read a key. The answer never holds its secret.

        Args:
            key_id: The key id (``key_...``). It is not the secret.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The key.

        Raises:
            NotFoundError: no key has this id.
        """
        return await self._client._run(
            ops.keys_get(key_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def get_current(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Key:
        """Read the key this client authenticates with.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The key.
        """
        return await self._client._run(
            ops.keys_get_current(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def update(
        self,
        key_id: str,
        *,
        name: str | None | NotGiven = NOT_GIVEN,
        disabled: bool | None = None,
        max_requests: int | None | NotGiven = NOT_GIVEN,
        max_tokens: int | None | NotGiven = NOT_GIVEN,
        limit: float | None | NotGiven = NOT_GIVEN,
        model_limit: float | None | NotGiven = NOT_GIVEN,
        machine_limit: float | None | NotGiven = NOT_GIVEN,
        limit_action: str | None | NotGiven = NOT_GIVEN,
        max_machines: int | None | NotGiven = NOT_GIVEN,
        limit_reset: str | None | NotGiven = NOT_GIVEN,
        default_output_cap: int | None | NotGiven = NOT_GIVEN,
        max_egress_gb: float | None | NotGiven = NOT_GIVEN,
        tool_hold: str | None = None,
        zdr: bool | None = None,
        spend_headers: bool | None = None,
        allowed_models: Sequence[str] | None | NotGiven = NOT_GIVEN,
        allowed_providers: Sequence[str] | None | NotGiven = NOT_GIVEN,
        allowed_machine_providers: Sequence[str] | None | NotGiven = NOT_GIVEN,
        extra_body: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Key:
        """Change a key. Only the arguments you pass are sent, so a field you leave
        out keeps its value.

        None sends null, which removes that limit or list. ``0`` and ``[]`` are
        sent as written. A limit cannot be higher than the limit of the key that
        minted this one.

        Args:
            key_id: The key id.
            name: The new label. None clears it.
            disabled: True switches the key and every key minted from it off;
                False switches them back on. None sends nothing.
            max_requests: The new request limit.
            max_tokens: The new token limit.
            limit: The new dollar limit.
            model_limit: The new dollar cap on model calls. None sends null,
                which removes it. It cannot be higher than ``limit``.
            machine_limit: The new dollar cap on machines. None sends null,
                which removes it. It cannot be higher than ``limit``.
                ``limit_action`` acts when it is spent, as for ``limit``.
            limit_action: What happens to running machines when ``limit`` or
                ``machine_limit`` is spent (never ``model_limit``). None leaves
                them running.
            max_machines: The new cap on machines alive at once.
            limit_reset: When the counters reset.
            default_output_cap: The new default output token limit. None sends
                null, which removes it.
            max_egress_gb: The new egress cap in GB. None sends null, which removes it.
            tool_hold: The new ``tool_hold`` mode (``strict`` or ``estimated``).
                None sends nothing.
            zdr: Turn zero data retention on or off for this key. None sends nothing.
            spend_headers: Turn ``x-meadow-key-*`` spend headers on or off. None
                sends nothing.
            allowed_models: The new list of models.
            allowed_providers: The new list of model providers.
            allowed_machine_providers: The new list of machine providers.
            extra_body: Fields to add to the JSON body.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The key.

        Example::

            await client.keys.update(key_id, max_tokens=None)  # remove the token limit
        """
        body = {
            **_not_none(disabled=disabled, tool_hold=tool_hold, zdr=zdr, spend_headers=spend_headers),
            **_passed(
                name=name,
                max_requests=max_requests,
                max_tokens=max_tokens,
                limit=limit,
                model_limit=model_limit,
                machine_limit=machine_limit,
                limit_action=limit_action,
                max_machines=max_machines,
                limit_reset=limit_reset,
                default_output_cap=default_output_cap,
                max_egress_gb=max_egress_gb,
                allowed_models=_list(allowed_models),
                allowed_providers=_list(allowed_providers),
                allowed_machine_providers=_list(allowed_machine_providers),
            ),
            **(extra_body or {}),
        }
        return await self._client._run(
            ops.keys_update(key_id, body=body, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def revoke(
        self,
        key_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Revoke a key and every key minted from it. They stop working at once,
        and stay in ``list`` with ``revoked_at`` set. Revoking twice is not an error.

        Args:
            key_id: The key id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Raises:
            ConflictError: the revoke would leave the account with no usable
                ``admin`` key. Mint another one first.
        """
        await self._client._run(
            ops.keys_revoke(key_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def rotate(
        self,
        key_id: str,
        *,
        grace_period_seconds: int | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> RotatedKey:
        """Replace a key's secret. The key keeps its id and settings.

        It sends an ``Idempotency-Key``, and a 429 is retried with the same one.
        It is sent once after a 5xx, a timeout or a lost connection: a second
        rotation would replace the new secret.

        Args:
            key_id: The key id.
            grace_period_seconds: Seconds the old secret keeps working, at most
                604800 (7 days). Left out or 0, it stops at once.
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client
                makes one. With a session token none is made.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The key. Its new ``secret`` is in this answer only.
        """
        call = ops.keys_rotate(
            key_id, grace_period_seconds=grace_period_seconds, idempotency_key=idempotency_key, timeout=timeout
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


def _not_none(**values: Any) -> dict[str, Any]:
    """The values that are not None. An empty list or map and a 0 stay."""
    return {k: v for k, v in values.items() if v is not None}


def _passed(**values: Any) -> dict[str, Any]:
    """The values the caller passed, None included (it is sent as null)."""
    return {k: v for k, v in values.items() if not isinstance(v, NotGiven)}


def _list(values: Any) -> Any:
    """A sequence as a list. None and ``NOT_GIVEN`` pass through."""
    return list(values) if values is not None and not isinstance(values, NotGiven) else values


def _dict(values: Mapping[str, Any] | None) -> dict[str, Any] | None:
    """A mapping as a dict. None passes through."""
    return dict(values) if values is not None else None


def _iso_time(value: str | datetime.datetime | None) -> str | None:
    """A datetime as an ISO 8601 string. A string or None passes through."""
    return value.isoformat() if isinstance(value, datetime.datetime) else value


class AsyncProviderKeys(_AsyncResource):
    """Your stored keys for model providers and machine providers: ``client.provider_keys``.

    Meadow checks a credential with the provider when you store it, and never
    returns it. A provider key belongs to one project. The calls that name a
    key by provider and name act on the keys of the project in context: the
    API key's own project, or, for a session token, the project you send in
    an ``x-meadow-project`` header (``default_headers=`` or ``extra_headers=``).
    A session token without it gets 400 ``parameter_missing`` on every call
    here except ``list`` and ``list_modal_environments``.
    """

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[ProviderKey]:
        """List the stored provider keys, without their credentials: one entry per
        key, sorted by provider and then by ``position``. A provider can hold
        several named keys, so it can appear more than once. ``project_id`` is
        the project each key belongs to.

        An API key sees the keys of its own project. A session token sees the
        keys of the project in its ``x-meadow-project`` header, or, without
        one, every key of the projects the person may see.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Every stored key, in one page.
        """
        return _page(
            await self._client._run(
                ops.provider_keys_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
            ),
            None,
            _unchanged,
        )

    async def set(
        self,
        provider: str,
        *,
        credentials: Mapping[str, Any],
        project_id: str | None = None,
        project_ids: Sequence[str] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderKey:
        """Store the credential of a provider's first key (``position`` 1) in the
        project in context, replacing
        the one stored before. A provider with no key gets one named ``default``;
        its other keys stay as they are (``set_key`` stores one by name).
        Meadow checks it with the provider first, and never returns it.

        Args:
            provider: The provider, such as ``modal``, ``daytona`` or ``anthropic``.
            credentials: The provider's fields. ``modal`` takes ``token_id`` and
                ``token_secret``, ``blaxel`` takes ``api_key`` and ``workspace``,
                ``vercel`` takes ``token``, ``team_id`` and ``project_id``; most
                model providers take ``api_key``.
            project_id: The project the key belongs to. Left out or None, it is
                not sent: a new key belongs to the calling API key's project, or
                to the project in ``x-meadow-project`` for a session token, and a
                replace keeps the key in its project. When one of those is there,
                this must name the same project.
            project_ids: Deprecated: pass ``project_id``. The older form of
                ``project_id``, a list of one project. Pass one of the two.
                Left out or None, it is not sent. ``[]`` or a list of more than
                one is sent as written and the API refuses it with
                ``BadRequestError``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The stored key, without its credential.

        Raises:
            BadRequestError: the provider refused the credential, or ``project_id``
                names another project than the one in context. Nothing was stored.
            NotFoundError: the project does not exist or is hidden from you
                (``project_not_found``).
            InternalServerError: Meadow could not reach the provider (502). Nothing
                was stored; try again.
            MeadowError: ``provider`` is not a known provider. No request is sent.

        Example::

            await client.provider_keys.set("modal", credentials={"token_id": "ak-...", "token_secret": "as-..."})
        """
        body = {
            "credentials": dict(credentials),
            "project_id": project_id,
            "project_ids": list(project_ids) if project_ids is not None else None,
        }
        return await self._client._run(
            ops.provider_keys_set(provider, body=body, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def delete(
        self,
        provider: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Remove a provider's first key (``position`` 1) in the project in context.
        Its other keys stay and move up; ``delete_key`` removes one by name.

        A ``daytona`` or ``modal`` key that still has machines starting,
        running or stopping on it is not deleted. Switch it off with
        ``update_key(provider, name, disabled=True)`` instead, and delete it once
        they have ended.

        Args:
            provider: The provider slug, such as ``anthropic`` or ``daytona``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Raises:
            NotFoundError: no key is stored for this provider.
            ConflictError: machines still run on the key (``provider_key_in_use``).
                Nothing was deleted.
            MeadowError: ``provider`` is not a known provider.
        """
        await self._client._run(
            ops.provider_keys_delete(provider, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def verify(
        self,
        provider: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderKey:
        """Check the credential of a provider's first key again, without sending it.

        Needs the ``admin`` scope, or the session of an ``owner`` or ``admin``.

        Args:
            provider: The provider slug, such as ``anthropic`` or ``daytona``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The stored key. When the provider accepts the credential,
            ``verified_at`` is now.

        Raises:
            BadRequestError: the provider refused it (``provider_credentials_rejected``).
                Nothing changes.
            NotFoundError: no key is stored for this provider.
            MeadowError: ``provider`` is not a known provider.
        """
        return await self._client._run(
            ops.provider_keys_verify(provider, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def set_key(
        self,
        provider: str,
        name: str,
        *,
        credentials: Mapping[str, Any],
        project_id: str | None = None,
        project_ids: Sequence[str] | None = None,
        allowed_models: Sequence[str] | None | NotGiven = NOT_GIVEN,
        disabled: bool | None = None,
        position: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderKey:
        """Store a credential under a key name in the project in context. A new
        name adds a key, last in the order unless ``position`` says otherwise. A
        name the provider already has in the project replaces that key's
        credential and the settings you pass. Meadow checks the credential with
        the provider first, and never returns it.

        A project holds up to 10 keys of each provider, ``daytona`` and
        ``modal`` included.
        Needs the ``admin`` scope, or the session of an ``owner`` or ``admin``.

        Args:
            provider: The provider, such as ``anthropic``.
            name: The key's name: 1 to 64 of ``a-z``, ``0-9``, ``_`` and ``-``.
            credentials: The provider's fields, as for ``set``.
            project_id: The project the key belongs to, as for ``set``. Left out
                or None, it is not sent.
            project_ids: Deprecated: pass ``project_id``. The older form of
                ``project_id``, a list of one project. Left out or None, it is
                not sent.
            allowed_models: The models the key may serve. None sends null, which
                means every model. Left out, a replace keeps the key's list and a
                new key serves every model.
            disabled: True stores the key switched off. Left out or None, not sent.
            position: Where the key goes among the provider's keys, from 1.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The stored key, without its credential.

        Raises:
            BadRequestError: the provider refused the credential, the project holds
                its most keys of the provider (``provider_key_limit_reached``), or
                ``project_id`` names another project than the one in context.
                Nothing was stored.
            InternalServerError: Meadow could not reach the provider (502). Nothing
                was stored; try again.
            MeadowError: ``provider`` is not a known provider, or ``name`` cannot go
                into a URL. No request is sent.

        Example::

            await client.provider_keys.set_key(
                "anthropic", "batch", credentials={"api_key": "sk-ant-..."}, allowed_models=["claude-haiku-4-5"]
            )
        """
        body = {
            "credentials": dict(credentials),
            **_not_none(project_id=project_id, project_ids=_list(project_ids), disabled=disabled, position=position),
            **_passed(allowed_models=_list(allowed_models)),
        }
        return await self._client._run(
            ops.provider_keys_set_key(provider, name, body=body, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def update_key(
        self,
        provider: str,
        name: str,
        *,
        new_name: str | NotGiven = NOT_GIVEN,
        disabled: bool | None = None,
        project_ids: Sequence[str] | None = None,
        allowed_models: Sequence[str] | None | NotGiven = NOT_GIVEN,
        position: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderKey:
        """Change a named key without its credential: rename it, switch it off
        or on, limit it, or move it. Only the arguments you pass are sent, so a
        field you leave out keeps its value. A rename keeps the key's ``id``, so
        project routing that names the key keeps working.

        Needs the ``admin`` scope, or the session of an ``owner`` or ``admin``.

        Args:
            provider: The provider slug, such as ``anthropic`` or ``daytona``.
            name: The key's current name.
            new_name: A new name for the key (the API's ``name`` field).
            disabled: True switches the key off, False on. None is not sent.
            project_ids: Deprecated: a key cannot move between projects, so
                leave it out (``set_key`` in another project stores the same
                credential there). The API accepts only the key's own project, as a
                list of one, and refuses anything else with ``BadRequestError``.
                Left out or None, not sent.
            allowed_models: The models the key may serve. None sends null, which
                lets it serve every model.
            position: Where the key goes among the provider's keys, from 1.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The changed key.

        Raises:
            NotFoundError: the provider has no key by that name in the project in
                context.
            ConflictError: another key of the provider in the project has
                ``new_name`` (``provider_key_name_taken``).
            MeadowError: ``provider`` is not a known provider, or ``name`` cannot go
                into a URL. No request is sent.

        Example::

            await client.provider_keys.update_key("anthropic", "batch", new_name="team-a", disabled=True)
        """
        body = {
            **_not_none(disabled=disabled, position=position, project_ids=_list(project_ids)),
            **_passed(name=new_name, allowed_models=_list(allowed_models)),
        }
        return await self._client._run(
            ops.provider_keys_update_key(provider, name, body=body, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def delete_key(
        self,
        provider: str,
        name: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete one named key of the project in context. The keys after it move
        up one position, model calls stop using it at once, and project routing
        that names it skips it.

        A ``daytona`` or ``modal`` key that still has machines starting,
        running or stopping on it is not deleted. Switch it off with
        ``update_key(provider, name, disabled=True)`` instead, and delete it once
        they have ended.

        Needs the ``admin`` scope, or the session of an ``owner`` or ``admin``.

        Args:
            provider: The provider slug, such as ``anthropic`` or ``daytona``.
            name: The key's name.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Raises:
            NotFoundError: the provider has no key by that name.
            ConflictError: machines still run on the key (``provider_key_in_use``).
                Nothing was deleted.
            MeadowError: ``provider`` is not a known provider, or ``name`` cannot go
                into a URL. No request is sent.
        """
        await self._client._run(
            ops.provider_keys_delete_key(provider, name, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def verify_key(
        self,
        provider: str,
        name: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderKey:
        """Check one named key's credential with the provider again, as ``verify``
        does for the first key. It does not try the models in ``allowed_models``.

        Needs the ``admin`` scope, or the session of an ``owner`` or ``admin``.

        Args:
            provider: The provider slug, such as ``anthropic`` or ``daytona``.
            name: The key's name.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The key. When the provider accepts the credential, ``verified_at`` is now.

        Raises:
            BadRequestError: the provider refused it. Nothing changes.
            NotFoundError: the provider has no key by that name.
            MeadowError: ``provider`` is not a known provider, or ``name`` cannot go
                into a URL. No request is sent.
        """
        return await self._client._run(
            ops.provider_keys_verify_key(provider, name, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def list_modal_environments(
        self,
        *,
        token_id: str,
        token_secret: str,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[ModalEnvironment]:
        """List the environments a Modal token can see, before you store it, to
        pick the one for ``set_key``'s credentials. Nothing is stored.

        Args:
            token_id: The Modal token id.
            token_secret: The Modal token secret.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Every environment, in one page, each with ``name``, ``default`` and
            the token's ``role`` in it.

        Raises:
            BadRequestError: Modal refused the token.
        """
        call = ops.provider_keys_list_modal_environments(token_id=token_id, token_secret=token_secret, timeout=timeout)
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers), None, _unchanged
        )

    async def reorder(
        self,
        provider: str,
        names: Sequence[str],
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[ProviderKey]:
        """Set the order a provider's keys in the project in context are tried in.
        The first key is the one ``set``, ``delete`` and ``verify`` act on.

        Needs the ``admin`` scope, or the session of an ``owner`` or ``admin``.

        Args:
            provider: The provider slug, such as ``anthropic`` or ``daytona``.
            names: Every key name of the provider, once each, in the order to try them.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The provider's keys in their new order, in one page.

        Raises:
            BadRequestError: ``names`` does not name every key of the provider once.
            MeadowError: ``provider`` is not a known provider. No request is sent.

        Example::

            await client.provider_keys.reorder("anthropic", ["batch", "default"])
        """
        return _page(
            await self._client._run(
                ops.provider_keys_reorder(provider, names, timeout=timeout),
                max_retries=max_retries,
                extra_headers=extra_headers,
            ),
            None,
            _unchanged,
        )


class AsyncUsage(_AsyncResource):
    """Usage records, totals, single model calls, list prices and retention: ``client.usage``."""

    async def get(
        self,
        *,
        from_: str | None = None,
        to: str | None = None,
        bucket: str | None = None,
        group_by: str | None = None,
        project_id: str | None = None,
        key_id: str | None = None,
        provider: str | None = None,
        model: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> UsageReport:
        """Usage totals, and a series over time. A filter left as None is not sent.

        Args:
            from_: The start, as an ISO 8601 time. (``from`` is a Python keyword.)
            to: The end, as an ISO 8601 time.
            project_id: Only this project.
            key_id: Only this key.
            provider: Only this provider.
            model: Only this model.
            bucket: The series step: ``hour`` or ``day``.
            group_by: Split the totals by ``project``, ``key``, ``provider``,
                ``model`` or ``none``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The usage report.
        """
        query = {
            "from_": from_,
            "to": to,
            "bucket": bucket,
            "group_by": group_by,
            "project_id": project_id,
            "key_id": key_id,
            "provider": provider,
            "model": model,
        }
        return await self._client._run(
            ops.usage_get(query=query, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def list_requests(
        self,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        from_: str | None = None,
        to: str | None = None,
        project_id: str | None = None,
        key_id: str | None = None,
        provider: str | None = None,
        model: str | None = None,
        status: str | None = None,
        fell_back: bool | None = None,
        request_id: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[UsageRequest]:
        """List usage records, one per model call, newest first. A filter left as
        None is not sent.

        Args:
            limit: The page size.
            cursor: The ``next_cursor`` of the previous page.
            from_: The start, as an ISO 8601 time. (``from`` is a Python keyword.)
            to: The end, as an ISO 8601 time.
            project_id: Only this project.
            key_id: Only this key.
            provider: Only this provider.
            model: Only this model.
            status: ``served`` or ``failed``.
            fell_back: Only calls that fell back to another provider (True), or
                only calls that did not (False).
            request_id: Only the call with this request id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The first page. ``async for`` over it yields every record.
        """
        filters: dict[str, Any] = {
            "from_": from_,
            "to": to,
            "project_id": project_id,
            "key_id": key_id,
            "provider": provider,
            "model": model,
            "status": status,
            "fell_back": fell_back,
            "request_id": request_id,
        }

        async def fetch(next_cursor: str) -> AsyncCursorPage[UsageRequest]:
            return await self.list_requests(
                limit=limit,
                cursor=next_cursor,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
                **filters,
            )

        call = ops.usage_list_requests(query={"limit": limit, "cursor": cursor, **filters}, timeout=timeout)
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers), fetch, _unchanged
        )

    async def get_pricing(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> PricingTable:
        """The list prices Meadow holds, for models and machines. They are list
        prices, not a bill.

        It needs no credential, and the client sends none on this call.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The price table.
        """
        return await self._client._run(
            ops.usage_get_pricing(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def get_retention(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Retention:
        """How many days usage records and audit log entries are kept.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The retention. A ``None`` number of days means kept with no limit.
        """
        return await self._client._run(
            ops.usage_get_retention(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def get_generation(
        self,
        generation_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Generation:
        """One model call, in OpenRouter's generation shape: the provider, the
        model, the tokens, the latency and the cost. Meadow stores no prompt
        and no answer, so neither is here.

        A key with the ``admin`` scope reads any call in the account, any
        other key only its own calls. The record is written when the call
        ends, so a lookup right after the answer can raise ``NotFoundError``
        for a moment.

        Args:
            generation_id: Meadow's request id (the ``x-request-id`` of the
                model call, ``req_...``), or the ``id`` in the provider's answer,
                such as ``chatcmpl-...``, ``resp_...`` or ``msg_...``. At most
                128 characters. An id that matches several calls returns the
                newest.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The call. ``total_cost`` is the provider's charge as Meadow measured
            or estimated it (``cost_status`` says which), or None when unknown.

        Raises:
            NotFoundError: no call with that id that this key may read (code
                ``generation_not_found``).
            BadRequestError: the id is empty or longer than 128 characters.
        """
        return await self._client._run(
            ops.usage_get_generation(generation_id, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )


class AsyncBudgets(_AsyncResource):
    """Spending budgets: ``client.budgets``.

    ``get``, ``set`` and ``delete`` act on the account's budget, and
    ``get_project``, ``set_project``, ``update_project_notification_channel``
    and ``delete_project`` on a project's.
    """

    async def get(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Budget:
        """Read the account's budget.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The budget, with the spend so far in this window.

        Raises:
            NotFoundError: the account has no budget.
        """
        return await self._client._run(
            ops.budgets_get(None, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def set(
        self,
        *,
        limit_usd: float,
        reset_interval: str,
        hard_limit: bool | None = None,
        alert_thresholds: Sequence[float] | None = None,
        notification_channel: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Budget:
        """Set the account's budget, replacing the one before.

        Args:
            limit_usd: The amount to watch in each window, in US dollars.
            reset_interval: The window: ``daily``, ``weekly`` or ``monthly``.
            hard_limit: True makes ``limit_usd`` a ceiling for the window. Left
                out, the budget only sends alerts.
            alert_thresholds: Percentages of ``limit_usd`` that send an alert.
                ``[]`` sends none; left out, the server uses ``[50, 75, 100]``.
            notification_channel: Where alert emails go. Left out, no email.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The budget.
        """
        body = _budget_body(limit_usd, reset_interval, hard_limit, alert_thresholds, notification_channel)
        return await self._client._run(
            ops.budgets_set(None, body=body, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def delete(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Remove the account's budget.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client._run(
            ops.budgets_delete(None, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def get_project(
        self,
        project_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Budget:
        """Read a project's budget.

        Args:
            project_id: The project id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The budget, with the spend so far in this window.

        Raises:
            NotFoundError: the project has no budget.
        """
        return await self._client._run(
            ops.budgets_get(_require_project_id(project_id), timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def set_project(
        self,
        project_id: str,
        *,
        limit_usd: float,
        reset_interval: str,
        hard_limit: bool | None = None,
        alert_thresholds: Sequence[float] | None = None,
        notification_channel: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Budget:
        """Set a project's budget, replacing the one before.

        Args:
            project_id: The project id.
            limit_usd: The amount to watch in each window, in US dollars.
            reset_interval: The window: ``daily``, ``weekly`` or ``monthly``.
            hard_limit: True makes ``limit_usd`` a ceiling for the window. Left
                out, the budget only sends alerts.
            alert_thresholds: Percentages of ``limit_usd`` that send an alert.
                ``[]`` sends none; left out, the server uses ``[50, 75, 100]``.
            notification_channel: Where alert emails go. Left out, no email.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The budget.
        """
        body = _budget_body(limit_usd, reset_interval, hard_limit, alert_thresholds, notification_channel)
        return await self._client._run(
            ops.budgets_set(_require_project_id(project_id), body=body, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def delete_project(
        self,
        project_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Remove a project's budget.

        Args:
            project_id: The project id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client._run(
            ops.budgets_delete(_require_project_id(project_id), timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def update_project_notification_channel(
        self,
        project_id: str,
        *,
        expected_updated_at: datetime.datetime | str,
        notification_channel: Mapping[str, Any] | None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Budget:
        """Replace only the email notification channel of a project's budget.

        Args:
            project_id: The project id.
            expected_updated_at: The ``updated_at`` timestamp from the last budget
                read. The server returns 409 if the budget changed concurrently.
            notification_channel: Where alert emails go, or None to remove all
                email recipients.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The updated project budget.

        Raises:
            NotFoundError: the project has no budget.
            ConflictError: the budget changed since ``expected_updated_at``.
        """
        return await self._client._run(
            ops.budgets_update_project_notification_channel(
                _require_project_id(project_id),
                expected_updated_at=expected_updated_at,
                notification_channel=notification_channel,
                timeout=timeout,
            ),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )


def _require_project_id(project_id: str) -> str:
    # A project id that is None must not fall through to the account budget.
    """``project_id``, checked to be a string, so that None never reaches the
    account's budget by mistake.

    Raises:
        TypeError: ``project_id`` is not a string.
    """
    if not isinstance(project_id, str):
        raise TypeError("project_id must be a string")
    return project_id


def _budget_body(
    limit_usd: float,
    reset_interval: str,
    hard_limit: bool | None,
    alert_thresholds: Sequence[float] | None,
    notification_channel: Mapping[str, Any] | None,
) -> dict[str, Any]:
    """The body of a budget write. A field left as None is not sent."""
    body: dict[str, Any] = {"limit_usd": limit_usd, "reset_interval": reset_interval}
    if hard_limit is not None:
        body["hard_limit"] = hard_limit
    if alert_thresholds is not None:
        body["alert_thresholds"] = list(alert_thresholds)
    if notification_channel is not None:
        body["notification_channel"] = dict(notification_channel)
    return body


class AsyncAuditLogs(_AsyncResource):
    """The audit log of changes made through the API: ``client.audit_logs``."""

    async def list(
        self,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        type: str | None = None,
        project_id: str | None = None,
        actor_key_id: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[AuditLog]:
        """List audit log entries, newest first. A filter left as None is not sent.

        Args:
            limit: The page size.
            cursor: The ``next_cursor`` of the previous page.
            type: Only entries of this type, such as ``key.created``.
            project_id: Only entries about this project.
            actor_key_id: Only changes made by this key.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The first page. ``async for`` over it yields every entry.
        """
        filters: dict[str, Any] = {"type": type, "project_id": project_id, "actor_key_id": actor_key_id}

        async def fetch(next_cursor: str) -> AsyncCursorPage[AuditLog]:
            return await self.list(
                limit=limit,
                cursor=next_cursor,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
                **filters,
            )

        call = ops.audit_logs_list(query={"limit": limit, "cursor": cursor, **filters}, timeout=timeout)
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers), fetch, _unchanged
        )


class AsyncMembers(_AsyncResource):
    """The people in the account: ``client.members``.

    Needs a session token (``session_token=``): an API key gets 403
    ``scope_missing``.
    """

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[Member]:
        """List the people in the account, with their roles.

        Needs a session token (``session_token=``): an API key gets 403
        ``scope_missing``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Every member, in one page.
        """
        return _page(
            await self._client._run(
                ops.members_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
            ),
            None,
            _unchanged,
        )

    async def update(
        self,
        user_id: str,
        *,
        role: str,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Member:
        """Set a person's role. Only an ``owner`` may call it.

        A lower role revokes the keys the person minted that the new role could
        not mint.

        Needs a session token (``session_token=``): an API key gets 403
        ``scope_missing``.

        Args:
            user_id: The person's user id.
            role: ``owner``, ``admin``, ``member`` or ``viewer``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The member.
        """
        return await self._client._run(
            ops.members_update(user_id, role=role, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def remove(
        self,
        user_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Remove a person from the account, revoking every key they minted.

        An ``owner`` can remove anyone, and any person can remove themselves.

        Needs a session token (``session_token=``): an API key gets 403
        ``scope_missing``.

        Args:
            user_id: The person's user id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client._run(
            ops.members_remove(user_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )


class AsyncInvites(_AsyncResource):
    """Invites to join the account: ``client.invites``.

    ``get_link`` needs no credential. The other calls need a session token
    (``session_token=``): an API key gets 403 ``scope_missing``.
    """

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[Invite]:
        """List the account's open invites, oldest first.

        Needs a session token (``session_token=``): an API key gets 403
        ``scope_missing``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            Every open invite, in one page.
        """
        return _page(
            await self._client._run(
                ops.invites_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
            ),
            None,
            _unchanged,
        )

    async def create(
        self,
        *,
        email: str,
        role: str,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Invite:
        """Invite an email address with a role. Only an ``owner`` may call it.

        The invite lasts 7 days. Meadow emails it after it is saved; the email
        never makes the invite fail, and ``email_status`` says what happened
        (``resend`` emails it again). It is sent once after a 5xx, a timeout or
        a lost connection: list the invites before you send it again.

        Needs a session token (``session_token=``): an API key gets 403
        ``scope_missing``.

        Args:
            email: The address to invite.
            role: ``owner``, ``admin``, ``member`` or ``viewer``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The invite.
        """
        return await self._client._run(
            ops.invites_create(email=email, role=role, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def revoke(
        self,
        invite_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Revoke an open invite, so nobody can accept it. Only an ``owner`` may
        call it.

        Needs a session token (``session_token=``): an API key gets 403
        ``scope_missing``.

        Args:
            invite_id: The invite id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client._run(
            ops.invites_revoke(invite_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def resend(
        self,
        invite_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Invite:
        """Email an open invite to its address again. The link and the expiry
        stay the same. Only an ``owner`` may call it.

        One invite may be emailed again 3 times, at least 10 minutes after its
        last email. It is sent once after a 5xx, a timeout or a lost connection.

        Needs a session token (``session_token=``): an API key gets 403
        ``scope_missing``.

        Args:
            invite_id: The invite id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The invite, with the result of the new email in ``email_status``.

        Raises:
            NotFoundError: no open invite has this id (``invite_not_found``).
            ConflictError: an email for the invite is still pending
                (``invite_email_pending``), or the server sends no email
                (``email_not_configured``).
            RateLimitError: the invite or the account was emailed too often
                (``invite_email_rate_limited``).
            MeadowError: ``invite_id`` cannot go into a URL. No request is sent.
        """
        return await self._client._run(
            ops.invites_resend(invite_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def accept(
        self,
        invite_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Membership:
        """Join the invite's account with its role. The session's email must be the
        invited address, verified.

        It is sent once after a 5xx, a timeout or a lost connection: read
        ``me.get()`` before you send it again.

        Needs a session token (``session_token=``): an API key gets 403
        ``scope_missing``.

        Args:
            invite_id: The invite id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The new membership.
        """
        return await self._client._run(
            ops.invites_accept(invite_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def get_link(
        self,
        token: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> InviteLink:
        """Read an open invite from the token in its link. It grants nothing.

        It needs no credential, and the client sends none on this call.

        Args:
            token: The token from the invite link.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The account's name, the role, the address with most of it hidden, and
            when the invite expires.

        Raises:
            NotFoundError: no open invite has this token (``invite_not_found``).
        """
        return await self._client._run(
            ops.invites_get_link(token, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )


class AsyncMe(_AsyncResource):
    """The signed-in person: ``client.me``.

    Needs a session token (``session_token=``): an API key gets 403
    ``scope_missing``.
    """

    async def get(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MeObject:
        """Read the signed-in person, their memberships, and the invites they can
        accept.

        Needs a session token (``session_token=``): an API key gets 403
        ``scope_missing``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The person.
        """
        return await self._client._run(
            ops.me_get(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def get_preferences(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> UserPreferences:
        """Read the person's saved dashboard layout.

        Needs a session token (``session_token=``): an API key gets 403
        ``scope_missing``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The preferences.
        """
        return await self._client._run(
            ops.me_get_preferences(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def set_preferences(
        self,
        *,
        home_layout: Mapping[str, Any],
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> UserPreferences:
        """Replace the person's saved dashboard layout as a whole.

        Needs a session token (``session_token=``): an API key gets 403
        ``scope_missing``.

        Args:
            home_layout: The new layout.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The preferences.
        """
        call = ops.me_set_preferences(home_layout=home_layout, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncAccessRequests(_AsyncResource):
    """Requests for access to Meadow: ``client.access_requests``."""

    async def create(
        self,
        *,
        email: str,
        name: str,
        company: str,
        use_case: str,
        needs: str,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AccessRequestReceived:
        """Request account access.

        It needs no credential, and the client sends none on this call. It is
        sent once after a 5xx, a timeout or a lost connection. Every valid
        request gets the same answer.

        Args:
            email: The address to approve.
            name: The name of the person asking.
            company: Their company.
            use_case: What they want to build, 10 to 1000 characters.
            needs: ``models``, ``machines`` or ``both``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            ``status`` ``received``.
        """
        body = {"email": email, "name": name, "company": company, "use_case": use_case, "needs": needs}
        return await self._client._run(
            ops.access_requests_create(body=body, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )


__all__ = [
    "AsyncMeadow",
    "AsyncMachine",
    "AsyncCursorPage",
    "AsyncMachines",
    "AsyncImages",
    "AsyncProjects",
    "AsyncKeys",
    "AsyncProviderKeys",
    "AsyncUsage",
    "AsyncBudgets",
    "AsyncAuditLogs",
    "AsyncMembers",
    "AsyncInvites",
    "AsyncMe",
    "AsyncAccessRequests",
    "DEFAULT_BASE_URL",
]
