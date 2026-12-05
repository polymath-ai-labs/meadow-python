"""The async client. ``_sync_api.py`` is made from this file by
``scripts/make_sync.py``: edit this one, then run the script."""

from __future__ import annotations

import asyncio
import builtins
import datetime
import inspect
import ipaddress
import os
import platform
import sys
import time
import urllib.parse
from collections.abc import AsyncIterator, Callable, Mapping, Sequence
from collections.abc import Iterator as _Iterator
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
    CommandFailedError,
    ExecStreamError,
    ExecStreamTimeoutError,
    MeadowError,
    NotFoundError,
    ResponseTooLargeError,
    SandboxFailedError,
    origin,
    safe_text,
    sandbox_failed,
    status_error,
    stream_error,
    transport_error,
)
from ._generated.models import (
    AccessRequestReceived,
    Agent,
    AgentCredential,
    Attempt,
    AuditLog,
    BucketMount,
    Budget,
    BuildContext,
    CodeContextList,
    CodeRunResult,
    CreatedKey,
    DesktopA11YFindResult,
    DesktopA11YTree,
    DesktopInfo,
    DesktopRecording,
    DesktopStream,
    DesktopWindowList,
    EgressSecret,
    Exec,
    ExecAttach,
    ExecPortList,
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
    GeminiModel,
    GeminiModelList,
    Generation,
    Image,
    ImageBuildLogList,
    Invite,
    InviteLink,
    Key,
    MCPGatewayToken,
    MCPSecret,
    Member,
    Membership,
    ModalEnvironment,
    Model,
    ModelList,
    NetworkRules,
    PortAccess,
    PricingTable,
    Project,
    ProjectMember,
    Provider,
    ProviderAccountFacts,
    ProviderKey,
    ProviderList,
    ProviderTemplateCleanupResult,
    ProviderTemplateList,
    ProviderTemplateTagList,
    ProviderTemplateTagsAssignResult,
    ProviderWebhook,
    ProviderWebhookCreated,
    Resources,
    Retention,
    RotatedKey,
    SandboxAlwaysOnWindow,
    SandboxCost,
    SandboxFailureReason,
    SandboxGpu,
    SandboxLabels,
    SandboxLogEntry,
    SandboxMetrics,
    SandboxNetwork,
    SandboxNetworkUsage,
    SandboxPersistentStorage,
    SandboxProvider,
    SandboxProviderSecrets,
    SandboxRoute,
    SandboxSidecar,
    SandboxSidecarExecResult,
    SandboxSidecarList,
    SandboxSidecars,
    SandboxStatusReason,
    SandboxWorkloadIdentity,
    SkippedProvider,
    Snapshot,
    SshAccess,
    UsageReport,
    UsageRequest,
    UserPreferences,
    Volume,
    VolumeMount,
)
from ._generated.models import Me as MeObject
from ._generated.models import Sandbox as SandboxObject
from ._generated.types import UNSET, Unset
from ._operations import NOT_GIVEN, Call, NotGiven, Timeout, parse_response
from ._retry import DEFAULT_MAX_RETRIES, backoff, delay_before_retry, should_retry_status
from ._streaming import (
    CODE_EVENTS,
    WATCH_EVENTS,
    CodeRunEvent,
    ExecEvent,
    ExecStreamParser,
    FileWatchEvent,
    StreamTooLarge,
)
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
    """The values a sandbox create sent (``ops.request_values``), kept on the
    handle it returns, so a ``SandboxFailedError`` that ``wait_running``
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
    """A client for Meadow's own API: sandboxes, images, projects, keys, provider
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
        sandboxes: Sandboxes, and the commands and files inside them.
        images: Images built from a Dockerfile.
        projects: Projects and their members.
        keys: Meadow API keys.
        snapshots: Saved sandboxes to start new ones from.
        volumes: Named storage that outlives a sandbox.
        providers: The sandbox providers and what each can run.
        provider_keys: Your stored provider keys.
        agent_credentials: Stored agent sign-ins (Codex, Claude Code).
        usage: Usage records, totals, prices and retention.
        budgets: The account's and each project's budget.
        audit_logs: Changes made through the API.
        members: The people in the account. Needs a session token.
        invites: Invites to the account. Needs a session token, except ``get_link``.
        me: The signed-in person. Needs a session token.
        access_requests: Requests for access. Needs no credential.
        models: The models Meadow serves, and base URLs for the model SDKs.
        networks: Private networks for sandboxes.
        egress_secrets: Secrets the provider adds to outbound requests.
        mcp_secrets: Keys for MCP servers in E2B's gateway.
        e2b_webhooks: Receivers for E2B's lifecycle webhooks.
        provider_templates: Templates Meadow built in a provider account.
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
        self.sandboxes = AsyncSandboxes(self)
        self.snapshots = AsyncSnapshots(self)
        self.volumes = AsyncVolumes(self)
        self.providers = AsyncProviders(self)
        self.agent_credentials = AsyncAgentCredentials(self)
        self.images = AsyncImages(self)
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
        self.models = AsyncModels(self)
        self.networks = AsyncNetworks(self)
        self.egress_secrets = AsyncEgressSecrets(self)
        self.mcp_secrets = AsyncMCPSecrets(self)
        self.e2b_webhooks = AsyncE2BWebhooks(self)
        self.provider_templates = AsyncProviderTemplates(self)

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


class AsyncSandbox:
    """A sandbox, and the calls that act on it.

    ``sandboxes.create``, ``get``, ``list`` and ``update`` return this handle.
    Each field of the API's ``Sandbox`` object (``id``, ``status``,
    ``provider``, ...) is a typed property that reads ``data``. A field a
    newer server sends that this version has no property for is still
    readable as an attribute. ``async with`` deletes the sandbox at the end
    of the block, also when the block raises.

    Example::

        sandbox = await client.sandboxes.get(sandbox_id)
        await sandbox.wait_running()
        await sandbox.upload_file("/tmp/input.txt", "hello")
        result = await sandbox.exec("wc -c /tmp/input.txt")
        print(result.stdout)

    Attributes:
        data: The ``meadow.types.Sandbox`` model this handle last read.
    """

    def __init__(self, client: AsyncMeadow, data: SandboxObject, sent: tuple[str, ...] = ()) -> None:
        self._client = client
        self.data = data
        # What the create that returned this handle sent, redacted from a SandboxFailedError.
        self._sent = _Sent(sent)

    if not TYPE_CHECKING:
        # A field a newer server sends that this version has no property
        # for still reads through. Type checkers see only the properties.
        def __getattr__(self, name: str) -> Any:
            return getattr(self.data, name)

    def __repr__(self) -> str:
        return f"AsyncSandbox(id={self.data.id!r}, status={_status(self.data)!r})"

    @property
    def id(self) -> str:
        """The sandbox id (``sbx_...``)."""
        return self.data.id

    @property
    def status(self) -> str:
        """``creating``, ``running``, ``paused``, ``terminating``, ``terminated``
        or ``failed``, as a plain string. A newer server may send a status this
        version does not list; it comes through as written."""
        return _status(self.data)

    @property
    def project_id(self) -> str:
        """The project the sandbox belongs to."""
        return self.data.project_id

    @property
    def created_at(self) -> datetime.datetime:
        """When the sandbox was created."""
        return self.data.created_at

    @property
    def name(self) -> None | str | Unset:
        """The label you gave it."""
        return self.data.name

    @property
    def failure_reason(self) -> None | SandboxFailureReason | Unset:
        """Why a ``failed`` sandbox failed."""
        return self.data.failure_reason

    @property
    def provider(self) -> None | SandboxProvider | Unset:
        """The provider that runs the sandbox, once one was chosen."""
        return self.data.provider

    @property
    def provider_sandbox_id(self) -> None | str | Unset:
        """The provider's own id for the sandbox."""
        return self.data.provider_sandbox_id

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
        """The CPU and memory of the sandbox."""
        return self.data.resources

    @property
    def labels(self) -> SandboxLabels | Unset:
        """Your key and value pairs."""
        return self.data.labels

    @property
    def ports(self) -> AsyncSandboxPorts:
        """The ports opened at create, and the calls on this sandbox's ports:
        ``get``, ``publish``, ``unpublish`` and ``list_for_exec``. It acts as
        the list of ports opened at create (``8000 in sandbox.ports``);
        ``sandbox.ports.opened`` is that list, or ``UNSET``."""
        return AsyncSandboxPorts(self._client, self.id, self.data.ports)

    @property
    def files(self) -> AsyncSandboxFiles:
        """The calls on this sandbox's files: ``read``, ``write``, ``list``,
        ``stat``, ``mkdir``, ``move``, ``copy``, ``delete``, ``watch`` and more."""
        return AsyncSandboxFiles(self._client, self.id)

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
        """When the sandbox started running."""
        return self.data.started_at

    @property
    def expires_at(self) -> datetime.datetime | None | Unset:
        """When ``timeout_seconds`` ends the sandbox."""
        return self.data.expires_at

    @property
    def terminated_at(self) -> datetime.datetime | None | Unset:
        """When the sandbox ended."""
        return self.data.terminated_at

    @property
    def cost(self) -> SandboxCost | Unset:
        """What the sandbox cost, once the provider has reported it."""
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
        """When the sandbox was paused, or None when it is not paused."""
        return self.data.paused_at

    @property
    def paused_delete_at(self) -> datetime.datetime | None | Unset:
        """When Meadow will delete this paused sandbox unless resumed first, or None."""
        return self.data.paused_delete_at

    @property
    def image(self) -> None | str | Unset:
        """The image the sandbox runs: the one the create named, or the
        provider's default image when it named none."""
        return self.data.image

    @property
    def gpu(self) -> SandboxGpu | None | Unset:
        """The GPU type and count, or None."""
        return self.data.gpu

    @property
    def os(self) -> None | str | Unset:
        """The operating system of the provider configuration that serves the sandbox."""
        return self.data.os

    @property
    def isolation(self) -> None | str | Unset:
        """The isolation of the provider configuration that serves the sandbox:
        ``container``, ``gvisor`` or ``vm``."""
        return self.data.isolation

    @property
    def region(self) -> None | str | Unset:
        """The provider's region."""
        return self.data.region

    @property
    def capabilities(self) -> list[str] | Unset:
        """The capabilities this sandbox can use, such as ``pause`` or ``snapshot``."""
        return self.data.capabilities

    @property
    def snapshot_id(self) -> None | str | Unset:
        """The snapshot the sandbox started from, or None."""
        return self.data.snapshot_id

    @property
    def volumes(self) -> list[VolumeMount] | Unset:
        """The volumes mounted at create."""
        return self.data.volumes

    @property
    def timeout_seconds(self) -> int | Unset:
        """The longest lifetime in seconds: what the create sent, or 3600. Left
        out on an always-on sandbox."""
        return self.data.timeout_seconds

    @property
    def idle_timeout_seconds(self) -> int | None | Unset:
        """Seconds with no call before the sandbox ends (or pauses, when
        always-on), or None when the create sent none."""
        return self.data.idle_timeout_seconds

    @property
    def network_usage(self) -> SandboxNetworkUsage | Unset:
        """The data the sandbox sent and received, and whether that was measured."""
        return self.data.network_usage

    @property
    def always_on(self) -> bool | Unset:
        """Whether the sandbox was created with ``capabilities=["always_on"]``: no end time."""
        return self.data.always_on

    @property
    def status_reason(self) -> SandboxStatusReason | None | Unset:
        """Why the sandbox is in its status, such as ``idle`` for a paused
        always-on sandbox, or None."""
        return self.data.status_reason

    @property
    def always_on_window(self) -> SandboxAlwaysOnWindow | None | Unset:
        """The current 24-hour spend window of an always-on sandbox, or None."""
        return self.data.always_on_window

    @property
    def billing(self) -> None | str | Unset:
        """How the sandbox is billed: ``direct``, by the provider on your key."""
        return self.data.billing

    @property
    def provider_secrets(self) -> SandboxProviderSecrets | None | Unset:
        """The provider secret names the create named, by provider. Names only."""
        return self.data.provider_secrets

    @property
    def bucket_mounts(self) -> list[BucketMount] | Unset:
        """The buckets mounted at create: names, paths and modes, never a credential."""
        return self.data.bucket_mounts

    @property
    def workload_identity(self) -> SandboxWorkloadIdentity | Unset:
        """The workload identity the create granted. Never a token or a claim."""
        return self.data.workload_identity

    @property
    def sidecars(self) -> AsyncSidecars:
        """The calls on this sandbox's sidecars: ``list``, ``start``, ``get``,
        ``terminate``, ``exec``, ``read_file`` and ``write_file``. What the
        sandbox declared at create is ``sandbox.sidecars.declared``."""
        return AsyncSidecars(self._client, self.id, self.data.sidecars)

    @property
    def mcp_servers(self) -> list[str] | Unset:
        """The names of the MCP servers the create configured."""
        return self.data.mcp_servers

    @property
    def persistent_storage(self) -> SandboxPersistentStorage | Unset:
        """The sandbox's persistent storage, when it has some."""
        return self.data.persistent_storage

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
    ) -> AsyncSandbox:
        """Read the sandbox again and update ``data``.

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
            ops.sandboxes_get(self.id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )
        return self

    async def wait_running(
        self,
        *,
        timeout: float = 300.0,
        interval: float = 1.0,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncSandbox:
        """Poll until the sandbox is running.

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
            SandboxFailedError: the sandbox is ``failed``. It carries the
                ``failure_reason``, the request id and the attempts.
            MeadowError: the sandbox ended as ``terminating`` or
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
                raise MeadowError(safe_text(f"the sandbox is {self.status}: {_failure(self.data)}"))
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
        check: bool = False,
        on_stdout: Callable[[str], Any] | None = None,
        on_stderr: Callable[[str], Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ExecResult:
        """Run a command and wait for it to end.

        It is not resent after a 5xx, a timeout or a lost connection, since a
        second send could run the command twice. A 429, a 503 the server
        marks safe, and a connection that never opened are still retried.

        With ``on_stdout`` or ``on_stderr``, the command runs as ``exec_stream``
        does: each callback gets the output as it comes, and the result holds
        all of it.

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
            check: True to raise ``CommandFailedError`` when the exit code is not 0.
            on_stdout: Called with each chunk of standard output as it comes.
                With ``AsyncMeadow`` it may be a coroutine function.
            on_stderr: Called with each chunk of standard error as it comes.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit. With ``on_stdout`` or ``on_stderr``, the
                longest the output may go quiet, as ``exec_stream``'s ``idle_timeout``.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            ``exit_code``, ``stdout``, ``stderr`` and ``timed_out``.

        Raises:
            CommandFailedError: ``check`` is True and the exit code is not 0.
                It has ``exit_code``, ``stdout`` and ``stderr``.
            ConflictError: the sandbox is not running.

        Example::

            result = await sandbox.exec(["python", "-c", "print(6 * 7)"])
            print(result.exit_code, result.stdout)
        """
        return await self._client.sandboxes.exec(
            self.id,
            command,
            cwd=cwd,
            env=env,
            user=user,
            timeout_seconds=timeout_seconds,
            check=check,
            on_stdout=on_stdout,
            on_stderr=on_stderr,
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
        tty: bool | None = None,
        cols: int | None = None,
        rows: int | None = None,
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
                it runs until it exits, is killed, or the sandbox ends.
            stdin: Keep the command's stdin open for ``write_stdin``.
            tty: Run the command in a terminal, so ``attach_exec`` can attach to
                it. Behind the ``sandbox-pty`` flag, which may be off for your account.
            cols: The terminal's width, with ``tty``.
            rows: The terminal's height, with ``tty``.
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
        return await self._client.sandboxes.exec_background(
            self.id,
            command,
            cwd=cwd,
            env=env,
            user=user,
            timeout_seconds=timeout_seconds,
            stdin=stdin,
            tty=tty,
            cols=cols,
            rows=rows,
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
        check: bool = False,
        on_stdout: Callable[[str], Any] | None = None,
        on_stderr: Callable[[str], Any] | None = None,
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
            check: True to raise ``CommandFailedError`` after the ``exit`` event
                when the exit code is not 0. The output is then kept in memory
                for the error.
            on_stdout: Called with each chunk of standard output, before its
                event is yielded. With ``AsyncMeadow`` it may be a coroutine function.
            on_stderr: Called with each chunk of standard error, before its
                event is yielded.
            max_retries: Retries for this call, in place of the client's.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Yields:
            ``stdout`` and ``stderr`` events, then one ``exit`` event with
            ``exit_code``.

        Raises:
            CommandFailedError: ``check`` is True and the exit code is not 0.
            ExecStreamError: the stream sent an ``error`` event, ended without an
                ``exit`` event, or sent a line or an event over its size limit.
            ExecStreamTimeoutError: the stream sent nothing for ``idle_timeout``
                seconds. The command may still be running.
            APITimeoutError: the response headers did not come within
                ``idle_timeout`` seconds.

        Example::

            async for event in sandbox.exec_stream("make test"):
                if event.event == "stdout":
                    print(event.data, end="")
        """
        return self._client.sandboxes.exec_stream(
            self.id,
            command,
            cwd=cwd,
            env=env,
            user=user,
            timeout_seconds=timeout_seconds,
            idle_timeout=idle_timeout,
            check=check,
            on_stdout=on_stdout,
            on_stderr=on_stderr,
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
        """Read a background command of this sandbox and its output.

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
        return await self._client.sandboxes.get_exec(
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
        check: bool = False,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Exec:
        """Wait for a background command of this sandbox to end, and return it
        with all of its output. See ``client.sandboxes.wait_exec``.

        Args:
            exec_id: The command id from ``exec_background``.
            timeout: The longest wait in seconds, every read included. None for
                no limit.
            check: True to raise ``CommandFailedError`` when the command ended
                with an exit code other than 0, or with none.
            max_retries: Retries for each read, in place of the client's.
            extra_headers: Headers for each read. They cannot set ``Authorization``.

        Returns:
            The command's final state, with ``stdout`` and ``stderr`` holding
            all of the output Meadow kept.

        Raises:
            CommandFailedError: ``check`` is True and the command did not exit with 0.
            MeadowError: the command was still running when ``timeout`` passed.
                It keeps running.

        Example::

            started = await sandbox.exec_background("make test", timeout_seconds=1800)
            done = await sandbox.wait_exec(started.id, timeout=1800)
            print(done.status, done.exit_code, done.stdout)
        """
        return await self._client.sandboxes.wait_exec(
            self.id, exec_id, timeout=timeout, check=check, max_retries=max_retries, extra_headers=extra_headers
        )

    async def kill_exec(
        self,
        exec_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Exec:
        """Stop a background command of this sandbox and the processes it left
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
        return await self._client.sandboxes.kill_exec(
            self.id, exec_id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def pause(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncSandbox:
        """Pause the sandbox and update ``data``. Its files stay; its processes
        end. Only a sandbox created with ``capabilities=["pause"]`` can pause.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            This handle, now ``paused``.

        Raises:
            BadRequestError: the sandbox cannot pause (code ``unsupported``).
            ConflictError: the sandbox is not running.
        """
        self.data = (
            await self._client.sandboxes.pause(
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
    ) -> AsyncSandbox:
        """Start a paused sandbox again and update ``data``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            This handle, now ``running``.

        Raises:
            ConflictError: the sandbox is not paused.
        """
        self.data = (
            await self._client.sandboxes.resume(
                self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
            )
        ).data
        return self

    async def snapshot(
        self,
        *,
        memory: bool | None = None,
        end_sandbox: bool | None = None,
        name: str | None = None,
        ttl_seconds: int | None = None,
        wait: bool = False,
        wait_timeout_seconds: int | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Snapshot:
        """Save this sandbox's files as a snapshot. See ``sandboxes.snapshot``.

        Args:
            memory: Also save memory and running processes (Modal and E2B).
            end_sandbox: End this sandbox once the snapshot is saved (needed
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
        return await self._client.sandboxes.snapshot(
            self.id,
            memory=memory,
            end_sandbox=end_sandbox,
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
        """A PNG of this sandbox's screen. See ``sandboxes.get_desktop_screen``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The PNG image's bytes.
        """
        return await self._client.sandboxes.get_desktop_screen(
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
        """A short-lived link to this sandbox's live desktop. See
        ``sandboxes.get_desktop_stream``.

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
            The link. Its ``url`` and ``websocket_url`` are credentials.
        """
        return await self._client.sandboxes.get_desktop_stream(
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
        """Send one click, drag, scroll, text or key press to this sandbox's
        desktop. See ``sandboxes.send_desktop_input``.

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
        await self._client.sandboxes.send_desktop_input(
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
        """Write a file into the sandbox. The same as ``files.upload``.

        Args:
            path: The absolute path in the sandbox. With ``archive="tar"``, the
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
        await self.files.upload(
            path, data, archive=archive, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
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
        """Read a file from the sandbox into memory. The same as ``files.download``.

        Args:
            path: The absolute path in the sandbox.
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
        return await self.files.download(
            path, archive=archive, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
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
        """Write a file from the sandbox to a binary file object, chunk by
        chunk. The same as ``files.download_to``.

        The file is never held in memory whole. A short write is retried with
        the rest of the chunk.

        Args:
            path: The absolute path in the sandbox.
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
                await sandbox.download_file_to("/work", out, archive="tar")
        """
        return await self.files.download_to(
            path, destination, archive=archive, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def delete(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete the sandbox. A sandbox that is already gone is not an error.

        When the provider is slow, Meadow finishes the teardown in the background
        and ``data`` is updated to the ``terminating`` sandbox.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        result = await self._client.sandboxes.delete(
            self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )
        if result is not None:
            self.data = result.data

    @property
    def code(self) -> AsyncSandboxCode:
        """Run code in the sandbox's kept interpreter: ``run``, ``run_stream``
        and the context calls."""
        return AsyncSandboxCode(self._client, self.id)

    @property
    def desktop(self) -> AsyncSandboxDesktop:
        """The desktop: ``get_info``, ``list_windows``, ``accessibility`` and ``recordings``."""
        return AsyncSandboxDesktop(self._client, self.id)

    @property
    def mounts(self) -> AsyncSandboxMounts:
        """Mounts made while the sandbox runs: ``add`` and ``remove``."""
        return AsyncSandboxMounts(self._client, self.id)

    @property
    def logs(self) -> AsyncSandboxLogs:
        """The provider's log of the sandbox: ``list``."""
        return AsyncSandboxLogs(self._client, self.id)

    @property
    def metrics(self) -> AsyncMetrics:
        """The sandbox's CPU, memory and disk use: ``get``."""
        return AsyncMetrics(self._client, self.id)

    async def recover(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncSandbox:
        """Ask the provider to recover the sandbox from an error state, and
        update ``data``. See ``sandboxes.recover``.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            This handle.
        """
        self.data = (
            await self._client.sandboxes.recover(
                self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
            )
        ).data
        return self

    async def fork(
        self,
        *,
        count: int = 1,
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
    ) -> list[AsyncSandbox]:
        """Copy this running sandbox into new sandboxes. See ``sandboxes.fork``.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            count: How many forks, from 1 to 20.
            name: The name of every fork.
            labels: Labels added to this sandbox's on every fork.
            volumes: Volumes to mount on every fork.
            resources: The size of every fork, in place of this sandbox's (Boat only).
            wait: Hold the call until every fork is ``running`` or ``failed``.
            wait_timeout_seconds: The longest the server holds a ``wait`` call
                (300 by default).
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the
                client makes one. With a session token none is made.
            timeout: Seconds for this call. Left out, the longest the server
                holds the call plus 30 seconds. None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            A handle for each fork, in order.
        """
        return await self._client.sandboxes.fork(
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

    async def attach_exec(
        self,
        exec_id: str,
        *,
        mode: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ExecAttach:
        """Get a ticket to attach to a command's terminal. See ``sandboxes.attach_exec``.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            exec_id: The id of a command started with ``tty=True``.
            mode: ``write`` (the server's default) to type and resize, or ``read`` to only watch.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``websocket_url`` and the single-use ``ticket``.
        """
        return await self._client.sandboxes.attach_exec(
            self.id, exec_id, mode=mode, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def create_mcp_token(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MCPGatewayToken:
        """The URL and token of the sandbox's MCP gateway. See ``sandboxes.create_mcp_token``.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``url``, ``token`` and ``mcp_servers``. The URL and token grant
            access: do not log them.
        """
        return await self._client.sandboxes.create_mcp_token(
            self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def reload_volumes(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Reload every mounted volume. See ``sandboxes.reload_volumes``.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            timeout: Seconds for this call (85 by default: the server holds it up to 55).
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        await self._client.sandboxes.reload_volumes(
            self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def create_ssh_access(
        self,
        *,
        ttl_seconds: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> SshAccess:
        """The SSH address and credential. See ``sandboxes.create_ssh_access``.

        Args:
            ttl_seconds: How long the credential lasts, from 60 to 86400. Behind
                the ``sandbox-ssh-providers`` flag, which may be off for your account.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The address and credential. Do not log it.
        """
        return await self._client.sandboxes.create_ssh_access(
            self.id, ttl_seconds=ttl_seconds, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def revoke_ssh_access(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Revoke every SSH credential of the sandbox. See ``sandboxes.revoke_ssh_access``.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        await self._client.sandboxes.revoke_ssh_access(
            self.id, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def __aenter__(self) -> AsyncSandbox:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, tb: TracebackType | None
    ) -> None:
        await self.delete()


def _sandbox_body(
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
    gpu: str | Mapping[str, Any] | None,
    isolation: str | None,
    os: str | None,
    volumes: Sequence[Mapping[str, Any]] | None,
    reservation: Mapping[str, Any] | None,
    private_network_id: str | None = None,
    egress_secrets: Sequence[str] | None = None,
    sidecars: Sequence[Mapping[str, Any]] | None = None,
    proxy_traffic_via_sidecar: Mapping[str, str] | None = None,
    snapshot_mounts: Sequence[Mapping[str, Any]] | None = None,
) -> dict[str, Any]:
    """The body of a sandbox create, and of a route preview, which takes the same."""
    # An empty map or list here is read by the server as left out, so it
    # is not sent. Fields where empty and left out differ (``build_on``,
    # ``project_ids``) are sent as written.
    return {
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
        "capabilities": list(capabilities) if capabilities else None,
        "snapshot_id": snapshot_id,
        "agent": agent,
        "agent_sign_in": agent_sign_in,
        "gpu": dict(gpu) if isinstance(gpu, Mapping) else gpu,
        "isolation": isolation,
        "os": os,
        "volumes": [dict(v) for v in volumes] if volumes else None,
        "reservation": dict(reservation) if reservation else None,
        "private_network_id": private_network_id,
        "egress_secrets": list(egress_secrets) if egress_secrets else None,
        "sidecars": [dict(s) for s in sidecars] if sidecars else None,
        "proxy_traffic_via_sidecar": _dict(proxy_traffic_via_sidecar),
        "snapshot_mounts": [dict(m) for m in snapshot_mounts] if snapshot_mounts else None,
    }


def _wait_ended(status: str) -> MeadowError:
    """The error for a sandbox that was not running when its wait ended."""
    return MeadowError(safe_text(f"the sandbox is still {status} after the wait ended"))


def _status(data: Any) -> str:
    """The sandbox status as a plain string, or ``""`` when it is missing."""
    status = getattr(data, "status", None)
    return getattr(status, "value", status) or ""


def _failure(data: Any) -> str:
    """The sandbox's ``failure_reason`` as text, for an error message."""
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
) -> SandboxFailedError:
    """The ``SandboxFailedError`` for a ``failed`` sandbox model. Its text and
    fields redact the client's credential and ``sent``, the values the create
    sent, since a provider can echo an env value or a registry password."""
    reason = getattr(data, "failure_reason", None)
    attempts = getattr(data, "attempts", None)
    return sandbox_failed(
        sandbox_id=getattr(data, "id", None),
        code=getattr(reason, "value", reason),
        request_id=request_id or getattr(data, "_request_id", None),
        attempts=[a.to_dict() for a in attempts] if isinstance(attempts, list) else [],
        started_sandbox_ids=started,
        failed_count=failed_count,
        secret=(client._key.value, *sent),
    )


def _check_batch(client: AsyncMeadow, batch: Any, sent: tuple[str, ...]) -> list[Any]:
    """The sandboxes of a batch answer, in ``index`` order, or the
    ``SandboxFailedError`` for its first failed copy when any copy failed or
    was not created. The error lists the copies that did start."""
    items = sorted(batch.data, key=lambda item: item.index)
    request_id = getattr(batch, "_request_id", None)
    started: list[str] = []
    failed: list[Any] = []
    sandboxes: list[Any] = []
    for item in items:
        sandbox = item.sandbox if not isinstance(item.sandbox, Unset) else None
        if sandbox is not None and _status(sandbox) != "failed":
            sandbox._request_id = request_id
            started.append(sandbox.id)
            sandboxes.append(sandbox)
        else:
            failed.append(item)
    if not failed:
        return sandboxes
    first = failed[0]
    sandbox = first.sandbox if not isinstance(first.sandbox, Unset) else None
    if sandbox is not None:
        raise _failed_error(
            client, sandbox, sent=sent, request_id=request_id, started=started, failed_count=len(failed)
        )
    error = first.error if not isinstance(first.error, Unset) else None
    raise sandbox_failed(
        sandbox_id=None,
        code=getattr(error, "code", None),
        request_id=request_id,
        attempts=[],
        error_message=getattr(error, "message", None),
        started_sandbox_ids=started,
        failed_count=len(failed),
        secret=(client._key.value, *sent),
    )


async def _call_back(callback: Callable[[str], Any], text: str) -> None:
    """Pass ``text`` to an output callback. With ``AsyncMeadow`` a callback
    may also be a coroutine function; its result is awaited."""
    result = callback(text)
    if inspect.isawaitable(result):
        _ = await result


class AsyncSandboxFiles:
    """The files of one sandbox: ``sandbox.files``, or
    ``client.sandboxes.files(sandbox_id)`` when you hold only the id.

    ``read``, ``write``, ``upload``, ``download`` and ``download_to`` work on
    every provider. The other calls are off by default behind feature flags
    (``sandbox-file-ops``, ``sandbox-file-ops-extras``, ``sandbox-file-extras``,
    ``sandbox-signed-file-urls`` and ``sandbox-file-watch``): while one is off
    for your account, its calls raise ``FeatureDisabledError`` with the flag
    in ``err.feature``. A provider that cannot do one raises
    ``BadRequestError`` with code ``unsupported``.

    Example::

        await sandbox.files.write("/tmp/project/notes.txt", "hello")
        print((await sandbox.files.read("/tmp/project/notes.txt")).decode())
        for entry in (await sandbox.files.list("/tmp/project")).data:
            print(entry.name, entry.type_, entry.size)
    """

    def __init__(self, client: AsyncMeadow, sandbox_id: str) -> None:
        self._client = client
        self.sandbox_id = sandbox_id

    def __repr__(self) -> str:
        return f"AsyncSandboxFiles(sandbox_id={self.sandbox_id!r})"

    async def read(
        self,
        path: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> bytes:
        """Read a file into memory.

        Args:
            path: The absolute path in the sandbox.
            timeout: Seconds for this call (600 by default for a file transfer).
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The file's bytes.

        Raises:
            ResponseTooLargeError: the file is larger than the client's
                ``max_download_bytes``. Use ``download_to`` for a large file.
        """
        return await self.download(path, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers)

    async def read_text(
        self,
        path: str,
        *,
        encoding: str = "utf-8",
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> str:
        """Read a text file.

        Args:
            path: The absolute path in the sandbox.
            encoding: The file's text encoding.
            timeout: Seconds for this call (600 by default for a file transfer).
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The file's text.
        """
        data = await self.download(path, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers)
        return data.decode(encoding)

    async def write(
        self,
        path: str,
        data: bytes | str | Any,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Write a file, replacing one that is there.

        Args:
            path: The absolute path in the sandbox.
            data: The content: bytes, text (sent as UTF-8) or a binary file object.
                It is read whole before the call is sent.
            timeout: Seconds for this call (600 by default for a file transfer).
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Raises:
            MeadowError: ``data`` could not be read. The cause is on ``raw_error``.
        """
        await self.upload(path, data, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers)

    async def upload(
        self,
        path: str,
        data: bytes | str | Any,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Write a file, or unpack a tar stream into a directory.

        Args:
            path: The absolute path in the sandbox. With ``archive="tar"``, the
                directory to unpack into.
            data: The content: bytes, text (sent as UTF-8) or a binary file object.
                It is read whole before the call is sent.
            archive: ``"tar"`` to send a tar stream that is unpacked into ``path``.
            timeout: Seconds for this call (600 by default for a file transfer).
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Raises:
            MeadowError: ``data`` could not be read. The cause is on ``raw_error``.
        """
        call = ops.sandboxes_upload_file(self.sandbox_id, path=path, data=data, archive=archive, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def download(
        self,
        path: str,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> bytes:
        """Read a file, or a directory as a tar stream, into memory.

        Args:
            path: The absolute path in the sandbox.
            archive: ``"tar"`` to read the directory ``path`` as a tar stream.
            timeout: Seconds for this call (600 by default for a file transfer).
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The bytes.

        Raises:
            ResponseTooLargeError: the answer is larger than the client's
                ``max_download_bytes``. Use ``download_to`` for a large file.
        """
        call = ops.sandboxes_download_file(self.sandbox_id, path=path, archive=archive, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def download_to(
        self,
        path: str,
        destination: Any,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> int:
        """Write a file, or a directory as a tar stream, to a binary file
        object, chunk by chunk.

        The file is never held in memory whole. A short write is retried with
        the rest of the chunk.

        Args:
            path: The absolute path in the sandbox.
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
        """
        call = ops.sandboxes_download_file(self.sandbox_id, path=path, archive=archive, timeout=timeout, stream=True)
        response = await self._client._send(call, max_retries=max_retries, extra_headers=extra_headers)
        written = 0
        try:
            async for chunk in _body_chunks(response, limit=self._client.max_download_bytes, deadline=None):
                _write_all(destination, chunk)
                written += len(chunk)
        finally:
            await _close_quietly(response)
        return written

    async def list(
        self,
        path: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[FileEntry]:
        """List a directory. Behind the ``sandbox-file-ops`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The directory's absolute path.
            limit: The most entries on a page (100 by default, at most 1000).
            cursor: The ``next_cursor`` of the page before.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            A page of ``meadow.types.FileEntry``. Iterating over it fetches
            the next pages.
        """

        async def fetch(next_cursor: str) -> AsyncCursorPage[FileEntry]:
            return await self.list(
                path,
                limit=limit,
                cursor=next_cursor,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )

        call = ops.files_list(self.sandbox_id, path=path, limit=limit, cursor=cursor, timeout=timeout)
        result = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        return _page(result, fetch, _unchanged)

    async def stat(
        self,
        path: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileEntry:
        """Describe one path: its type, size, mode, modification time and link
        target. Behind the ``sandbox-file-ops`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The absolute path in the sandbox.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The entry.

        Raises:
            NotFoundError: nothing is at ``path``.
        """
        call = ops.files_stat(self.sandbox_id, path=path, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def exists(
        self,
        path: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> bool:
        """Whether something is at ``path``: ``stat``, with a 404 as False.
        Behind the ``sandbox-file-ops`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The absolute path in the sandbox.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            True when the path exists.
        """
        try:
            await self.stat(path, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers)
        except NotFoundError:
            return False
        return True

    async def mkdir(
        self,
        path: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Make a directory, and its parents. Behind the ``sandbox-file-ops`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The directory's absolute path.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.files_mkdir(self.sandbox_id, path=path, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def move(
        self,
        path: str,
        to: str,
        *,
        overwrite: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Move or rename a path. Behind the ``sandbox-file-ops`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The absolute path to move.
            to: The absolute path to move it to.
            overwrite: True to replace what is at ``to``. Left out, the server's
                default, which refuses.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.files_move(self.sandbox_id, path=path, to=to, overwrite=overwrite, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def copy(
        self,
        path: str,
        to: str,
        *,
        overwrite: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Copy a file or a directory inside the sandbox. Behind the
        ``sandbox-file-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The absolute path to copy.
            to: The absolute path of the copy.
            overwrite: True to replace what is at ``to``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        body = {"path": path, "to": to, "overwrite": overwrite}
        call = ops.files_copy(self.sandbox_id, body=body, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete(
        self,
        path: str,
        *,
        recursive: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete a file, a link or a directory. Behind the ``sandbox-file-ops`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The absolute path to delete.
            recursive: True to delete a directory that is not empty.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.files_delete(self.sandbox_id, path=path, recursive=recursive, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def chmod(
        self,
        path: str,
        mode: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Change a path's permission bits. Behind the ``sandbox-file-ops-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The absolute path.
            mode: The octal mode as a string, such as ``"0755"``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.files_chmod(self.sandbox_id, path=path, mode=mode, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def set_permissions(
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
        """Set a path's mode, owner or group. Behind the ``sandbox-file-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The absolute path.
            mode: The octal mode as a string, such as ``"0644"``.
            owner: The user name or uid to own it.
            group: The group name or gid.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        body = {"path": path, "mode": mode, "owner": owner, "group": group}
        call = ops.files_set_permissions(self.sandbox_id, body=body, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def symlink(
        self,
        path: str,
        target: str,
        *,
        overwrite: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Make a symbolic link at ``path`` that points to ``target``. Behind
        the ``sandbox-file-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The absolute path of the new link.
            target: What the link points to.
            overwrite: True to replace what is at ``path``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        body = {"path": path, "target": target, "overwrite": overwrite}
        call = ops.files_symlink(self.sandbox_id, body=body, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def search(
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
        """Find files and directories by name under ``path``. Behind the
        ``sandbox-file-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The directory to search.
            pattern: A glob for the name, such as ``"*.py"``.
            type: ``file`` or ``directory`` to keep one kind.
            exclude_dirs: Directory names to skip, such as ``["node_modules"]``.
            exclude_hidden: True to skip names that start with a dot.
            fuzzy: True to match ``pattern`` loosely.
            limit: The most matches.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The matches.
        """
        body = {
            "path": path,
            "pattern": pattern,
            "type": type,
            "exclude_dirs": list(exclude_dirs) if exclude_dirs is not None else None,
            "exclude_hidden": exclude_hidden,
            "fuzzy": fuzzy,
            "limit": limit,
        }
        call = ops.files_search(self.sandbox_id, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def search_contents(
        self,
        path: str,
        query: str,
        *,
        limit: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileContentSearchResult:
        """Find the files under ``path`` that contain ``query``. Behind the
        ``sandbox-file-ops-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The directory to search.
            query: The literal text to look for.
            limit: The most files to return (100 by default).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The files that matched.
        """
        call = ops.files_search_contents(self.sandbox_id, path=path, query=query, limit=limit, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def find(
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
        """Find the lines that hold ``query`` in the files under ``path``.
        Behind the ``sandbox-file-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The directory to search.
            query: The text to look for.
            case_sensitive: False to ignore case.
            file_pattern: A glob for the file names to read, such as ``"*.py"``.
            exclude_dirs: Directory names to skip.
            context_lines: Lines to return around each match.
            limit: The most matches.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The matches, with their file, line and text.
        """
        body = {
            "path": path,
            "query": query,
            "case_sensitive": case_sensitive,
            "file_pattern": file_pattern,
            "exclude_dirs": list(exclude_dirs) if exclude_dirs is not None else None,
            "context_lines": context_lines,
            "limit": limit,
        }
        call = ops.files_find(self.sandbox_id, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def replace(
        self,
        files: Sequence[str],
        pattern: str,
        new_value: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileReplaceResult:
        """Replace literal text in each of ``files``. Behind the
        ``sandbox-file-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            files: The absolute paths of the files to change.
            pattern: The literal text to replace.
            new_value: The text to put in its place.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            What changed in each file.
        """
        body = {"files": list(files), "pattern": pattern, "new_value": new_value}
        call = ops.files_replace(self.sandbox_id, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def read_many(
        self,
        paths: Sequence[str],
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileBulkReadResponse:
        """Read many files in one call. Behind the ``sandbox-file-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            paths: The absolute paths to read.
            timeout: Seconds for this call (600 by default for a file transfer).
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            One entry per path in ``data``, with ``content`` (UTF-8 text) or
            ``content_base64``, or ``error`` for a path that could not be read.
        """
        call = ops.files_read_many(self.sandbox_id, paths=paths, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def write_many(
        self,
        files: Mapping[str, bytes | str | Any],
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileBulkWriteResponse:
        """Write many files in one call. Behind the ``sandbox-file-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            files: Each absolute path and its content. Text is sent as is;
                bytes or a binary file object are sent base64-encoded. At most
                100 files.
            timeout: Seconds for this call (600 by default for a file transfer).
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            One outcome per file in ``data``, with ``bytes`` written, or ``error``.

        Raises:
            MeadowError: a file object could not be read. The cause is on ``raw_error``.
        """
        call = ops.files_write_many(self.sandbox_id, files=files, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def sign_link(
        self,
        path: str,
        operation: str,
        *,
        max_bytes: int | None = None,
        ttl_seconds: int | None = None,
        direct: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileLink:
        """Get a single-use link to read or write one file, for a caller that
        holds no Meadow key. Behind the ``sandbox-signed-file-urls`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.
        Anyone who holds the link can use it until it expires: do not log it.

        Args:
            path: The file's absolute path.
            operation: ``read`` or ``write``.
            max_bytes: For ``write``, the largest body the link takes.
            ttl_seconds: How long the link lives.
            direct: True to ask for a link straight to the provider, when it
                can give one.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The link: ``method``, ``url``, and with ``mode`` ``proxy`` the
            ``ticket`` to send in the ``header`` it names.
        """
        body = {
            "path": path,
            "operation": operation,
            "max_bytes": max_bytes,
            "ttl_seconds": ttl_seconds,
            "direct": direct,
        }
        call = ops.files_sign_link(self.sandbox_id, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def revoke_links(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> FileLinkRevocation:
        """Revoke every signed file link of the sandbox. No feature flag turns
        this off, so links can be revoked after a leak.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            How many links were revoked.
        """
        call = ops.files_revoke_links(self.sandbox_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def watch(
        self,
        path: str,
        *,
        idle_timeout_seconds: int | None = None,
        idle_timeout: float | None = ops.STREAM_IDLE_TIMEOUT,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncIterator[FileWatchEvent]:
        """Watch one directory, and yield a change as each is seen. Behind the
        ``sandbox-file-watch`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.
        Meadow reads the directory every 2 seconds; subdirectories are not
        watched. The watch ends with an ``end`` event (``reason`` says why),
        and the iterator ends after it. Closing the iterator early closes the
        connection.

        Args:
            path: The directory's absolute path.
            idle_timeout_seconds: End the watch after this many seconds with no
                change (300 by default, on the server).
            idle_timeout: Seconds the stream may send no bytes (a keepalive
                counts) before ``ExecStreamTimeoutError``. None for no limit.
            max_retries: Retries for this call, in place of the client's.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Yields:
            A ``ready`` event, then ``created``, ``modified`` and ``deleted``
            events with the ``entry``, then an ``end`` event.

        Raises:
            ExecStreamError: the stream sent an ``error`` event, such as when
                the directory was deleted, or a line or an event over its size limit.
            ExecStreamTimeoutError: the stream sent nothing for ``idle_timeout`` seconds.

        Example::

            async for change in sandbox.files.watch("/tmp/project"):
                if change.entry is not None:
                    print(change.event, change.entry.path)
        """
        idle = None if idle_timeout is None else ops.check_seconds(idle_timeout, "idle_timeout")
        call = ops.files_watch(self.sandbox_id, path=path, idle_timeout_seconds=idle_timeout_seconds, read_timeout=idle)
        response = await self._client._send(call, max_retries=max_retries, extra_headers=extra_headers)
        parser = ExecStreamParser(WATCH_EVENTS)
        secret = (self._client._key.value, *ops.request_values(call))
        try:
            async for chunk in _body_chunks(response, limit=None, deadline=None):
                for event in parser.feed(chunk):
                    if event.event == "error":
                        raise stream_error(event, secret)
                    yield FileWatchEvent(event=event.event, data=event.data)
            for event in parser.finish():
                if event.event == "error":
                    raise stream_error(event, secret)
                yield FileWatchEvent(event=event.event, data=event.data)
        except StreamTooLarge as err:
            raise ExecStreamError(err.safe_message) from None
        except APITimeoutError:
            raise ExecStreamTimeoutError(idle_timeout=cast(float, idle)) from None
        finally:
            await _close_quietly(response)


class AsyncSandboxPorts:
    """The ports of one sandbox: ``sandbox.ports``, or
    ``client.sandboxes.ports(sandbox_id)`` when you hold only the id.

    It is also the list of ports opened at create, as ``sandbox.ports`` was
    before: it iterates, indexes, has a length and compares equal to a list
    of ints. ``opened`` is that list, or ``UNSET`` when the API left it out.

    Example::

        access = await sandbox.ports.get(8000)
        print(access.url)
        if 8000 in sandbox.ports:
            print("8000 was opened at create")
    """

    def __init__(self, client: AsyncMeadow, sandbox_id: str, opened: list[int] | Unset = UNSET) -> None:
        self._client = client
        self.sandbox_id = sandbox_id
        self.opened = opened

    def _list(self) -> list[int]:
        return [] if isinstance(self.opened, Unset) else list(self.opened)

    def __iter__(self) -> _Iterator[int]:
        return iter(self._list())

    def __len__(self) -> int:
        return len(self._list())

    def __getitem__(self, index: int) -> int:
        return self._list()[index]

    def __contains__(self, port: object) -> bool:
        return port in self._list()

    def __eq__(self, other: object) -> bool:
        if isinstance(other, AsyncSandboxPorts):
            return self.sandbox_id == other.sandbox_id and self._list() == other._list()
        if isinstance(other, list | tuple):
            return self._list() == list(other)
        return NotImplemented

    __hash__ = None  # type: ignore[assignment]

    def __repr__(self) -> str:
        return f"AsyncSandboxPorts(sandbox_id={self.sandbox_id!r}, opened={self._list()!r})"

    async def get(
        self,
        port: int,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> PortAccess:
        """Get the address of a port: ``client.sandboxes.get_port_access``.

        Args:
            port: The port, from 1 to 65535.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``url``, and the ``headers`` to send with each request to it. The
            URL and headers grant access: do not log them.
        """
        call = ops.sandboxes_get_port_access(self.sandbox_id, port, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def publish(
        self,
        port: int,
        *,
        ttl_seconds: int | None = None,
        cors_origins: Sequence[str] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> PortAccess:
        """Make a port public: anyone with its URL can reach it, with no
        headers. Behind the ``sandbox-public-ports`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            port: The port, from 1 to 65535.
            ttl_seconds: Make it private again after this many seconds.
            cors_origins: The origins a browser may call it from.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The port's public ``url`` and ``expires_at``.
        """
        call = ops.ports_publish(
            self.sandbox_id, port, ttl_seconds=ttl_seconds, cors_origins=cors_origins, timeout=timeout
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def unpublish(
        self,
        port: int,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Make a public port private again. No feature flag turns this off.

        Args:
            port: The port, from 1 to 65535.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.ports_unpublish(self.sandbox_id, port, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list_for_exec(
        self,
        exec_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ExecPortList:
        """List the ports a background command is listening on.

        Args:
            exec_id: The command id from ``exec_background``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The command's ``pid`` and its ``ports``.
        """
        call = ops.ports_list_for_exec(self.sandbox_id, exec_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


async def _download_to(
    client: AsyncMeadow,
    call: Call[Any],
    destination: Any,
    max_retries: int | None,
    extra_headers: Mapping[str, str] | None,
) -> int:
    """Send a download ``call`` and write its body to ``destination`` chunk
    by chunk, bounded by the client's ``max_download_bytes``. Returns the
    number of bytes written."""
    response = await client._send(call, max_retries=max_retries, extra_headers=extra_headers)
    written = 0
    try:
        async for chunk in _body_chunks(response, limit=client.max_download_bytes, deadline=None):
            _write_all(destination, chunk)
            written += len(chunk)
    finally:
        await _close_quietly(response)
    return written


class _AsyncSandboxGroup:
    """The base of a group of calls on one sandbox: it holds the client and the sandbox id."""

    def __init__(self, client: AsyncMeadow, sandbox_id: str) -> None:
        self._client = client
        self.sandbox_id = sandbox_id

    def __repr__(self) -> str:
        return f"{type(self).__name__}(sandbox_id={self.sandbox_id!r})"


class AsyncSandboxCode(_AsyncSandboxGroup):
    """Run code in a sandbox's kept interpreter: ``sandbox.code``, or
    ``client.sandboxes.code(sandbox_id)`` when you hold only the id.

    The sandbox must be created with ``capabilities=["code_interpreter"]``
    (E2B and Daytona). ``run`` is behind the ``sandbox-code-interpreter``
    flag; ``run_stream`` and the context calls are also behind
    ``sandbox-code-extras``. A flag may be off for your account: then the
    call raises ``FeatureDisabledError``.

    Example::

        result = await sandbox.code.run("x = 41; x + 1")
        print(result.results[0].text)
    """

    async def run(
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
        """Run code and wait for it to end. Variables and imports stay for the
        next call in the same context. Behind the ``sandbox-code-interpreter`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.
        Code that raises still returns, with ``error`` set.

        Args:
            code: The code to run, at most 262144 bytes.
            language: ``python``, ``javascript``, ``typescript``, ``r``,
                ``java`` or ``bash``. Daytona runs the first three.
            context_id: A context an earlier call made with ``new_context``.
            new_context: Make a new context, run the code in it, and return its ``context_id``.
            cwd: The working directory of a new context (``sandbox-code-extras`` flag).
            timeout_seconds: How long the code may run, from 1 to 600 (60 by default).
            timeout: Seconds for this call. Left out, the longest the server
                holds the call plus 30 seconds. None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``stdout``, ``stderr``, ``results``, ``error``, ``truncated`` and
            ``context_id``. Their reprs hide the output.
        """
        body = _code_body(code, language, context_id, new_context, cwd, timeout_seconds)
        call = ops.code_run(self.sandbox_id, body=body, timeout=timeout)
        result = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        return cast(CodeRunResult, result)

    async def run_stream(
        self,
        code: str,
        *,
        language: str = "python",
        context_id: str | None = None,
        new_context: bool | None = None,
        cwd: str | None = None,
        timeout_seconds: int | None = None,
        idle_timeout: float | None | NotGiven = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncIterator[CodeRunEvent]:
        """Run code and yield its output as it is printed. Behind the
        ``sandbox-code-interpreter`` and ``sandbox-code-extras`` flags.

        This may be off for your account: then it raises ``FeatureDisabledError``.
        Nothing is sent until the first event is read. Closing the
        iterator early closes the connection.

        Args:
            code: The code to run, at most 262144 bytes.
            language: ``python``, ``javascript``, ``typescript``, ``r``,
                ``java`` or ``bash``.
            context_id: A context an earlier call made with ``new_context``.
            new_context: Make a new context and run the code in it.
            cwd: The working directory of a new context.
            timeout_seconds: How long the code may run, from 1 to 600 (60 by default).
            idle_timeout: Seconds the stream may send no bytes before
                ``ExecStreamTimeoutError``. Left out, 120 seconds, or
                ``timeout_seconds`` plus 30 when that is longer. None for no limit.
            max_retries: Retries for this call, in place of the client's.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Yields:
            ``stdout``, ``stderr``, ``result`` and ``error`` events, then ``done``.

        Raises:
            ExecStreamError: a line or an event over its size limit.
            ExecStreamTimeoutError: the stream sent nothing for ``idle_timeout`` seconds.

        Example::

            async for event in sandbox.code.run_stream("print('hi')"):
                if event.text is not None:
                    print(event.text, end="")
        """
        idle = ops.stream_idle_timeout(idle_timeout, timeout_seconds)
        body = _code_body(code, language, context_id, new_context, cwd, timeout_seconds)
        call = ops.code_run(self.sandbox_id, body=body, timeout=None, stream=True, read_timeout=idle)
        response = await self._client._send(call, max_retries=max_retries, extra_headers=extra_headers)
        parser = ExecStreamParser(CODE_EVENTS)
        try:
            async for chunk in _body_chunks(response, limit=None, deadline=None):
                for event in parser.feed(chunk):
                    yield CodeRunEvent(event=event.event, data=event.data)
            for event in parser.finish():
                yield CodeRunEvent(event=event.event, data=event.data)
        except StreamTooLarge as err:
            raise ExecStreamError(err.safe_message) from None
        except APITimeoutError:
            raise ExecStreamTimeoutError(idle_timeout=cast(float, idle)) from None
        finally:
            await _close_quietly(response)

    async def list_contexts(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> CodeContextList:
        """List the interpreter's contexts. Behind the ``sandbox-code-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``contexts``, each with its ``id``, ``language`` and ``cwd``.
        """
        call = ops.code_list_contexts(self.sandbox_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete_context(
        self,
        context_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete a context and stop its kernel. Behind the ``sandbox-code-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            context_id: The context id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.code_delete_context(self.sandbox_id, context_id, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def restart_context(
        self,
        context_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Clear a context's state and start a fresh kernel under the same id
        (E2B and Blaxel). Behind the ``sandbox-code-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            context_id: The context id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.code_restart_context(self.sandbox_id, context_id, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


def _code_body(
    code: str,
    language: str,
    context_id: str | None,
    new_context: bool | None,
    cwd: str | None,
    timeout_seconds: int | None,
) -> dict[str, Any]:
    return {
        "language": language,
        "code": code,
        "context_id": context_id,
        "new_context": new_context,
        "cwd": cwd,
        "timeout_seconds": timeout_seconds,
    }


class AsyncSandboxDesktop(_AsyncSandboxGroup):
    """A sandbox's desktop: ``sandbox.desktop``, or
    ``client.sandboxes.desktop(sandbox_id)`` when you hold only the id.

    ``get_info`` and ``list_windows`` are behind the ``desktop-extras`` flag.
    ``accessibility`` reads and drives the UI tree, and ``recordings``
    records the screen. A flag may be off for your account: then the call
    raises ``FeatureDisabledError``. The screen, input and live stream
    calls stay on the sandbox: ``get_desktop_screen`` and the like.

    Example::

        info = await sandbox.desktop.get_info()
        print(info.displays[0].width)
    """

    @property
    def accessibility(self) -> AsyncDesktopAccessibility:
        """The desktop's accessibility tree: ``get_tree``, ``find`` and ``run_action``."""
        return AsyncDesktopAccessibility(self._client, self.sandbox_id)

    @property
    def recordings(self) -> AsyncDesktopRecordings:
        """The desktop's screen recordings: ``list``, ``start``, ``stop``,
        ``delete``, ``download`` and ``download_to``."""
        return AsyncDesktopRecordings(self._client, self.sandbox_id)

    async def get_info(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> DesktopInfo:
        """The desktop's displays and where the cursor is. Behind the ``desktop-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``displays`` and ``cursor``.
        """
        call = ops.desktop_get_info(self.sandbox_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list_windows(
        self,
        *,
        application: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> DesktopWindowList:
        """List the open windows. Behind the ``desktop-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            application: Only windows of this application class (E2B) or
                with this text in the title (Daytona).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``windows``, each with its ``id``, ``title`` and place on screen.
        """
        call = ops.desktop_list_windows(self.sandbox_id, application=application, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncDesktopAccessibility(_AsyncSandboxGroup):
    """A desktop's accessibility tree: ``sandbox.desktop.accessibility``.
    Daytona Linux and macOS; E2B raises ``BadRequestError`` (``unsupported``).

    Every call is behind the ``desktop-extras`` flag, which may be off for
    your account: then it raises ``FeatureDisabledError``. A node's
    ``value`` can be a field's text, so its repr hides it.

    Example::

        found = await sandbox.desktop.accessibility.find(role="push button", name="OK")
        await sandbox.desktop.accessibility.run_action(found.nodes[0].id, "invoke")
    """

    async def get_tree(
        self,
        *,
        scope: str | None = None,
        pid: int | None = None,
        max_depth: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> DesktopA11YTree:
        """Read the UI accessibility tree. Behind the ``desktop-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            scope: ``focused`` (the server's default), ``pid`` or ``all``.
            pid: The process, with ``scope="pid"``.
            max_depth: How deep to read: -1 for no limit, 0 for the root only.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The tree of nodes.
        """
        call = ops.a11y_get_tree(self.sandbox_id, scope=scope, pid=pid, max_depth=max_depth, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def find(
        self,
        *,
        scope: str | None = None,
        pid: int | None = None,
        role: str | None = None,
        name: str | None = None,
        name_match: str | None = None,
        states: Sequence[str] | None = None,
        limit: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> DesktopA11YFindResult:
        """Find the nodes that match a role, a name and states. Behind the
        ``desktop-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            scope: ``focused``, ``pid`` or ``all``.
            pid: The process, with ``scope="pid"``.
            role: The node role, such as ``push button``.
            name: The node name.
            name_match: How ``name`` matches: ``exact``, ``substring`` or ``regex``.
            states: States every match has, such as ``["enabled"]``.
            limit: The most nodes to return.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The matching nodes.
        """
        body = {
            "scope": scope,
            "pid": pid,
            "role": role,
            "name": name,
            "name_match": name_match,
            "states": list(states) if states is not None else None,
            "limit": limit,
        }
        call = ops.a11y_find(self.sandbox_id, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def run_action(
        self,
        node_id: str,
        type: str,
        *,
        action: str | None = None,
        value: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Focus, invoke or set the value of a node. Behind the ``desktop-extras`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            node_id: The node ``id`` from ``get_tree`` or ``find``.
            type: ``focus``, ``invoke`` or ``set_value``.
            action: The node's action to invoke, when it has more than one.
            value: The text for ``set_value``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        body = {"id": node_id, "type": type, "action": action, "value": value}
        call = ops.a11y_run_action(self.sandbox_id, body=body, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncDesktopRecordings(_AsyncSandboxGroup):
    """A desktop's screen recordings: ``sandbox.desktop.recordings``. Only
    Daytona Linux records. The file stays in the sandbox until it is
    deleted or the sandbox ends.

    Every call is behind the ``desktop-recordings`` flag, which may be off
    for your account: then it raises ``FeatureDisabledError``. Under zero
    data retention every call raises ``UnprocessableEntityError``
    (``zdr_recording_refused``).

    Example::

        recording = await sandbox.desktop.recordings.start(label="demo")
        await sandbox.desktop.recordings.stop(recording.id)
        with open("demo.mp4", "wb") as out:
            await sandbox.desktop.recordings.download_to(recording.id, out)
    """

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[DesktopRecording]:
        """List the recordings, running and finished. Behind the ``desktop-recordings`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            One page with every recording.
        """
        call = ops.recordings_list(self.sandbox_id, timeout=timeout)
        result = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        return _page(result, None, _unchanged)

    async def start(
        self,
        *,
        label: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> DesktopRecording:
        """Start a screen recording, and the display when it is not running.
        Behind the ``desktop-recordings`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            label: A name for the file: at most 64 letters, digits, ``-``, ``_`` and ``.``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The recording, ``recording``.
        """
        call = ops.recordings_start(self.sandbox_id, label=label, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def stop(
        self,
        recording_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> DesktopRecording:
        """Stop a recording. Behind the ``desktop-recordings`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            recording_id: The recording id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The stopped recording, with its ``duration_seconds`` and ``size_bytes``.
        """
        call = ops.recordings_stop(self.sandbox_id, recording_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete(
        self,
        recording_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete a recording's file. Behind the ``desktop-recordings`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            recording_id: The recording id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.recordings_delete(self.sandbox_id, recording_id, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def download(
        self,
        recording_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> bytes:
        """Read a stopped recording's video into memory. Behind the
        ``desktop-recordings`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            recording_id: The recording id.
            timeout: Seconds for this call (600 by default for a file transfer).
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The MP4 video's bytes.

        Raises:
            ResponseTooLargeError: the video is larger than the client's
                ``max_download_bytes``. Use ``download_to``.
        """
        call = ops.recordings_download(self.sandbox_id, recording_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def download_to(
        self,
        recording_id: str,
        destination: Any,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> int:
        """Write a stopped recording's video to a binary file object, chunk
        by chunk. Behind the ``desktop-recordings`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            recording_id: The recording id.
            destination: A binary file object with ``write``, such as ``open(name, "wb")``.
            timeout: Seconds for the connection and each read, in place of the
                client's ``timeout``. It does not bound the whole download.
            max_retries: Retries for this call, in place of the client's.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The number of bytes written.

        Raises:
            ResponseTooLargeError: the video is larger than ``max_download_bytes``.
                What was read so far has been written.
            MeadowError: ``destination`` raised, or took no bytes.
        """
        call = ops.recordings_download(self.sandbox_id, recording_id, timeout=timeout, stream=True)
        return await _download_to(self._client, call, destination, max_retries, extra_headers)


class AsyncSidecars(_AsyncSandboxGroup):
    """The sidecars a sandbox declared at create (Modal):
    ``sandbox.sidecars``, or ``client.sandboxes.sidecars(sandbox_id)`` when
    you hold only the id.

    ``declared`` is what the sandbox declared at create (``sidecars`` and
    ``proxy_traffic_via_sidecar``), or ``UNSET``. Every call is behind the
    ``modal-sidecars`` flag, which may be off for your account: then it
    raises ``FeatureDisabledError``.

    Example::

        result = await sandbox.sidecars.exec("relay", ["cat", "/etc/hostname"])
        print(result.exit_code)
    """

    def __init__(self, client: AsyncMeadow, sandbox_id: str, declared: SandboxSidecars | Unset = UNSET) -> None:
        super().__init__(client, sandbox_id)
        self.declared = declared

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> SandboxSidecarList:
        """List the declared sidecars with their state. Behind the ``modal-sidecars`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``data``, each sidecar and its ``state``, and ``relay``.

        Raises:
            NotFoundError: the sandbox has no sidecars.
        """
        call = ops.sidecars_list(self.sandbox_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def start(
        self,
        name: str,
        image: str,
        *,
        command: Sequence[str] | None = None,
        hold: Mapping[str, Any] | None = None,
        network: Mapping[str, Any] | None = None,
        provider_secrets: Sequence[str] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> SandboxSidecar:
        """Start a declared sidecar again after it ended. It may ask for no
        more than its declaration. Behind the ``modal-sidecars`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            name: The sidecar's declared name.
            image: The declared image.
            command: The command it runs, as a list. Left out, the image's own.
            hold: ``cpu`` and ``memory_mb``, no more than declared.
            network: ``block_all``, ``allow_domains`` and ``allow_cidrs``,
                no broader than declared.
            provider_secrets: Names of declared Modal Secrets to add to its environment.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The sidecar.

        Raises:
            ConflictError: a sidecar of that name is running.
        """
        body = {
            "name": name,
            "image": image,
            "command": _command_list(command) if command is not None else None,
            "hold": _dict(hold),
            "network": _dict(network),
            "provider_secrets": _list(provider_secrets),
        }
        call = ops.sidecars_start(self.sandbox_id, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def get(
        self,
        name: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> SandboxSidecar:
        """Get one declared sidecar and its state. Behind the ``modal-sidecars`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            name: The sidecar's name.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The sidecar: ``running``, ``terminated`` (with ``exit_code``) or ``not_started``.
        """
        call = ops.sidecars_get(self.sandbox_id, name, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def terminate(
        self,
        name: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Stop one sidecar. ``start`` can run it again. Behind the ``modal-sidecars`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            name: The sidecar's name.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Raises:
            ConflictError: the sidecar is not running.
        """
        call = ops.sidecars_terminate(self.sandbox_id, name, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def exec(
        self,
        name: str,
        command: Sequence[str],
        *,
        timeout_seconds: int | None = None,
        workdir: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> SandboxSidecarExecResult:
        """Run a command in one sidecar and wait for it to end. Behind the
        ``modal-sidecars`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            name: The sidecar's name.
            command: The command, as a list such as ``["ls", "-l"]``.
            timeout_seconds: The longest it may run, from 1 to 600 (60 by
                default). A command stopped at its timeout exits with 124.
            workdir: The absolute working directory.
            timeout: Seconds for this call. Left out, the longest the server
                holds the call plus 30 seconds. None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``exit_code``, and at most 1 MiB each of ``stdout`` and ``stderr``.
        """
        body = {"command": _command_list(command), "timeout_seconds": timeout_seconds, "workdir": workdir}
        call = ops.sidecars_exec(self.sandbox_id, name, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def read_file(
        self,
        name: str,
        path: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> bytes:
        """Read a file of one sidecar, at most 16 MiB. Behind the ``modal-sidecars`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            name: The sidecar's name.
            path: The absolute path in the sidecar.
            timeout: Seconds for this call (600 by default for a file transfer).
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The file's bytes.
        """
        call = ops.sidecars_read_file(self.sandbox_id, name, path=path, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def write_file(
        self,
        name: str,
        path: str,
        data: bytes | str | Any,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Write a file in one sidecar, replacing what is there. At most 16 MiB.
        Behind the ``modal-sidecars`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            name: The sidecar's name.
            path: The absolute path in the sidecar.
            data: Bytes, text (sent as UTF-8) or a binary file object.
            timeout: Seconds for this call (600 by default for a file transfer).
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.sidecars_write_file(self.sandbox_id, name, path=path, data=data, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


def _command_list(command: Sequence[str]) -> list[str]:
    """A command given as a list. A plain string is refused, since it would
    be sent as a list of its characters."""
    if isinstance(command, str):
        raise MeadowError("command must be a list of strings, such as ['ls', '-l']")
    return list(command)


class AsyncSandboxMounts(_AsyncSandboxGroup):
    """Mounts made in a running sandbox (Modal): ``sandbox.mounts``, or
    ``client.sandboxes.mounts(sandbox_id)`` when you hold only the id.

    Both calls are behind the ``modal-runtime-mount`` flag, which may be off
    for your account: then they raise ``FeatureDisabledError``.

    Example::

        await sandbox.mounts.add("/mnt/data", snapshot_id=snapshot.id)
        await sandbox.mounts.remove("/mnt/data")
    """

    async def add(
        self,
        path: str,
        *,
        snapshot_id: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Mount a directory snapshot, or an empty folder, at ``path``. Writes
        stay in this sandbox. Behind the ``modal-runtime-mount`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: Where to mount: an absolute path, not ``/`` and not under a
                system directory such as ``/etc``.
            snapshot_id: A ``ready`` directory snapshot on the sandbox's
                provider key. Left out, an empty folder.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.mounts_add(self.sandbox_id, path=path, snapshot_id=snapshot_id, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def remove(
        self,
        path: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Remove the mount at ``path``. What was written under it is lost.
        Behind the ``modal-runtime-mount`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            path: The mounted folder.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.mounts_remove(self.sandbox_id, path=path, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncSandboxLogs(_AsyncSandboxGroup):
    """The provider's log of a sandbox: ``sandbox.logs``, or
    ``client.sandboxes.logs(sandbox_id)`` when you hold only the id.

    Behind the ``sandbox-logs`` flag, and ``stream``, ``level``, ``search``,
    ``direction`` and ``tail`` behind ``sandbox-logs-extended``. A flag may
    be off for your account: then the call raises ``FeatureDisabledError``.
    A line can hold anything the sandbox printed, so a line's repr hides
    its ``message``.

    Example::

        async for line in await sandbox.logs.list():
            print(line.timestamp, line.message)
    """

    async def list(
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
    ) -> AsyncCursorPage[SandboxLogEntry]:
        """Read one page of the log, oldest first. Iterating the page reads
        the pages after it. Behind the ``sandbox-logs`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            limit: The most lines on a page, from 1 to 1000 (100 by default).
            cursor: The ``next_cursor`` of an earlier page.
            stream: Only ``stdout``, ``stderr`` or ``system`` lines.
            level: The lowest level, such as ``warn`` (E2B).
            search: Only lines with this text.
            direction: ``forward`` (oldest first) or ``backward``.
            tail: Start at the last ``limit`` lines. Not with ``cursor``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            A page of log lines. ``next_cursor`` reads on from the last line,
            now or later.
        """
        query = {
            "limit": limit,
            "cursor": cursor,
            "stream": stream,
            "level": level,
            "search": search,
            "direction": direction,
            "tail": tail,
        }

        async def fetch(next_cursor: str) -> AsyncCursorPage[SandboxLogEntry]:
            return await self.list(
                limit=limit,
                cursor=next_cursor,
                stream=stream,
                level=level,
                search=search,
                direction=direction,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )

        call = ops.logs_list(self.sandbox_id, query=query, timeout=timeout)
        result = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        return _page(result, fetch, _unchanged)


class AsyncMetrics(_AsyncSandboxGroup):
    """A sandbox's CPU, memory and disk use: ``sandbox.metrics``, or
    ``client.sandboxes.metrics(sandbox_id)`` when you hold only the id.

    Behind the ``sandbox-metrics`` flag, and ``start`` and ``end`` behind
    ``sandbox-metrics-extended``. A flag may be off for your account: then
    the call raises ``FeatureDisabledError``.

    Example::

        metrics = await sandbox.metrics.get()
        print(metrics.cpu, metrics.memory)
    """

    async def get(
        self,
        *,
        start: str | datetime.datetime | None = None,
        end: str | datetime.datetime | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> SandboxMetrics:
        """Read one sample of the sandbox's use. Behind the ``sandbox-metrics`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.
        A figure Meadow cannot work out is None.

        Args:
            start: The start of a time range (E2B), a datetime or an ISO 8601 string.
            end: The end of that range.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``cpu``, ``memory`` and ``disk``, and ``source``: ``provider`` or ``guest``.
        """
        call = ops.metrics_get(self.sandbox_id, start=_iso_time(start), end=_iso_time(end), timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class _AsyncResource:
    """The base of every resource group: it holds the client the group sends through."""

    def __init__(self, client: AsyncMeadow) -> None:
        self._client = client


class AsyncModels(_AsyncResource):
    """The models your key can reach, and the base URLs for model calls:
    ``client.models``.

    Model calls themselves go through the official OpenAI, Anthropic or
    Google SDK pointed at Meadow. ``openai_base_url()``,
    ``anthropic_base_url()`` and ``google_base_url()`` give the base URL each
    one needs, from this client's ``base_url``.

    Example::

        from openai import OpenAI

        openai = OpenAI(base_url=client.models.openai_base_url(), api_key=os.environ["MEADOW_API_KEY"])
    """

    def openai_base_url(self) -> str:
        """The base URL for the OpenAI SDK: this client's ``base_url`` plus ``/v1``.

        Returns:
            Such as ``https://api.usemeadow.ai/v1``.
        """
        return self._client.base_url.rstrip("/") + "/v1"

    def anthropic_base_url(self) -> str:
        """The base URL for the Anthropic SDK, which adds ``/v1`` itself:
        this client's ``base_url``.

        Returns:
            Such as ``https://api.usemeadow.ai``.
        """
        return self._client.base_url.rstrip("/")

    def google_base_url(self) -> str:
        """The base URL for the Google GenAI SDK (``http_options={"base_url": ...}``),
        which adds ``/v1beta`` itself: this client's ``base_url``. Send the
        Meadow key as the SDK's API key; it goes in ``x-goog-api-key``.

        Returns:
            Such as ``https://api.usemeadow.ai``.
        """
        return self._client.base_url.rstrip("/")

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ModelList:
        """List the models the calling key can use now, with the providers that
        can serve each one. Not paginated.

        A model is listed only when the project has a usable provider key for
        one of its providers and the key's ``allowed_models`` permit it. While
        the ``provider-model-lists`` feature is on for your account, the list
        also holds the models each stored provider key's own list names; that
        feature may be off for your account.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The models in ``data``.
        """
        return await self._client._run(
            ops.models_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def get(
        self,
        model: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Model:
        """Read one model that ``list`` shows for the calling key. Behind the
        ``model-catalog-v2`` flag.

        This may be off for your account: then the API answers 404 and this
        raises ``NotFoundError``.

        Args:
            model: The model id, such as ``claude-haiku-4-5-20251001``. An id
                with a slash is sent with the slash escaped, as the API asks.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The model, with what Meadow's catalog knows about it.

        Raises:
            NotFoundError: the key cannot reach the model, or the id is unknown.
        """
        return await self._client._run(
            ops.models_get(model, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def list_gemini(
        self,
        *,
        page_size: int | None = None,
        page_token: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> GeminiModelList:
        """List the models a provider serves in the Gemini ``generateContent``
        format, in the Gemini API's shape. Behind the ``model-catalog-v2`` flag.

        This may be off for your account: then the API answers 404 and this
        raises ``NotFoundError``.

        Args:
            page_size: The most models on a page (50 by default, at most 1000).
            page_token: The ``next_page_token`` of the page before.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``models``, each named ``models/{id}``, and ``next_page_token``
            when there is another page.
        """
        call = ops.models_list_gemini(page_size=page_size, page_token=page_token, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def get_gemini(
        self,
        model: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> GeminiModel:
        """Read one model in the Gemini API's shape. Behind the ``model-catalog-v2`` flag.

        This may be off for your account: then the API answers 404 and this
        raises ``NotFoundError``.

        Args:
            model: The model id, such as ``gemini-2.5-flash``, without ``models/``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The model.
        """
        return await self._client._run(
            ops.models_get_gemini(model, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )


class AsyncSandboxes(_AsyncResource):
    """Sandboxes, and the commands and files inside them: ``client.sandboxes``.

    Most methods are also on the ``AsyncSandbox`` handle that ``create`` and
    ``get`` return, without the ``sandbox_id`` argument.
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
        labels: Mapping[str, str] | None = None,
        registry_auth: Mapping[str, Any] | None = None,
        webhook_url: str | None = None,
        private_network_id: str | None = None,
        egress_secrets: Sequence[str] | None = None,
        sidecars: Sequence[Mapping[str, Any]] | None = None,
        proxy_traffic_via_sidecar: Mapping[str, str] | None = None,
        snapshot_mounts: Sequence[Mapping[str, Any]] | None = None,
        wait: bool = False,
        wait_timeout_seconds: int | None = None,
        idempotency_key: str | None = None,
        extra_body: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncSandbox:
        """Create a sandbox.

        An empty ``env``, ``labels``, ``ports``, ``network``, ``resources``,
        ``provider``, ``capabilities``, ``volumes`` or ``registry_auth`` is not
        sent: the API reads it as left out. ``async with`` on the returned
        sandbox deletes it at the end of the block, also when the block raises.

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
                image. The sandbox runs on the snapshot's provider and key.
                Leave ``resources`` out to get the snapshot's size.
            name: A label for people. It need not be unique.
            resources: The size, such as ``{"cpu": 1, "memory_mb": 1024}``.
                Left out, the API's default is 2 CPU and 4096 MB.
            gpu: One GPU of a type, such as ``"H100"``, or
                ``{"type": ["H100"], "count": 2}``. The same as ``resources``'s
                ``gpu``; when both are sent they must be equal.
            env: Environment variables for every command in the sandbox. The API
                never returns them.
            timeout_seconds: The longest lifetime, from 1 to 86400 seconds. The
                sandbox ends when it passes, also when your program has died.
            idle_timeout_seconds: End the sandbox after this many seconds with no
                call for it and no background command running.
            ports: Ports inside the sandbox to reach from outside. They cannot be
                added later. Read the address with ``get_port_access``.
            ssh: Make the sandbox reachable over SSH. It cannot be turned on
                later. Read the address and key with ``create_ssh_access``.
            capabilities: Names the provider must offer, such as ``["pause"]``,
                ``["ssh"]``, ``["docker"]`` or ``["desktop"]``. Only providers
                with all of them are tried. ``providers.list()`` lists them.
                ``["always_on"]``, with ``timeout_seconds`` left out, makes a
                sandbox with no end time (it needs the ``sandbox-always-on``
                feature and room in the project's ``max_always_on_sandboxes``).
            isolation: ``container``, ``gvisor`` or ``vm``: only provider
                configurations with this isolation or stronger are tried.
            os: Only provider configurations that run this operating system are
                tried: ``linux``, or ``macos`` (Daytona, needs the account's
                ``sandbox-macos`` feature and ``reservation``).
            reservation: ``{"accept_minimum_charge": True}`` with ``os="macos"``:
                the create may buy a Mac for 24 hours, charged in full even if
                the sandbox never starts, or reuse one the project bought.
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
            agent: ``codex`` or ``claude-code``: Meadow signs the agent in with a
                sign-in stored by ``agent_credentials.put`` before the sandbox is
                ``running``. Meadow does not install the agent.
            agent_sign_in: The name of the Claude Code sign-in to use. Left out,
                the one no create has used for longest.
            labels: Your own key and value pairs. ``list(label=...)`` filters on them.
            registry_auth: ``{"username": ..., "password": ...}`` for a private ``image``.
            webhook_url: Where to send this sandbox's status events, in place of
                the project's.
            private_network_id: A network from ``client.networks.create`` to
                join. Behind the ``sandbox-private-network`` flag.
            egress_secrets: Names of egress secrets (``client.egress_secrets``) the
                provider adds to the sandbox's outbound HTTPS requests.
            sidecars: Up to 8 containers to run beside the main one (Modal), each
                with ``name`` and ``image``. Behind the ``modal-sidecars`` flag.
            proxy_traffic_via_sidecar: Send the main container's outbound TCP/443
                traffic through one sidecar, which then sees every such connection:
                ``{"sidecar": "relay", "consent": "route_outbound_tcp_443_via:relay"}``.
            snapshot_mounts: Directory snapshots to mount, at most 8, each with
                ``snapshot_id`` and ``path``.
            wait: Hold the call until the sandbox is ``running`` or ``failed``.
                Without it the sandbox comes back ``creating``: call
                ``wait_running`` before you use it.
            wait_timeout_seconds: The longest the server holds a ``wait`` call
                (300 by default, at most 900). Without ``timeout``, the client
                waits that long plus 30 seconds.
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the client
                makes one, and every retry sends the same one, so a retry cannot
                start a second sandbox. With a session token none is made.
            extra_body: Fields to add to the JSON body, for a field this version
                has no argument for.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The sandbox: ``running`` with ``wait=True``, else usually ``creating``.

        Raises:
            SandboxFailedError: the answer's sandbox is ``failed``, with or
                without ``wait``. It carries the sandbox id, the
                ``failure_reason`` as ``code``, the request id and the attempts.
                The failed sandbox runs nothing and costs nothing.
            BadRequestError: no provider can serve the create (code
                ``no_eligible_provider``; ``details`` says why each was left out).
            UnprocessableEntityError: no stored provider key can serve the
                create (code ``no_provider_key``).
            MeadowError: an empty ``idempotency_key``.

        Example::

            async with await client.sandboxes.create(image="python:3.12-slim", wait=True) as sandbox:
                result = await sandbox.exec("python --version")
        """
        body = _sandbox_body(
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
            gpu=gpu,
            isolation=isolation,
            os=os,
            volumes=volumes,
            reservation=reservation,
            private_network_id=private_network_id,
            egress_secrets=egress_secrets,
            sidecars=sidecars,
            proxy_traffic_via_sidecar=proxy_traffic_via_sidecar,
            snapshot_mounts=snapshot_mounts,
        )
        call = ops.sandboxes_create(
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
        return AsyncSandbox(self._client, data, sent)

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
    ) -> list[AsyncSandbox]:
        """Create ``count`` copies of a sandbox in one call, such as several
        sandboxes from one snapshot.

        The limits and caps are checked for the whole batch, and one
        ``Idempotency-Key`` covers it. Each copy is its own sandbox with its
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
                image. The sandbox runs on the snapshot's provider and key.
                Leave ``resources`` out to get the snapshot's size.
            name: A label for people. It need not be unique.
            resources: The size, such as ``{"cpu": 1, "memory_mb": 1024}``.
                Left out, the API's default is 2 CPU and 4096 MB.
            gpu: One GPU of a type, such as ``"H100"``, or
                ``{"type": ["H100"], "count": 2}``. The same as ``resources``'s
                ``gpu``; when both are sent they must be equal.
            env: Environment variables for every command in the sandbox. The API
                never returns them.
            timeout_seconds: The longest lifetime, from 1 to 86400 seconds. The
                sandbox ends when it passes, also when your program has died.
            idle_timeout_seconds: End the sandbox after this many seconds with no
                call for it and no background command running.
            ports: Ports inside the sandbox to reach from outside. They cannot be
                added later. Read the address with ``get_port_access``.
            ssh: Make the sandbox reachable over SSH. It cannot be turned on
                later. Read the address and key with ``create_ssh_access``.
            capabilities: Names the provider must offer, such as ``["pause"]``,
                ``["ssh"]``, ``["docker"]`` or ``["desktop"]``. Only providers
                with all of them are tried. ``providers.list()`` lists them.
                ``["always_on"]``, with ``timeout_seconds`` left out, makes a
                sandbox with no end time (it needs the ``sandbox-always-on``
                feature and room in the project's ``max_always_on_sandboxes``).
            isolation: ``container``, ``gvisor`` or ``vm``: only provider
                configurations with this isolation or stronger are tried.
            os: Only provider configurations that run this operating system are
                tried: ``linux``, or ``macos`` (Daytona, needs the account's
                ``sandbox-macos`` feature and ``reservation``).
            reservation: ``{"accept_minimum_charge": True}`` with ``os="macos"``:
                the create may buy a Mac for 24 hours, charged in full even if
                the sandbox never starts, or reuse one the project bought.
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
            agent: ``codex`` or ``claude-code``: Meadow signs the agent in with a
                sign-in stored by ``agent_credentials.put`` before the sandbox is
                ``running``. Meadow does not install the agent.
            agent_sign_in: The name of the Claude Code sign-in to use. Left out,
                the one no create has used for longest.
            labels: Your own key and value pairs. ``list(label=...)`` filters on them.
            registry_auth: ``{"username": ..., "password": ...}`` for a private ``image``.
            webhook_url: Where to send this sandbox's status events, in place of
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
            SandboxFailedError: a copy is ``failed``, or the batch has an
                ``error`` in place of a copy. The error describes the first
                failed copy. Its ``started_sandbox_ids`` lists the copies that did
                not fail: they keep running, and cost money, until you delete
                them, for example with
                ``for sid in err.started_sandbox_ids: client.sandboxes.delete(sid)``.
            BadRequestError: no provider can serve the create (code
                ``no_eligible_provider``).
            UnprocessableEntityError: no stored provider key can serve the
                create (code ``no_provider_key``).

        Example::

            copies = await client.sandboxes.create_batch(count=3, snapshot_id=snapshot.id, wait=True)
        """
        body = _sandbox_body(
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
            gpu=gpu,
            isolation=isolation,
            os=os,
            volumes=volumes,
            reservation=reservation,
        )
        call = ops.sandboxes_create_batch(
            body={**body, "count": count},
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
            timeout=timeout,
            extra_body=extra_body,
        )
        batch = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        sent = ops.request_values(call)
        return [AsyncSandbox(self._client, data, sent) for data in _check_batch(self._client, batch, sent)]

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
        labels: Mapping[str, str] | None = None,
        registry_auth: Mapping[str, Any] | None = None,
        webhook_url: str | None = None,
        extra_body: Mapping[str, Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> SandboxRoute:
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
                image. The sandbox runs on the snapshot's provider and key.
                Leave ``resources`` out to get the snapshot's size.
            name: A label for people. It need not be unique.
            resources: The size, such as ``{"cpu": 1, "memory_mb": 1024}``.
                Left out, the API's default is 2 CPU and 4096 MB.
            gpu: One GPU of a type, such as ``"H100"``, or
                ``{"type": ["H100"], "count": 2}``. The same as ``resources``'s
                ``gpu``; when both are sent they must be equal.
            env: Environment variables for every command in the sandbox. The API
                never returns them.
            timeout_seconds: The longest lifetime, from 1 to 86400 seconds. The
                sandbox ends when it passes, also when your program has died.
            idle_timeout_seconds: End the sandbox after this many seconds with no
                call for it and no background command running.
            ports: Ports inside the sandbox to reach from outside. They cannot be
                added later. Read the address with ``get_port_access``.
            ssh: Make the sandbox reachable over SSH. It cannot be turned on
                later. Read the address and key with ``create_ssh_access``.
            capabilities: Names the provider must offer, such as ``["pause"]``,
                ``["ssh"]``, ``["docker"]`` or ``["desktop"]``. Only providers
                with all of them are tried. ``providers.list()`` lists them.
                ``["always_on"]``, with ``timeout_seconds`` left out, makes a
                sandbox with no end time (it needs the ``sandbox-always-on``
                feature and room in the project's ``max_always_on_sandboxes``).
            isolation: ``container``, ``gvisor`` or ``vm``: only provider
                configurations with this isolation or stronger are tried.
            os: Only provider configurations that run this operating system are
                tried: ``linux``, or ``macos`` (Daytona, needs the account's
                ``sandbox-macos`` feature and ``reservation``).
            reservation: ``{"accept_minimum_charge": True}`` with ``os="macos"``:
                the create may buy a Mac for 24 hours, charged in full even if
                the sandbox never starts, or reuse one the project bought.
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
            agent: ``codex`` or ``claude-code``: Meadow signs the agent in with a
                sign-in stored by ``agent_credentials.put`` before the sandbox is
                ``running``. Meadow does not install the agent.
            agent_sign_in: The name of the Claude Code sign-in to use. Left out,
                the one no create has used for longest.
            labels: Your own key and value pairs. ``list(label=...)`` filters on them.
            registry_auth: ``{"username": ..., "password": ...}`` for a private ``image``.
            webhook_url: Where to send this sandbox's status events, in place of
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
        body = _sandbox_body(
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
            gpu=gpu,
            isolation=isolation,
            os=os,
            volumes=volumes,
            reservation=reservation,
        )
        call = ops.sandboxes_preview_route(body=body, timeout=timeout, extra_body=extra_body)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def get(
        self,
        sandbox_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncSandbox:
        """Read a sandbox.

        Args:
            sandbox_id: The sandbox id (``sbx_...``).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The sandbox.

        Raises:
            NotFoundError: no sandbox in this project has this id.
        """
        return AsyncSandbox(
            self._client,
            await self._client._run(
                ops.sandboxes_get(sandbox_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
            ),
        )

    async def list(
        self,
        *,
        status: str | None = None,
        label: Sequence[str] | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[AsyncSandbox]:
        """List sandboxes, newest first.

        Args:
            status: Only sandboxes with this status: ``creating``, ``running``,
                ``terminating``, ``terminated`` or ``failed``.
            label: Only sandboxes with every one of these labels, each written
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
            The first page. ``async for`` over it yields every sandbox and fetches
            the next pages as needed, with the same filters and options.

        Example::

            async for sandbox in await client.sandboxes.list(status="running"):
                print(sandbox.id, sandbox.created_at)
        """

        async def fetch(next_cursor: str) -> AsyncCursorPage[AsyncSandbox]:
            return await self.list(
                status=status,
                label=label,
                limit=limit,
                cursor=next_cursor,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )

        call = ops.sandboxes_list(status=status, label=label, limit=limit, cursor=cursor, timeout=timeout)
        return _page(
            await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers),
            fetch,
            lambda data: AsyncSandbox(self._client, data),
        )

    async def update(
        self,
        sandbox_id: str,
        *,
        network: Mapping[str, Any] | None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncSandbox:
        """Replace the network rules of a running sandbox.

        Args:
            sandbox_id: The sandbox id.
            network: The new rule set, which replaces the old one as a whole.
                None opens the network.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The sandbox with its new rules.

        Raises:
            ConflictError: the sandbox is not running.
        """
        call = ops.sandboxes_update(sandbox_id, network=network, timeout=timeout)
        return AsyncSandbox(
            self._client, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        )

    async def wait_running(
        self,
        sandbox_id: str,
        *,
        timeout: float = 300.0,
        interval: float = 1.0,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncSandbox:
        """Poll a sandbox until it is running.

        The same as ``(await client.sandboxes.get(sandbox_id)).wait_running()``,
        with ``timeout`` bounding the first read too.

        Args:
            sandbox_id: The sandbox id.
            timeout: The longest wait in seconds, every poll included. No sleep or
                poll runs past it.
            interval: Seconds between polls, above 0.
            max_retries: Retries for each poll, in place of the client's.
            extra_headers: Headers for each poll. They cannot set ``Authorization``.

        Returns:
            The running sandbox.

        Raises:
            MeadowError: the sandbox ended as ``failed``, ``terminating`` or
                ``terminated``, or it was not running when ``timeout`` passed.
                Also raised, before any request, when ``interval`` is not above 0.
        """
        ops.check_seconds(interval, "interval")
        deadline = time.monotonic() + timeout
        client_limit = self._client.timeout
        bounded = client_limit is None or timeout < client_limit
        try:
            sandbox = await self.get(
                sandbox_id,
                timeout=timeout if bounded else client_limit,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )
        except APITimeoutError:
            if not bounded:
                raise
            raise _wait_ended("creating") from None
        return await sandbox.wait_running(
            timeout=max(0.0, deadline - time.monotonic()),
            interval=interval,
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def delete(
        self,
        sandbox_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncSandbox | None:
        """Delete a sandbox. A 404 with the code ``sandbox_not_found`` is not
        an error: the sandbox is already gone. Any other 404, such as one for a
        wrong ``base_url`` path, raises NotFoundError.

        Args:
            sandbox_id: The sandbox id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            None when the sandbox is gone (204), or the sandbox in
            ``terminating`` when the provider is slow and Meadow finishes the
            teardown in the background (202).
        """
        try:
            data = await self._client._run(
                ops.sandboxes_delete(sandbox_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
            )
        except NotFoundError as err:
            if err.code != "sandbox_not_found":
                raise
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
        check: bool = False,
        on_stdout: Callable[[str], Any] | None = None,
        on_stderr: Callable[[str], Any] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ExecResult:
        """Run a command and wait for it to end.

        It is not resent after a 5xx, a timeout or a lost connection, since a
        second send could run the command twice. A 429, a 503 the server
        marks safe, and a connection that never opened are still retried.

        With ``on_stdout`` or ``on_stderr``, the command runs as ``exec_stream``
        does: each callback gets the output as it comes, and the result holds
        all of it.

        Args:
            sandbox_id: The sandbox id.
            command: The command. A string runs through ``sh -c``; a list runs as
                given, with no shell.
            cwd: The working directory. Left out, the image's.
            env: Extra environment variables for this command. An empty map is
                not sent.
            user: The user name or uid to run as. Left out, the image's user.
            timeout_seconds: Kill the command after this many seconds (600 by
                default). Without ``timeout``, the client waits that long plus 30
                seconds.
            check: True to raise ``CommandFailedError`` when the exit code is not 0.
            on_stdout: Called with each chunk of standard output as it comes.
                With ``AsyncMeadow`` it may be a coroutine function.
            on_stderr: Called with each chunk of standard error as it comes.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit. With ``on_stdout`` or ``on_stderr``, the
                longest the output may go quiet, as ``exec_stream``'s ``idle_timeout``.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            ``exit_code``, ``stdout``, ``stderr`` and ``timed_out``.

        Raises:
            CommandFailedError: ``check`` is True and the exit code is not 0.
                It has ``exit_code``, ``stdout`` and ``stderr``.
            ConflictError: the sandbox is not running.

        Example::

            result = await client.sandboxes.exec(sandbox_id, ["python", "-c", "print(6 * 7)"])
            print(result.exit_code, result.stdout)
        """
        body = {
            "command": ops.command_body(command),
            "cwd": cwd,
            "env": dict(env) if env else None,
            "user": user,
            "timeout_seconds": timeout_seconds,
        }
        if on_stdout is not None or on_stderr is not None:
            result = await self._exec_streamed(
                sandbox_id,
                command,
                cwd=cwd,
                env=env,
                user=user,
                timeout_seconds=timeout_seconds,
                on_stdout=on_stdout,
                on_stderr=on_stderr,
                idle_timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )
        else:
            call = ops.sandboxes_exec(sandbox_id, body=body, idempotency_key=None, timeout=timeout)
            sent = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
            result = cast(ExecResult, sent)
        if check:
            _check_result(result.exit_code, result.stdout, result.stderr, result.timed_out is True, None)
        return result

    async def _exec_streamed(
        self,
        sandbox_id: str,
        command: str | Sequence[str],
        *,
        cwd: str | None,
        env: Mapping[str, str] | None,
        user: str | None,
        timeout_seconds: int | None,
        on_stdout: Callable[[str], Any] | None,
        on_stderr: Callable[[str], Any] | None,
        idle_timeout: float | None | NotGiven,
        max_retries: int | None,
        extra_headers: Mapping[str, str] | None,
    ) -> ExecResult:
        """``exec`` with output callbacks: the stream, gathered into a result."""
        stdout: list[str] = []
        stderr: list[str] = []
        exit_event: ExecEvent | None = None
        async for event in self.exec_stream(
            sandbox_id,
            command,
            cwd=cwd,
            env=env,
            user=user,
            timeout_seconds=timeout_seconds,
            idle_timeout=idle_timeout,
            on_stdout=on_stdout,
            on_stderr=on_stderr,
            max_retries=max_retries,
            extra_headers=extra_headers,
        ):
            if event.event == "stdout" and isinstance(event.data, str):
                stdout.append(event.data)
            elif event.event == "stderr" and isinstance(event.data, str):
                stderr.append(event.data)
            elif event.event == "exit":
                exit_event = event
        # exec_stream raises when the stream ends without a valid exit event.
        assert exit_event is not None and exit_event.exit_code is not None
        return ExecResult(
            exit_code=exit_event.exit_code,
            stdout="".join(stdout),
            stderr="".join(stderr),
            timed_out=exit_event.timed_out,
        )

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
        tty: bool | None = None,
        cols: int | None = None,
        rows: int | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Exec:
        """Start a command and return at once, while it keeps running.

        Read its output with ``get_exec``, send it input with ``write_stdin`` and
        stop it with ``kill_exec``.

        Args:
            sandbox_id: The sandbox id.
            command: The command. A string runs through ``sh -c``; a list runs as
                given, with no shell.
            cwd: The working directory. Left out, the image's.
            env: Extra environment variables for this command. An empty map is
                not sent.
            user: The user name or uid to run as. Left out, the image's user.
            timeout_seconds: Kill the command after this many seconds. Left out,
                it runs until it exits, is killed, or the sandbox ends.
            stdin: Keep the command's stdin open for ``write_stdin``.
            tty: Run the command in a terminal, so ``attach_exec`` can attach to
                it. Behind the ``sandbox-pty`` flag, which may be off for your account.
            cols: The terminal's width, with ``tty``.
            rows: The terminal's height, with ``tty``.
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
            "tty": tty,
            "cols": cols,
            "rows": rows,
            "background": True,
        }
        call = ops.sandboxes_exec(sandbox_id, body=body, idempotency_key=idempotency_key, timeout=timeout)
        return cast(Exec, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers))

    async def exec_stream(
        self,
        sandbox_id: str,
        command: str | Sequence[str],
        *,
        cwd: str | None = None,
        env: Mapping[str, str] | None = None,
        user: str | None = None,
        timeout_seconds: int | None = None,
        idle_timeout: float | None | NotGiven = NOT_GIVEN,
        check: bool = False,
        on_stdout: Callable[[str], Any] | None = None,
        on_stderr: Callable[[str], Any] | None = None,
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
            sandbox_id: The sandbox id.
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
            check: True to raise ``CommandFailedError`` after the ``exit`` event
                when the exit code is not 0. The output is then kept in memory
                for the error.
            on_stdout: Called with each chunk of standard output, before its
                event is yielded. With ``AsyncMeadow`` it may be a coroutine function.
            on_stderr: Called with each chunk of standard error, before its
                event is yielded.
            max_retries: Retries for this call, in place of the client's.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Yields:
            ``stdout`` and ``stderr`` events, then one ``exit`` event with
            ``exit_code``.

        Raises:
            CommandFailedError: ``check`` is True and the exit code is not 0.
            ExecStreamError: the stream sent an ``error`` event, ended without an
                ``exit`` event, or sent a line or an event over its size limit.
            ExecStreamTimeoutError: the stream sent nothing for ``idle_timeout``
                seconds. The command may still be running.
            APITimeoutError: the response headers did not come within
                ``idle_timeout`` seconds.

        Example::

            async for event in client.sandboxes.exec_stream(sandbox_id, "make test"):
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
        call = ops.sandboxes_exec(
            sandbox_id, body=body, idempotency_key=None, timeout=None, stream=True, read_timeout=idle
        )
        response = await self._client._send(call, max_retries=max_retries, extra_headers=extra_headers)
        parser = ExecStreamParser()
        exit_event: ExecEvent | None = None
        kept: dict[str, list[str]] = {"stdout": [], "stderr": []}
        callbacks = {"stdout": on_stdout, "stderr": on_stderr}
        try:
            async for chunk in _body_chunks(response, limit=None, deadline=None):
                for event in parser.feed(chunk):
                    if _check_event(event, self._client, call):
                        exit_event = event
                    await _pass_output(event, callbacks, kept if check else None)
                    yield event
            for event in parser.finish():
                if _check_event(event, self._client, call):
                    exit_event = event
                await _pass_output(event, callbacks, kept if check else None)
                yield event
        except StreamTooLarge as err:
            raise ExecStreamError(err.safe_message) from None
        except APITimeoutError:
            # A stream's only timeout is its read timeout, so this is a
            # silence of idle seconds.
            raise ExecStreamTimeoutError(idle_timeout=cast(float, idle)) from None
        finally:
            await _close_quietly(response)
        if exit_event is None:
            raise ExecStreamError("the exec stream ended without an exit event")
        if check:
            code = cast(int, exit_event.exit_code)
            _check_result(code, "".join(kept["stdout"]), "".join(kept["stderr"]), exit_event.timed_out, None)

    async def get_exec(
        self,
        sandbox_id: str,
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
            sandbox_id: The sandbox id.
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
        call = ops.sandboxes_get_exec(
            sandbox_id,
            exec_id,
            stdout_offset=stdout_offset,
            stderr_offset=stderr_offset,
            wait_seconds=wait_seconds,
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def kill_exec(
        self,
        sandbox_id: str,
        exec_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Exec:
        """Stop a background command and the processes it left running. Calling
        it twice, or on a command that has ended, is not an error.

        Args:
            sandbox_id: The sandbox id.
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
            ops.sandboxes_kill_exec(sandbox_id, exec_id, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def wait_exec(
        self,
        sandbox_id: str,
        exec_id: str,
        *,
        timeout: float | None = 300.0,
        check: bool = False,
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
            sandbox_id: The sandbox id.
            exec_id: The command id from ``exec_background``.
            timeout: The longest wait in seconds, every read included. None for
                no limit. The last read can end up to a second after it. A read
                that fails after the client's retries ends the wait with its
                error, so a stalled connection is bounded by the client's
                ``timeout`` for each read.
            check: True to raise ``CommandFailedError`` when the command ended
                with an exit code other than 0, or with none (it was killed or
                failed to start).
            max_retries: Retries for each read, in place of the client's.
            extra_headers: Headers for each read. They cannot set ``Authorization``.

        Returns:
            The command's final state, with ``stdout`` and ``stderr`` holding
            all of the output Meadow kept, and ``stdout_truncated`` or
            ``stderr_truncated`` set when any read had it set.

        Raises:
            CommandFailedError: ``check`` is True and the command did not exit with 0.
            MeadowError: the command was still running when ``timeout`` passed.
                It keeps running: wait again, or stop it with ``kill_exec``.
                Also raised, before any read, when ``timeout`` is not above 0.

        Example::

            started = await client.sandboxes.exec_background(sandbox_id, "make test")
            done = await client.sandboxes.wait_exec(sandbox_id, started.id, timeout=1800)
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
                sandbox_id,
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
                if check:
                    _check_result(final.exit_code, final.stdout, final.stderr, _status(final) == "timed_out", final.id)
                return final
            if deadline is not None and time.monotonic() >= deadline:
                raise MeadowError("the command was still running when the wait ended; it keeps running")

    async def write_stdin(
        self,
        sandbox_id: str,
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
            sandbox_id: The sandbox id.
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
            ops.sandboxes_write_stdin(sandbox_id, exec_id, data=data, close=close, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def pause(
        self,
        sandbox_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncSandbox:
        """Pause a sandbox. Its files stay; its processes end. Exec, files,
        ports and SSH return 409 until ``resume``. Only a sandbox created with
        ``capabilities=["pause"]`` can pause. A paused sandbox still counts
        toward ``max_sandboxes``.

        Args:
            sandbox_id: The sandbox id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The sandbox, ``paused``, with ``paused_at`` set.

        Raises:
            BadRequestError: the sandbox cannot pause (code ``unsupported``).
            ConflictError: the sandbox is not running.
        """
        call = ops.sandboxes_pause(sandbox_id, timeout=timeout)
        return AsyncSandbox(
            self._client, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        )

    async def resume(
        self,
        sandbox_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncSandbox:
        """Start a paused sandbox again, with the files it had. Processes start fresh.

        Args:
            sandbox_id: The sandbox id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The sandbox, ``running``.

        Raises:
            ConflictError: the sandbox is not paused.
        """
        call = ops.sandboxes_resume(sandbox_id, timeout=timeout)
        return AsyncSandbox(
            self._client, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        )

    async def snapshot(
        self,
        sandbox_id: str,
        *,
        memory: bool | None = None,
        end_sandbox: bool | None = None,
        name: str | None = None,
        ttl_seconds: int | None = None,
        wait: bool = False,
        wait_timeout_seconds: int | None = None,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Snapshot:
        """Save a running sandbox's files as a snapshot, to start new sandboxes
        from with ``create(snapshot_id=...)`` or ``create_batch``. The source
        keeps running unless ``end_sandbox`` is set. A sandbox created with
        ``agent`` cannot be snapshotted.

        Args:
            sandbox_id: The sandbox id. It must be ``running``.
            memory: Also save memory and running processes. Modal needs
                ``end_sandbox=True`` with it; E2B does not.
            end_sandbox: End the source sandbox once the snapshot is saved.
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
            ConflictError: the sandbox is not running.
        """
        body = {"memory": memory, "end_sandbox": end_sandbox, "name": name, "ttl_seconds": ttl_seconds}
        call = ops.sandboxes_snapshot(
            sandbox_id,
            body=body,
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
            timeout=timeout,
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def get_desktop_screen(
        self,
        sandbox_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> bytes:
        """A PNG of a sandbox's screen. Meadow starts the desktop on the first
        desktop call. Only Daytona has a desktop, on an image with the desktop
        packages, such as its default image.

        Args:
            sandbox_id: The sandbox id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The PNG image's bytes.

        Raises:
            BadRequestError: the sandbox has no desktop (code ``unsupported``;
                ``details`` names the missing capability or packages).
        """
        call = ops.sandboxes_get_desktop_screen(sandbox_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def get_desktop_stream(
        self,
        sandbox_id: str,
        *,
        ttl_seconds: int | None = None,
        view_only: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> DesktopStream:
        """A short-lived bearer link that opens a sandbox's live desktop, for a
        person or an agent to watch it or take over. Anyone who holds the link
        can use it until ``expires_at``: do not log it. Only Daytona Linux has
        one; it needs the account's ``desktop-stream`` feature.

        Args:
            sandbox_id: The sandbox id.
            ttl_seconds: How long the link works, from 60 to 14400 seconds (900
                by default). Meadow shortens it to the sandbox's remaining
                lifetime.
            view_only: True for a link that shows the desktop and drops all input.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.

        Returns:
            The link: ``kind`` is ``novnc_page`` (a page at ``url``) or
            ``vnc_websocket`` (``url`` is None; connect to ``websocket_url``).
            ``expires_at`` and ``view_only`` say what it allows.

        Raises:
            FeatureDisabledError: the ``desktop-stream`` feature is off for the account.
            BadRequestError: the sandbox has no live desktop (code ``unsupported``).
        """
        call = ops.sandboxes_get_desktop_stream(
            sandbox_id, ttl_seconds=ttl_seconds, view_only=view_only, timeout=timeout
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def send_desktop_input(
        self,
        sandbox_id: str,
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
        """Send one click, drag, scroll, text or key press to a sandbox's desktop.

        It is not resent after a 5xx, a timeout or a lost connection, since a
        second send would click or type again.

        Args:
            sandbox_id: The sandbox id.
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
            BadRequestError: the sandbox has no desktop (code ``unsupported``).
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
        call = ops.sandboxes_send_desktop_input(sandbox_id, body=body, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def get_port_access(
        self,
        sandbox_id: str,
        port: int,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> PortAccess:
        """The address of a port opened with ``create(ports=...)``.

        Args:
            sandbox_id: The sandbox id.
            port: The port inside the sandbox, from 1 to 65535.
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
            ops.sandboxes_get_port_access(sandbox_id, port, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def create_ssh_access(
        self,
        sandbox_id: str,
        *,
        ttl_seconds: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> SshAccess:
        """The SSH address and credential of a sandbox created with ``ssh=True``.

        Args:
            sandbox_id: The sandbox id.
            ttl_seconds: How long the credential lasts, from 60 to 86400. Behind
                the ``sandbox-ssh-providers`` flag, which may be off for your
                account: then it raises ``FeatureDisabledError``. Left out, no
                body is sent and the provider's default applies.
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
            NotFoundError: the sandbox was created without ``ssh=True``
                (``ssh_not_enabled``), or does not exist.
        """
        return await self._client._run(
            ops.sandboxes_create_ssh(sandbox_id, ttl_seconds=ttl_seconds, timeout=timeout),
            max_retries=max_retries,
            extra_headers=extra_headers,
        )

    async def revoke_ssh_access(
        self,
        sandbox_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Revoke the SSH credentials ``create_ssh_access`` gave out for a sandbox.
        Behind the ``sandbox-ssh-providers`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            sandbox_id: The sandbox id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They replace headers of the same
                name, and cannot set ``Authorization``.
        """
        await self._client._run(
            ops.sandboxes_revoke_ssh(sandbox_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def upload_file(
        self,
        sandbox_id: str,
        path: str,
        data: bytes | str | Any,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Write a file into the sandbox. The same as ``files.upload``.

        Args:
            sandbox_id: The sandbox id.
            path: The absolute path in the sandbox. With ``archive="tar"``, the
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
        await self.files(sandbox_id).upload(
            path, data, archive=archive, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def download_file(
        self,
        sandbox_id: str,
        path: str,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> bytes:
        """Read a file from the sandbox into memory. The same as ``files.download``.

        Args:
            sandbox_id: The sandbox id.
            path: The absolute path in the sandbox.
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
        return await self.files(sandbox_id).download(
            path, archive=archive, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def download_file_to(
        self,
        sandbox_id: str,
        path: str,
        destination: Any,
        *,
        archive: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> int:
        """Write a file from the sandbox to a binary file object, chunk by
        chunk. The same as ``files.download_to``.

        The file is never held in memory whole. A short write is retried with
        the rest of the chunk.

        Args:
            sandbox_id: The sandbox id.
            path: The absolute path in the sandbox.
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
                await client.sandboxes.download_file_to(sandbox_id, "/work", out, archive="tar")
        """
        return await self.files(sandbox_id).download_to(
            path, destination, archive=archive, timeout=timeout, max_retries=max_retries, extra_headers=extra_headers
        )

    async def recover(
        self,
        sandbox_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncSandbox:
        """Ask the provider to recover a running sandbox from an error state
        (Daytona Linux). A healthy sandbox is returned unchanged. Behind the
        ``sandbox-recover`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            sandbox_id: The sandbox id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The sandbox.

        Raises:
            BadRequestError: the provider cannot recover it (code ``unsupported``).
        """
        call = ops.sandboxes_recover(sandbox_id, timeout=timeout)
        return AsyncSandbox(
            self._client, await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        )

    async def fork(
        self,
        sandbox_id: str,
        *,
        count: int = 1,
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
    ) -> builtins.list[AsyncSandbox]:
        """Copy a running sandbox into ``count`` new sandboxes. The source keeps
        running. Only a provider with the ``fork`` capability forks: Modal
        copies the files, E2B also the memory. Behind the ``sandbox-fork`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            sandbox_id: The sandbox to copy.
            count: How many forks, from 1 to 20.
            name: The name of every fork.
            labels: Labels added to the source's on every fork.
            volumes: Volumes to mount on every fork, as on ``create``. The
                source's are not mounted unless named here.
            resources: The size of every fork, in place of the source's (Boat only).
            wait: Hold the call until every fork is ``running`` or ``failed``.
            wait_timeout_seconds: The longest the server holds a ``wait`` call
                (300 by default, at most 900).
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the
                client makes one. With a session token none is made.
            timeout: Seconds for this call. Left out, the longest the server
                holds the call plus 30 seconds. None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            A sandbox handle for each fork, in order.

        Raises:
            SandboxFailedError: a fork failed or was not made. It lists the
                forks that did start in ``started_sandbox_ids``.
            BadRequestError: the provider cannot fork (code ``unsupported``).
        """
        body = {
            "count": count,
            "name": name,
            "labels": _dict(labels),
            "volumes": [dict(v) for v in volumes] if volumes is not None else None,
            "resources": _dict(resources),
        }
        call = ops.sandboxes_fork(
            sandbox_id,
            body=body,
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
            timeout=timeout,
        )
        batch = await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
        sent = ops.request_values(call)
        return [AsyncSandbox(self._client, data, sent) for data in _check_batch(self._client, batch, sent)]

    async def attach_exec(
        self,
        sandbox_id: str,
        exec_id: str,
        *,
        mode: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ExecAttach:
        """Get a single-use ticket to attach to the terminal of a command
        started with ``tty=True``. Behind the ``sandbox-pty`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.
        Open a WebSocket to ``websocket_url`` and send ``ticket`` as
        the first text message, within 5 seconds. The ticket works once and
        dies after 60 seconds unused. Do not log it.

        Args:
            sandbox_id: The sandbox id.
            exec_id: The command id from ``exec_background(..., tty=True)``.
            mode: ``write`` (the server's default) to type and resize, or ``read`` to only watch.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``websocket_url``, ``ticket``, ``ticket_expires_at`` and ``expires_at``.
        """
        call = ops.sandboxes_attach_exec(sandbox_id, exec_id, mode=mode, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def create_mcp_token(
        self,
        sandbox_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MCPGatewayToken:
        """The URL and bearer token of the MCP gateway of a sandbox created
        with ``provider.options.e2b.mcp``. Behind the ``e2b-mcp-gateway`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.
        Anyone with the URL and token can call the sandbox's MCP
        servers until it ends: do not log them. The repr hides both.

        Args:
            sandbox_id: The sandbox id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``url``, ``token`` and ``mcp_servers``.
        """
        call = ops.sandboxes_create_mcp_token(sandbox_id, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def reload_volumes(
        self,
        sandbox_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Reload every volume mounted in a running sandbox, so commits from
        other sandboxes show (Modal). A mounted volume can look empty during
        the reload. Behind the ``volume-reload`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            sandbox_id: The sandbox id.
            timeout: Seconds for this call (85 by default: the server holds it up to 55).
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Raises:
            ConflictError: a file on a mounted volume is open.
        """
        call = ops.sandboxes_reload_volumes(sandbox_id, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    def code(self, sandbox_id: str) -> AsyncSandboxCode:
        """The code calls of a sandbox you hold only the id of; the same as
        ``sandbox.code``. Sends nothing.

        Args:
            sandbox_id: The sandbox id.

        Returns:
            The sandbox's code calls.
        """
        return AsyncSandboxCode(self._client, sandbox_id)

    def desktop(self, sandbox_id: str) -> AsyncSandboxDesktop:
        """The desktop calls of a sandbox you hold only the id of; the same as
        ``sandbox.desktop``. Sends nothing.

        Args:
            sandbox_id: The sandbox id.

        Returns:
            The sandbox's desktop calls.
        """
        return AsyncSandboxDesktop(self._client, sandbox_id)

    def sidecars(self, sandbox_id: str) -> AsyncSidecars:
        """The sidecar calls of a sandbox you hold only the id of; the same as
        ``sandbox.sidecars``, with no ``declared``. Sends nothing.

        Args:
            sandbox_id: The sandbox id.

        Returns:
            The sandbox's sidecar calls.
        """
        return AsyncSidecars(self._client, sandbox_id)

    def mounts(self, sandbox_id: str) -> AsyncSandboxMounts:
        """The mount calls of a sandbox you hold only the id of; the same as
        ``sandbox.mounts``. Sends nothing.

        Args:
            sandbox_id: The sandbox id.

        Returns:
            The sandbox's mount calls.
        """
        return AsyncSandboxMounts(self._client, sandbox_id)

    def logs(self, sandbox_id: str) -> AsyncSandboxLogs:
        """The log of a sandbox you hold only the id of; the same as
        ``sandbox.logs``. Sends nothing.

        Args:
            sandbox_id: The sandbox id.

        Returns:
            The sandbox's log calls.
        """
        return AsyncSandboxLogs(self._client, sandbox_id)

    def metrics(self, sandbox_id: str) -> AsyncMetrics:
        """The metrics of a sandbox you hold only the id of; the same as
        ``sandbox.metrics``. Sends nothing.

        Args:
            sandbox_id: The sandbox id.

        Returns:
            The sandbox's metrics calls.
        """
        return AsyncMetrics(self._client, sandbox_id)

    def files(self, sandbox_id: str) -> AsyncSandboxFiles:
        """The files of a sandbox you hold only the id of; the same as
        ``sandbox.files`` on a handle. Sends nothing.

        Args:
            sandbox_id: The sandbox id.

        Returns:
            The sandbox's file calls.
        """
        return AsyncSandboxFiles(self._client, sandbox_id)

    def ports(self, sandbox_id: str) -> AsyncSandboxPorts:
        """The ports of a sandbox you hold only the id of; the same as
        ``sandbox.ports`` on a handle, with no list of opened ports. Sends nothing.

        Args:
            sandbox_id: The sandbox id.

        Returns:
            The sandbox's port calls.
        """
        return AsyncSandboxPorts(self._client, sandbox_id)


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


async def _pass_output(
    event: ExecEvent,
    callbacks: Mapping[str, Callable[[str], Any] | None],
    kept: dict[str, list[str]] | None,
) -> None:
    """Give a ``stdout`` or ``stderr`` event's text to its callback, and keep
    it in ``kept`` when that is not None."""
    if event.event not in ("stdout", "stderr") or not isinstance(event.data, str):
        return
    if kept is not None:
        kept[event.event].append(event.data)
    callback = callbacks.get(event.event)
    if callback is not None:
        await _call_back(callback, event.data)


def _check_result(exit_code: Any, stdout: Any, stderr: Any, timed_out: bool, exec_id: str | None) -> None:
    """Raise ``CommandFailedError`` for an exit code other than 0, for ``check=True``."""
    if isinstance(exit_code, int) and not isinstance(exit_code, bool) and exit_code == 0:
        return
    raise CommandFailedError(
        exit_code=exit_code if isinstance(exit_code, int) and not isinstance(exit_code, bool) else None,
        stdout=stdout if isinstance(stdout, str) else "",
        stderr=stderr if isinstance(stderr, str) else "",
        timed_out=timed_out,
        exec_id=exec_id,
    )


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


class AsyncSnapshots(_AsyncResource):
    """Snapshots: saved sandbox files to start new sandboxes from: ``client.snapshots``.

    Make one with ``sandboxes.snapshot``. A snapshot stays on the provider and
    provider key of its sandbox, and a sandbox started from it runs there too.
    """

    async def list(
        self,
        *,
        sandbox_id: str | None = None,
        limit: int | None = None,
        cursor: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[Snapshot]:
        """List the project's snapshots, newest first.

        Args:
            sandbox_id: Only the snapshots of this sandbox.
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
                sandbox_id=sandbox_id,
                limit=limit,
                cursor=next_cursor,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )

        call = ops.snapshots_list(sandbox_id=sandbox_id, limit=limit, cursor=cursor, timeout=timeout)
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
        """Delete a snapshot and its copy at the provider. Sandboxes started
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
    """Volumes: named storage that outlives a sandbox: ``client.volumes``.

    Mount one with ``sandboxes.create(volumes=[{"id": ..., "path": "/data"}])``.
    The first create that mounts a volume binds it to one provider and
    provider key, and every later create that mounts it runs there. A
    snapshot of a sandbox does not include its volumes.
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
        until a sandbox create mounts it.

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
            ConflictError: a sandbox that has not ended mounts it, including one
                that is ``creating`` or ``paused``. Delete the sandbox first.
        """
        return await self._client._run(
            ops.volumes_delete(volume_id, timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def fork(
        self,
        volume_id: str,
        *,
        name: str,
        idempotency_key: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> Volume:
        """Copy a ``ready`` Vercel volume into a new volume. Behind the
        ``sandbox-volume-advanced`` and ``volumes-vercel`` flags.

        This may be off for your account: then it raises ``FeatureDisabledError``.
        The fork is a second drive that Vercel stores and bills on
        your Vercel account.

        Args:
            volume_id: The volume to copy.
            name: The new volume's name, unique in the project.
            idempotency_key: The ``Idempotency-Key`` to send. Left out, the
                client makes one. With a session token none is made.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The new volume, ``ready``.

        Raises:
            ConflictError: the volume is not ready, cannot be forked, or the name is in use.
        """
        call = ops.volumes_fork(volume_id, name=name, idempotency_key=idempotency_key, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncProviders(_AsyncResource):
    """The sandbox providers, what each can run, and whether your project has a
    usable key for it: ``client.providers``."""

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderList:
        """List the sandbox providers.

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
        """Read one sandbox provider.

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

    async def get_account(
        self,
        provider: str,
        *,
        region: str | None = None,
        start: str | datetime.datetime | None = None,
        end: str | datetime.datetime | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderAccountFacts:
        """Read facts about the provider account behind the project's stored
        key, without making a sandbox: Blaxel features, regions and egress
        IPs, E2B team metrics, or a DeepSeek balance. Behind the
        ``provider-account-facts`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            provider: The provider, such as ``blaxel``, ``e2b`` or ``deepseek``.
            region: Only this region (Blaxel).
            start: The start of the team metrics range (E2B), a datetime or an ISO 8601 string.
            end: The end of that range.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The facts the provider gives.
        """
        call = ops.providers_get_account(
            provider, region=region, start=_iso_time(start), end=_iso_time(end), timeout=timeout
        )
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncAgentCredentials(_AsyncResource):
    """Agent sign-ins of the project: ``client.agent_credentials``.

    A stored sign-in lets ``sandboxes.create(agent=...)`` start a sandbox with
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


class AsyncImages(_AsyncResource):
    """Images to start sandboxes from: built from a Dockerfile, or registered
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
            to ``sandboxes.create(image_id=...)``.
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
            ``id`` to ``sandboxes.create(image_id=...)``.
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

    async def get_build_logs(
        self,
        image_id: str,
        provider: str,
        *,
        limit: int | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ImageBuildLogList:
        """Read the provider's build log of one build of an image, oldest
        first (Daytona, Modal and E2B). Needs an API key, not a session.
        Behind the ``image-build-logs`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.
        A line can hold anything the Dockerfile printed, so a line's
        repr hides its ``message``.

        Args:
            image_id: The image id.
            provider: The provider of the build, such as ``modal``.
            limit: The most lines, from 1 to 2000 (500 by default).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``data``, the lines, and ``truncated``.
        """
        call = ops.images_get_build_logs(image_id, provider, limit=limit, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncProjects(_AsyncResource):
    """Projects, the unit that keys, sandboxes and images belong to: ``client.projects``."""

    async def create(
        self,
        *,
        name: str,
        webhook_url: str | None = None,
        max_sandboxes: int | None = None,
        routing: Mapping[str, Any] | None = None,
        default_output_cap: int | None = None,
        max_egress_gb: float | None = None,
        max_always_on_sandboxes: int | None = None,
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
            webhook_url: Where to send the events of sandboxes that set no
                ``webhook_url`` of their own. It must be https.
            max_sandboxes: The most sandboxes of this project alive at once.
            routing: Defaults for every request made with this project's keys,
                such as ``{"models": {"sort": "price", "max_price": {"prompt": 1,
                "completion": 4}}}``. ``models`` takes the fields of a model
                call's ``provider`` (``order``, ``only``, ``ignore``,
                ``allow_fallbacks``, ``sort``, ``max_price`` in US dollars per
                million tokens) and ``per_model`` overrides. An entry of
                ``order``, ``only`` or ``ignore`` is a provider (``anthropic``) or
                one of its keys (``anthropic:batch``). ``sandboxes`` and ``lock``
                are the sandbox defaults and the lock.
            default_output_cap: The output token limit Meadow sends with a
                model call that sets none, for every key of the project. A
                key's own ``default_output_cap`` wins.
            max_egress_gb: The most GB a sandbox of the project may send out.
            max_always_on_sandboxes: The most always-on sandboxes at once (0,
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
            max_sandboxes=max_sandboxes,
            routing=_dict(routing),
            default_output_cap=default_output_cap,
            max_egress_gb=max_egress_gb,
            max_always_on_sandboxes=max_always_on_sandboxes,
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
        max_sandboxes: int | None | NotGiven = NOT_GIVEN,
        routing: Mapping[str, Any] | None = None,
        default_output_cap: int | None | NotGiven = NOT_GIVEN,
        max_egress_gb: float | None | NotGiven = NOT_GIVEN,
        max_always_on_sandboxes: int | None = None,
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
            max_sandboxes: The new cap. None sends null, which removes it.
            default_output_cap: The new default output token limit. None sends
                null, which removes it.
            max_egress_gb: The new egress cap in GB. None sends null, which removes it.
            max_always_on_sandboxes: The new cap on always-on sandboxes. None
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
                max_always_on_sandboxes=max_always_on_sandboxes,
            ),
            **_passed(
                webhook_url=webhook_url,
                max_sandboxes=max_sandboxes,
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
            ConflictError: the project still has live sandboxes or images. The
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
        allowed_sandbox_providers: Sequence[str] | None = None,
        expires_at: str | datetime.datetime | None = None,
        max_requests: int | None = None,
        max_tokens: int | None = None,
        limit: float | None = None,
        limit_action: str | None = None,
        max_sandboxes: int | None = None,
        limit_reset: str | None = None,
        default_output_cap: int | None = None,
        max_egress_gb: float | None = None,
        tool_hold: str | None = None,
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
            scopes: Any of ``models``, ``sandboxes`` and ``admin``. Left out, the
                key gets the minting key's ``models`` and ``sandboxes`` scopes.
            allowed_models: The model ids the key may call. Left out, any.
            allowed_providers: The model providers its calls may go to. Left out, any.
            allowed_sandbox_providers: The sandbox providers it may use. Left out, any.
            expires_at: When the key stops working, as a datetime or an ISO 8601
                string. Left out, never.
            max_requests: The most model requests per period.
            max_tokens: The most model tokens, input plus output, per period.
            limit: The most US dollars the key may spend per period.
            limit_action: What happens to running sandboxes when ``limit`` is
                spent. ``stop_sandboxes`` deletes them; ``pause_sandboxes`` pauses
                sandboxes whose provider supports native pause (setting a 72-hour
                ``paused_delete_at`` deadline) and deletes the rest; left out,
                they keep running.
            max_sandboxes: The most sandboxes alive at once, counting those of
                every key minted from this one.
            limit_reset: ``daily``, ``weekly`` or ``monthly``: when the counters go
                back to zero. Left out, the period is the key's whole life.
            default_output_cap: The output token limit Meadow sends with a
                model call that sets none. It wins over the project's. On a key
                with a dollar ``limit`` it can also lower what a call holds.
            max_egress_gb: The most GB a sandbox of this key may send out.
                Meadow enforces it once the account's ``sandbox-egress-cap``
                feature is on.
            tool_hold: How a dollar ``limit`` holds for server tools on model
                calls: ``strict`` (the default) or ``estimated``.
            spend_headers: When True, served model responses made with this key
                include its spend-visibility headers whenever spend tracking is
                active. Off by default and not inherited by minted keys.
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

            key = await client.keys.create(project_id=project_id, name="ci", scopes=["sandboxes"])
            print(key.secret)
        """
        body = _not_none(
            project_id=project_id,
            name=name,
            scopes=_list(scopes),
            allowed_models=_list(allowed_models),
            allowed_providers=_list(allowed_providers),
            allowed_sandbox_providers=_list(allowed_sandbox_providers),
            expires_at=_iso_time(expires_at),
            max_requests=max_requests,
            max_tokens=max_tokens,
            limit=limit,
            limit_action=limit_action,
            max_sandboxes=max_sandboxes,
            limit_reset=limit_reset,
            default_output_cap=default_output_cap,
            max_egress_gb=max_egress_gb,
            tool_hold=tool_hold,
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
        source: str | None = None,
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
            source: Return only keys with this source (``api`` or ``playground``).
                Left out, returns both.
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
                source=source,
                timeout=timeout,
                max_retries=max_retries,
                extra_headers=extra_headers,
            )

        call = ops.keys_list(
            limit=limit,
            cursor=cursor,
            include_revoked=include_revoked,
            include_expired=include_expired,
            source=source,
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
        limit_action: str | None | NotGiven = NOT_GIVEN,
        max_sandboxes: int | None | NotGiven = NOT_GIVEN,
        limit_reset: str | None | NotGiven = NOT_GIVEN,
        default_output_cap: int | None | NotGiven = NOT_GIVEN,
        max_egress_gb: float | None | NotGiven = NOT_GIVEN,
        tool_hold: str | None = None,
        spend_headers: bool | None = None,
        allowed_models: Sequence[str] | None | NotGiven = NOT_GIVEN,
        allowed_providers: Sequence[str] | None | NotGiven = NOT_GIVEN,
        allowed_sandbox_providers: Sequence[str] | None | NotGiven = NOT_GIVEN,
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
            limit_action: What happens to running sandboxes when ``limit`` is
                spent: ``stop_sandboxes``, ``pause_sandboxes``, or None to clear.
            max_sandboxes: The new cap on sandboxes alive at once.
            limit_reset: When the counters reset.
            default_output_cap: The new default output token limit. None sends
                null, which removes it.
            max_egress_gb: The new egress cap in GB. None sends null, which removes it.
            tool_hold: How a dollar ``limit`` holds for server tools on model
                calls: ``strict`` or ``estimated``. None sends nothing.
            spend_headers: True includes spend-visibility headers on served model
                responses when spend tracking is active; False omits them. None
                sends nothing.
            allowed_models: The new list of models.
            allowed_providers: The new list of model providers.
            allowed_sandbox_providers: The new list of sandbox providers.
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
            **_not_none(disabled=disabled, tool_hold=tool_hold, spend_headers=spend_headers),
            **_passed(
                name=name,
                max_requests=max_requests,
                max_tokens=max_tokens,
                limit=limit,
                limit_action=limit_action,
                max_sandboxes=max_sandboxes,
                limit_reset=limit_reset,
                default_output_cap=default_output_cap,
                max_egress_gb=max_egress_gb,
                allowed_models=_list(allowed_models),
                allowed_providers=_list(allowed_providers),
                allowed_sandbox_providers=_list(allowed_sandbox_providers),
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
    """Your stored keys for model providers and sandbox providers: ``client.provider_keys``.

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

        A ``daytona`` or ``modal`` key that still has sandboxes starting,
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
            ConflictError: sandboxes still run on the key (``provider_key_in_use``).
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

        A ``daytona`` or ``modal`` key that still has sandboxes starting,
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
            ConflictError: sandboxes still run on the key (``provider_key_in_use``).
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

    async def set_zdr(
        self,
        provider: str,
        name: str,
        *,
        basis: str,
        covers: Sequence[str],
        terms_version: str,
        program: str | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderKey:
        """State that the provider account of a named key keeps no request or
        response content for the calls in ``covers``, so the key may serve a
        zero data retention call. It replaces any earlier statement. Behind
        the ``zero-data-retention`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            provider: The provider.
            name: The key's name.
            basis: ``contract``, ``account_setting`` or ``provider_terms``.
            covers: The calls it covers, such as ``["all"]`` or ``["messages", "claude"]``.
            terms_version: The version of the statement you agreed to. An old
                one raises ``BadRequestError`` (``zdr_terms_outdated``) naming the current one.
            program: The provider program, such as ``legacy_zdr``.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The provider key.
        """
        body = {"basis": basis, "covers": list(covers), "terms_version": terms_version, "program": program}
        call = ops.provider_keys_set_zdr(provider, name, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete_zdr(
        self,
        provider: str,
        name: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Remove a named key's zero data retention statement. Only a signed-in
        owner may: a key gets ``PermissionDeniedError``. Behind the
        ``zero-data-retention`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            provider: The provider.
            name: The key's name.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.provider_keys_delete_zdr(provider, name, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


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
        outcome: str | None = None,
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
            outcome: Only records with this outcome: ``succeeded``, ``failed``,
                ``cut_by_limit``, ``cut_by_meadow`` or ``cancelled_by_client``.
                Leave out ``status`` when you send this.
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
            "outcome": outcome,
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
        """The list prices Meadow holds, for models and sandboxes. They are list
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
    ``get_project``, ``set_project`` and ``delete_project`` on a project's.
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
        """Ask for access to the private beta.

        It needs no credential, and the client sends none on this call. It is
        sent once after a 5xx, a timeout or a lost connection. Every valid
        request gets the same answer.

        Args:
            email: The address to approve.
            name: The name of the person asking.
            company: Their company.
            use_case: What they want to build, 10 to 1000 characters.
            needs: ``models``, ``sandboxes`` or ``both``.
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
    "AsyncMembers",
    "AsyncInvites",
    "AsyncMe",
    "AsyncAccessRequests",
    "DEFAULT_BASE_URL",
]


class AsyncNetworks(_AsyncResource):
    """Private networks for the sandboxes of a project: ``client.networks``.
    A sandbox joins one at create with ``private_network_id``.

    Behind the ``sandbox-private-network`` flag, which may be off for your
    account: then each call raises ``FeatureDisabledError``.

    Example::

        network = await client.networks.create(name="mesh", provider="daytona")
        sandbox = await client.sandboxes.create(private_network_id=network.id)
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
    ) -> SandboxNetwork:
        """Make a private network on one provider and provider key. Behind the
        ``sandbox-private-network`` flag.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            name: A name, unique in the project.
            provider: ``modal``, ``daytona`` or ``primeintellect``.
            provider_key_id: The project's stored provider key every member uses.
                Left out, the provider's first usable key.
            accept_provider_wide_mesh: Must be True for ``modal``: every I6PN
                sandbox in the Modal workspace and region can reach the members.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The network.

        Raises:
            ConflictError: the name is in use, or the project has 20 networks.
        """
        body = {
            "name": name,
            "provider": provider,
            "provider_key_id": provider_key_id,
            "accept_provider_wide_mesh": accept_provider_wide_mesh,
        }
        call = ops.networks_create(body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[SandboxNetwork]:
        """List the project's networks, newest first, with their live members.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            One page with every network.
        """
        result = await self._client._run(
            ops.networks_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )
        return _page(result, None, _unchanged)

    async def get(
        self,
        network_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> SandboxNetwork:
        """Get a network with its live members.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            network_id: The network id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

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

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            network_id: The network id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Raises:
            ConflictError: the network has a live member. Delete its sandboxes first.
        """
        call = ops.networks_delete(network_id, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncEgressSecrets(_AsyncResource):
    """Secrets the provider adds to a sandbox's outbound HTTPS requests:
    ``client.egress_secrets``. Needs the ``admin`` scope.

    Meadow never returns a value: ``list`` and ``set`` return the name, the
    header or JSON field, and the hosts. A sandbox names a secret at create
    with ``egress_secrets``.

    Example::

        await client.egress_secrets.set(
            "github", "Bearer ghp_example", header="Authorization", hosts=["api.github.com"]
        )
    """

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[EgressSecret]:
        """List the project's egress secrets by name, without their values.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            One page with every secret.
        """
        result = await self._client._run(
            ops.egress_secrets_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )
        return _page(result, None, _unchanged)

    async def set(
        self,
        name: str,
        value: str,
        *,
        hosts: Sequence[str],
        header: str | None = None,
        json_field: str | None = None,
        keys_may_use: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> EgressSecret:
        """Store a secret, in place of any with this name. Give exactly one of
        ``header`` and ``json_field``. ``json_field`` is behind the
        ``blaxel-egress-json`` flag, which may be off for your account.

        The value is never returned, and never appears in an error or a repr.

        Args:
            name: 1 to 64 lowercase letters, digits, ``_`` and ``-``.
            value: The whole header value, such as ``Bearer <token>``.
            hosts: 1 to 10 exact host names, such as ``api.github.com``.
            header: The HTTP header the provider sets, such as ``Authorization``.
            json_field: A top-level JSON body field Blaxel's proxy sets.
            keys_may_use: Let an API key with the ``egress_secrets`` scope name
                it in a create (false by default).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The stored secret, without its value.
        """
        body = {
            "value": value,
            "hosts": list(hosts),
            "header": header,
            "json_field": json_field,
            "keys_may_use": keys_may_use,
        }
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
        """Delete a secret. A sandbox that already started keeps its copy until
        it ends: revoke the value where it was issued to stop it working.

        Args:
            name: The secret's name.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.egress_secrets_delete(name, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncMCPSecrets(_AsyncResource):
    """Keys for third-party MCP servers in E2B's gateway: ``client.mcp_secrets``.
    Needs the ``admin`` scope.

    Behind the ``e2b-mcp-gateway`` flag, which may be off for your account:
    then each call raises ``FeatureDisabledError``. Meadow never returns a value.

    Example::

        await client.mcp_secrets.set(
            "exa", "exa_example_key", provider_key="default", server="exa", field="apiKey"
        )
    """

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[MCPSecret]:
        """List the project's MCP secrets by name, without their values.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            One page with every secret.
        """
        result = await self._client._run(
            ops.mcp_secrets_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )
        return _page(result, None, _unchanged)

    async def set(
        self,
        name: str,
        value: str,
        *,
        provider_key: str,
        server: str,
        field: str,
        keys_may_use: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> MCPSecret:
        """Store an MCP server's key, bound to one E2B provider key, one server
        and one field, in place of any with this name.

        This may be off for your account: then it raises ``FeatureDisabledError``.
        The value is never returned, and never appears in an error or a repr.

        Args:
            name: 1 to 64 lowercase letters, digits, ``_`` and ``-``.
            value: The MCP server's key.
            provider_key: The name of a stored ``e2b`` provider key.
            server: The MCP server's name in E2B's gateway, such as ``exa``.
            field: The configuration field, such as ``apiKey``.
            keys_may_use: Let an API key with the ``egress_secrets`` scope name
                it in a create (false by default).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The stored secret, without its value.
        """
        body = {
            "value": value,
            "provider_key": provider_key,
            "server": server,
            "field": field,
            "keys_may_use": keys_may_use,
        }
        call = ops.mcp_secrets_set(name, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete(
        self,
        name: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete an MCP secret.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            name: The secret's name.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.mcp_secrets_delete(name, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncE2BWebhooks(_AsyncResource):
    """Receivers for E2B's sandbox lifecycle webhooks: ``client.e2b_webhooks``.
    Needs the ``admin`` scope. A project keeps up to 5.

    Example::

        receiver = await client.e2b_webhooks.create()
        print(receiver.url)  # register it at E2B with receiver.secret
    """

    async def list(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> AsyncCursorPage[ProviderWebhook]:
        """List the project's E2B receivers, oldest first, without their secrets.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            One page with every receiver.
        """
        result = await self._client._run(
            ops.e2b_webhooks_list(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )
        return _page(result, None, _unchanged)

    async def create(
        self,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderWebhookCreated:
        """Make a receiver with a new signing secret. The secret is returned
        once: store it. Register ``url`` at E2B with ``secret`` as its signature secret.

        Args:
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The receiver: ``id``, ``url`` and ``secret``. The repr hides the secret.
        """
        return await self._client._run(
            ops.e2b_webhooks_create(timeout=timeout), max_retries=max_retries, extra_headers=extra_headers
        )

    async def delete(
        self,
        webhook_id: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Delete a receiver. Remove the webhook at E2B too. No feature flag
        turns this off, so a leaked secret can be removed.

        Args:
            webhook_id: The receiver id.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.e2b_webhooks_delete(webhook_id, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)


class AsyncProviderTemplates(_AsyncResource):
    """The templates Meadow built for this project in the provider account,
    and their tags: ``client.provider_templates``. E2B today.

    Behind the ``e2b-template-management`` flag, which may be off for your
    account: then each call raises ``FeatureDisabledError``.

    Example::

        templates = await client.provider_templates.list("e2b", meadow_only=True)
        for template in templates.data:
            print(template)
    """

    async def list(
        self,
        provider: str,
        *,
        meadow_only: bool | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderTemplateList:
        """List the templates Meadow built for this project with its provider key.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            provider: The provider, such as ``e2b``.
            meadow_only: Only templates Meadow named (``meadow-*``).
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The templates.
        """
        call = ops.templates_list(provider, meadow_only=meadow_only, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def cleanup(
        self,
        provider: str,
        *,
        older_than_seconds: int | None = None,
        keep_template_ids: Sequence[str] | None = None,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderTemplateCleanupResult:
        """Delete ``meadow-*`` templates no image or live sandbox uses. Templates
        you named are never deleted.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            provider: The provider, such as ``e2b``.
            older_than_seconds: Only templates last updated at least this long ago.
            keep_template_ids: Template ids to keep.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            ``deleted``, ``skipped`` and ``failed``.
        """
        body = {"older_than_seconds": older_than_seconds, "keep_template_ids": _list(keep_template_ids)}
        call = ops.templates_cleanup(provider, body=body, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def list_tags(
        self,
        provider: str,
        template: str,
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderTemplateTagList:
        """List a template's tags.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            provider: The provider, such as ``e2b``.
            template: The template id or name.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The tags.
        """
        call = ops.templates_list_tags(provider, template=template, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def assign_tags(
        self,
        provider: str,
        target: str,
        tags: Sequence[str],
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> ProviderTemplateTagsAssignResult:
        """Add tags to a template build.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            provider: The provider, such as ``e2b``.
            target: ``name:tag`` or ``name:build_id``.
            tags: The tags to add.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.

        Returns:
            The ``build_id`` and its ``tags``.
        """
        call = ops.templates_assign_tags(provider, target=target, tags=tags, timeout=timeout)
        return await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)

    async def delete_tags(
        self,
        provider: str,
        template: str,
        tags: Sequence[str],
        *,
        timeout: Timeout = NOT_GIVEN,
        max_retries: int | None = None,
        extra_headers: Mapping[str, str] | None = None,
    ) -> None:
        """Remove tags from a template. Its builds stay.

        This may be off for your account: then it raises ``FeatureDisabledError``.

        Args:
            provider: The provider, such as ``e2b``.
            template: The template name.
            tags: The tags to remove.
            timeout: Seconds for this call, in place of the client's ``timeout``.
                None for no limit.
            max_retries: Retries for this call, in place of the client's ``max_retries``.
            extra_headers: Headers for this call. They cannot set ``Authorization``.
        """
        call = ops.templates_delete_tags(provider, template=template, tags=tags, timeout=timeout)
        await self._client._run(call, max_retries=max_retries, extra_headers=extra_headers)
