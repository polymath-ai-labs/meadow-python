"""One function per API operation. Each builds a ``Call``: the request, made
with the generated code in ``meadow._generated``, and how to read the answer.

Nothing here sends a request: ``_async_api`` and ``_sync_api`` do. Every id
that goes into a URL path is checked here (``check_path``), and every upload
source is read here (``read_source``).
"""

from __future__ import annotations

import base64
import io
import math
import re
import urllib.parse
import uuid
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from types import SimpleNamespace
from typing import Any, Generic, TypeVar, cast

import httpx2 as httpx

from ._exceptions import MAX_FIELD, InvalidResponseError, MeadowError, Secrets, safe_text, sanitize
from ._generated.api.agent_sign_ins import (
    delete_agent_credential,
    delete_named_agent_credential,
    list_agent_credentials,
    put_agent_credential,
    put_named_agent_credential,
)
from ._generated.api.audit_log import list_audit_logs
from ._generated.api.budgets import (
    delete_account_budget,
    delete_project_budget,
    get_account_budget,
    get_project_budget,
    put_account_budget,
    put_project_budget,
)
from ._generated.api.egress_secrets import delete_egress_secret, list_egress_secrets, put_egress_secret
from ._generated.api.images import (
    assign_provider_template_tags,
    cleanup_provider_templates,
    create_image,
    delete_image,
    delete_provider_template_tags,
    get_image,
    get_image_build_logs,
    list_images,
    list_provider_template_tags,
    list_provider_templates,
)
from ._generated.api.keys import create_key, get_current_key, get_key, list_keys, revoke_key, rotate_key, update_key
from ._generated.api.mcp_secrets import delete_mcp_secret, list_mcp_secrets, put_mcp_secret
from ._generated.api.models import get_gemini_model, get_model, list_gemini_models, list_models
from ._generated.api.people import (
    accept_invite,
    create_access_request,
    create_invite,
    get_invite_link,
    get_me,
    get_my_preferences,
    list_invites,
    list_members,
    put_my_preferences,
    remove_member,
    resend_invite,
    revoke_invite,
    update_member,
)
from ._generated.api.projects import (
    add_project_member,
    create_project,
    delete_project,
    get_project,
    list_project_members,
    list_projects,
    remove_project_member,
    update_project,
)
from ._generated.api.provider_keys import (
    delete_named_provider_key,
    delete_provider_key,
    delete_provider_key_zdr,
    list_modal_environments,
    list_provider_keys,
    put_named_provider_key,
    put_provider_key,
    put_provider_key_zdr,
    reorder_provider_keys,
    update_named_provider_key,
    verify_named_provider_key,
    verify_provider_key,
)
from ._generated.api.provider_webhooks import create_e2b_webhook, delete_e2b_webhook, list_e2b_webhooks
from ._generated.api.sandboxes import (
    attach_exec,
    bulk_read_files,
    bulk_write_files,
    chmod_file,
    copy_file,
    create_mcp_token,
    create_sandbox,
    create_sandbox_network,
    create_snapshot,
    create_ssh_access,
    create_symlink,
    create_volume,
    delete_desktop_recording,
    delete_file,
    delete_sandbox,
    delete_sandbox_code_context,
    delete_sandbox_network,
    delete_snapshot,
    delete_volume,
    download_desktop_recording,
    download_file,
    download_sandbox_sidecar_file,
    exec_in_sandbox,
    exec_in_sandbox_sidecar,
    find_desktop_a11_y_nodes,
    find_in_files,
    fork_sandbox,
    fork_volume,
    get_desktop_a11_y_tree,
    get_desktop_info,
    get_desktop_screen,
    get_desktop_stream,
    get_exec,
    get_port,
    get_provider,
    get_provider_account_facts,
    get_sandbox,
    get_sandbox_logs,
    get_sandbox_metrics,
    get_sandbox_network,
    get_sandbox_sidecar,
    get_snapshot,
    get_volume,
    kill_exec,
    list_desktop_recordings,
    list_desktop_windows,
    list_exec_ports,
    list_files,
    list_providers,
    list_sandbox_code_contexts,
    list_sandbox_networks,
    list_sandbox_sidecars,
    list_sandboxes,
    list_snapshots,
    list_volumes,
    make_directory,
    mount_sandbox_snapshot,
    move_file,
    pause_sandbox,
    publish_port,
    recover_sandbox,
    reload_sandbox_volumes,
    replace_in_files,
    restart_sandbox_code_context,
    resume_sandbox,
    revoke_file_links,
    revoke_ssh_access,
    route_sandbox,
    run_desktop_a11_y_action,
    run_sandbox_code,
    search_file_contents,
    search_files,
    send_desktop_input,
    set_file_permissions,
    sign_file_link,
    start_desktop_recording,
    start_sandbox_sidecar,
    stat_file,
    stop_desktop_recording,
    terminate_sandbox_sidecar,
    unmount_sandbox_snapshot,
    unpublish_port,
    update_sandbox,
    upload_file,
    upload_sandbox_sidecar_file,
    watch_files,
    write_exec_stdin,
)
from ._generated.api.usage import get_generation, get_pricing, get_retention, get_usage, list_usage_requests
from ._generated.models import (
    AccessRequestCreate,
    AccessRequestReceived,
    Agent,
    AgentCredential,
    AgentCredentialList,
    AgentCredentialPut,
    AttachExecMode,
    AuditLogList,
    Budget,
    BudgetWrite,
    BuildContext,
    CallOutcome,
    CodeContextList,
    CodeRunRequest,
    CodeRunResult,
    CreatedKey,
    DesktopA11YActionRequest,
    DesktopA11YFindRequest,
    DesktopA11YFindResult,
    DesktopA11YTree,
    DesktopInfo,
    DesktopInput,
    DesktopRecording,
    DesktopRecordingList,
    DesktopRecordingStart,
    DesktopStream,
    DesktopWindowList,
    DownloadFileArchive,
    EgressSecret,
    EgressSecretList,
    EgressSecretPut,
    Exec,
    ExecAttach,
    ExecPortList,
    ExecRequest,
    ExecResult,
    FileBulkReadRequest,
    FileBulkReadResponse,
    FileBulkWriteRequest,
    FileBulkWriteResponse,
    FileContentSearchResult,
    FileCopyRequest,
    FileEntry,
    FileFindRequest,
    FileFindResult,
    FileLink,
    FileLinkRequest,
    FileLinkRevocation,
    FileList,
    FilePermissionsRequest,
    FileReplaceRequest,
    FileReplaceResult,
    FileSearchRequest,
    FileSearchResult,
    FileSymlinkRequest,
    GeminiModel,
    GeminiModelList,
    Generation,
    GenerationResponse,
    GetDesktopA11YTreeScope,
    GetImageBuildLogsProvider,
    GetSandboxLogsDirection,
    GetSandboxLogsStream,
    GetUsageBucket,
    GetUsageGroupBy,
    Image,
    ImageBuildLogList,
    ImageCreate,
    ImageList,
    Invite,
    InviteCreate,
    InviteLink,
    InviteList,
    Key,
    KeyCreate,
    KeyList,
    KeyRotate,
    KeyUpdate,
    ListKeysSource,
    ListUsageRequestsStatus,
    MCPGatewayToken,
    MCPSecret,
    MCPSecretList,
    MCPSecretPut,
    Me,
    Member,
    MemberList,
    Membership,
    MemberUpdate,
    ModalEnvironmentList,
    ModalEnvironmentsRequest,
    Model,
    ModelList,
    NamedProviderKeyWrite,
    PortAccess,
    PortPublishRequest,
    PricingTable,
    Project,
    ProjectCreate,
    ProjectList,
    ProjectMember,
    ProjectMemberList,
    ProjectUpdate,
    Provider,
    ProviderAccountFacts,
    ProviderKey,
    ProviderKeyList,
    ProviderKeyOrder,
    ProviderKeyOrderList,
    ProviderKeyUpdate,
    ProviderKeyWrite,
    ProviderKeyZDRAttestationWrite,
    ProviderList,
    ProviderSlug,
    ProviderTemplateCleanupRequest,
    ProviderTemplateCleanupResult,
    ProviderTemplateList,
    ProviderTemplateTagList,
    ProviderTemplateTagsAssignRequest,
    ProviderTemplateTagsAssignResult,
    ProviderTemplateTagsDeleteRequest,
    ProviderWebhookCreated,
    ProviderWebhookList,
    Retention,
    RotatedKey,
    Sandbox,
    SandboxBatch,
    SandboxCreate,
    SandboxFork,
    SandboxForkCreate,
    SandboxList,
    SandboxLogPage,
    SandboxMetrics,
    SandboxMountCreate,
    SandboxNetwork,
    SandboxNetworkCreate,
    SandboxNetworkList,
    SandboxRoute,
    SandboxSidecar,
    SandboxSidecarCreate,
    SandboxSidecarExec,
    SandboxSidecarExecResult,
    SandboxSidecarList,
    SandboxStatus,
    SandboxUpdate,
    Snapshot,
    SnapshotCreate,
    SnapshotList,
    SshAccess,
    SshAccessRequest,
    UploadFileArchive,
    UsageReport,
    UsageRequestList,
    UserPreferences,
    UserPreferencesWrite,
    Volume,
    VolumeCreate,
    VolumeFork,
    VolumeList,
    WriteExecStdinBody,
)
from ._generated.types import File
from ._retry import replay_safe

T = TypeVar("T")

# Seconds a call may take, unless the client or the call says otherwise.
DEFAULT_TIMEOUT = 60.0
# Seconds added to a wait the server holds a call for, so the client does not give up first.
WAIT_MARGIN = 30.0
# Seconds an upload, a download or a build context upload may take by default.
FILE_TRANSFER_TIMEOUT = 600.0
# The server's defaults for how long it holds a call: a sandbox create, an
# image create and a snapshot with ``wait``, and a command's ``timeout_seconds``.
SANDBOX_WAIT_SECONDS = 300
IMAGE_WAIT_SECONDS = 600
SNAPSHOT_WAIT_SECONDS = 600
EXEC_TIMEOUT_SECONDS = 600
# The longest the server holds a read of a background command (wait_seconds).
EXEC_WAIT_SECONDS = 60
# A sent value at least this long is redacted from the error text of its answer.
MIN_SENT_SECRET = 8

# The generated parsers read only this flag from the client they are given.
# The generated network client is not used and cannot be built (see
# scripts/stub_client.py).
_PARSER = SimpleNamespace(raise_on_unexpected_status=False)
_SEGMENT = re.compile(r"[A-Za-z0-9._:-]{1,256}")

AUTHORIZATION = "authorization"
IDEMPOTENCY_KEY = "idempotency-key"


class NotGiven:
    """The type of ``NOT_GIVEN``, the default of an argument where None has a
    meaning of its own.

    In ``keys.update`` and ``projects.update``, None sends null, which
    removes a limit, while leaving the argument out (``NOT_GIVEN``) sends
    nothing. For ``timeout``, None means no limit and ``NOT_GIVEN`` means the
    call's default: the client's ``timeout``, or a longer one for a call the
    server holds open (a command, a create with ``wait``, a file transfer).
    ``NOT_GIVEN`` is falsy.

    Example::

        client.keys.update(key_id, max_tokens=None)  # remove the token limit
        client.keys.update(key_id, name="ci")        # leave max_tokens as it is
    """

    def __bool__(self) -> bool:
        return False

    def __repr__(self) -> str:
        return "NOT_GIVEN"


NOT_GIVEN = NotGiven()
# A per-call ``timeout``: seconds, None for no limit, or NOT_GIVEN for the call's default.
Timeout = float | None | NotGiven


@dataclass(repr=False)
class Call(Generic[T]):
    """One request to send, and how to read its answer.

    ``repr`` is off: the fields hold credentials and request bodies.
    """

    method: str
    # The path below the base URL, such as ``/v1/sandboxes``. Checked by ``check_path``.
    path: str
    # Turns a bounded success answer into the result.
    parse: Callable[[httpx.Response], T]
    params: dict[str, Any] = field(default_factory=dict, repr=False)
    json: Any = field(default=None, repr=False)
    content: bytes | None = field(default=None, repr=False)
    headers: dict[str, str] = field(default_factory=dict, repr=False)
    # The call's own timeout, or NOT_GIVEN for the client's.
    timeout: float | None | NotGiven = NOT_GIVEN
    # The answer is returned open, for the caller to read: a command stream or a download to a file.
    stream: bool = False
    # A command stream's longest wait for the next bytes, or None for no limit.
    read_timeout: float | None = None
    # A file download: its body is bounded by max_download_bytes, not max_response_bytes.
    download: bool = False
    # False for the operations that need no credential: no Authorization header is sent.
    auth: bool = True
    # The caller's per-call max_retries, or None for the client's.
    max_retries: int | None = None
    # True when the SDK made the Idempotency-Key, which a session must not send.
    auto_idempotency: bool = False

    @property
    def safe(self) -> bool:
        """Whether the call may be sent again after an ambiguous failure (``_retry.replay_safe``)."""
        keyed = any(name.lower() == IDEMPOTENCY_KEY for name in self.headers)
        return replay_safe(self.method, self.path, self.json, idempotency_key=keyed)

    def drop_auto_idempotency(self) -> None:
        """Remove the Idempotency-Key the SDK made. The API refuses one on a
        session (400 ``header_invalid``); a key the caller passed stays."""
        if self.auto_idempotency:
            self.headers = {k: v for k, v in self.headers.items() if k.lower() != IDEMPOTENCY_KEY}
            self.auto_idempotency = False


def request_values(call: Call[Any]) -> tuple[str, ...]:
    """Every string of ``MIN_SENT_SECRET`` or more characters this request
    sent: body fields at any depth (provider credentials, registry
    passwords, env values, commands), header values and query values. An
    error built from the answer redacts each of them, since a server may
    echo what it was sent."""
    found: list[str] = []

    def walk(node: Any) -> None:
        if isinstance(node, str):
            if len(node) >= MIN_SENT_SECRET:
                found.append(node)
        elif isinstance(node, dict):
            for value in node.values():
                walk(value)
        elif isinstance(node, list | tuple):
            for value in node:
                walk(value)

    walk(call.json)
    walk([v for k, v in call.headers.items() if k.lower() not in ("accept", "content-type")])
    walk([str(v) for v in call.params.values()])
    return tuple(found)


def read_source(source: Any) -> bytes:
    """The bytes of an upload source: a binary file object, bytes-like data
    or text (sent as UTF-8). Every upload source is read here.

    Raises:
        MeadowError: the source could not be read. The message is fixed;
            the source's exception is on ``raw_error`` and is not chained.
    """
    try:
        data = source.read() if hasattr(source, "read") else source
        if isinstance(data, str):
            data = data.encode("utf-8")
        return bytes(data)
    except Exception as err:
        raise MeadowError("could not read the upload source", raw_error=err) from None


def check_id(value: str) -> bool:
    """True when an id may go into a URL path: 1 to 256 characters of
    letters, digits, ``.``, ``_``, ``:`` and ``-``, and not ``.`` or ``..``."""
    return value not in (".", "..") and _SEGMENT.fullmatch(value) is not None


def check_path(path: str) -> str:
    """``path``, after checking that no id in it could reach another route.

    The generated code encodes each id once with ``quote(id, safe="")``, so
    decoding a segment once gives back exactly the id the caller passed:
    that id is what ``check_id`` checks. An id with a slash, a percent sign,
    a space, a non-ASCII character or a control character fails.

    Raises:
        MeadowError: an id is invalid. No request is sent.
    """
    for segment in path.split("/")[1:]:
        try:
            raw = urllib.parse.unquote(segment, errors="strict")
        except UnicodeDecodeError:
            raw = ""
        if not check_id(raw):
            raise MeadowError("invalid id in the request path")
    return path


def check_headers(headers: Mapping[str, str] | None, option: str) -> dict[str, str]:
    """``headers`` as a dict.

    Args:
        headers: The caller's ``default_headers`` or ``extra_headers``.
        option: The option's name, for the error message.

    Raises:
        MeadowError: one of the headers is ``Authorization``. The client sets
            that header from its credential, and no option replaces it.
    """
    out = dict(headers or {})
    if any(name.strip().lower() == AUTHORIZATION for name in out):
        if option == "default_headers":
            raise MeadowError("default_headers cannot set Authorization: the client sends its own credential")
        raise MeadowError("extra_headers cannot set Authorization: the client sends its own credential")
    return out


def merge_headers(*layers: Mapping[str, str]) -> dict[str, str]:
    """The layers merged by header name, ignoring case. A later layer
    replaces an earlier one, so no header is sent twice."""
    out: dict[str, str] = {}
    names: dict[str, str] = {}
    for layer in layers:
        for name, value in layer.items():
            old = names.pop(name.lower(), None)
            if old is not None:
                del out[old]
            names[name.lower()] = name
            out[name] = str(value)
    return out


def check_max_retries(value: int) -> int:
    """``value`` when it is a whole number, 0 or more. The client and each
    call check ``max_retries`` with this."""
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise MeadowError("max_retries must be a whole number, 0 or more")
    return value


# A command stream's default longest quiet time. A server that sends
# keepalives sends one after 15 quiet seconds.
STREAM_IDLE_TIMEOUT = 120.0


def stream_idle_timeout(idle_timeout: float | None | NotGiven, timeout_seconds: Any) -> float | None:
    """The longest a command stream may send nothing. Left out, it is
    ``STREAM_IDLE_TIMEOUT``, or the command's ``timeout_seconds`` plus
    ``WAIT_MARGIN`` when that is given and longer: a server that sends no
    keepalives stays quiet until it kills the command. A server whose default
    ``timeout_seconds`` is longer than ``STREAM_IDLE_TIMEOUT`` sends keepalives,
    so the default does not count. None means no limit."""
    if isinstance(idle_timeout, NotGiven):
        valid = isinstance(timeout_seconds, int) and not isinstance(timeout_seconds, bool)
        if not valid:
            return STREAM_IDLE_TIMEOUT
        return max(STREAM_IDLE_TIMEOUT, float(timeout_seconds) + WAIT_MARGIN)
    if idle_timeout is None:
        return None
    return check_seconds(idle_timeout, "idle_timeout")


def check_seconds(value: float, option: str) -> float:
    """``value`` when it is a finite number of seconds above 0."""
    if isinstance(value, bool) or not isinstance(value, int | float) or not 0 < value < math.inf:
        raise MeadowError(safe_text(f"{option} must be a number of seconds above 0"))
    return value


def check_byte_limit(value: int, option: str) -> int:
    """``value`` when it is a whole number above 0."""
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise MeadowError(safe_text(f"{option} must be a whole number of bytes above 0"))
    return value


def per_call(call: Call[T], max_retries: int | None, extra_headers: Mapping[str, str] | None) -> Call[T]:
    """``call`` with the caller's per-call options applied.

    ``extra_headers`` replace the headers the SDK would send, with two
    exceptions: ``Authorization`` is refused, and an ``Idempotency-Key``
    from ``idempotency_key=`` wins. An ``Idempotency-Key`` in
    ``extra_headers`` is the caller's own key: it replaces one the SDK made,
    and the call may be replayed by it.

    Raises:
        MeadowError: ``max_retries`` is not a whole number of 0 or more, or
            ``extra_headers`` sets ``Authorization``.
    """
    if max_retries is not None:
        call.max_retries = check_max_retries(max_retries)
    extra = check_headers(extra_headers, "extra_headers")
    if extra:
        raw_key = any(name.lower() == IDEMPOTENCY_KEY for name in extra)
        if raw_key and call.auto_idempotency:
            call.auto_idempotency = False
            typed: dict[str, str] = {}
        else:
            typed = {k: v for k, v in call.headers.items() if k.lower() == IDEMPOTENCY_KEY}
        call.headers = merge_headers(call.headers, extra, typed)
    return call


def _call(
    kwargs: dict[str, Any],
    parse: Callable[[httpx.Response], T],
    *,
    timeout: Timeout,
    default_timeout: float | None | NotGiven = NOT_GIVEN,
    extra_body: Mapping[str, Any] | None = None,
    stream: bool = False,
    download: bool = False,
    auth: bool = True,
    auto_idempotency: bool = False,
    checked: bool = False,
) -> Call[T]:
    """The ``Call`` for the request a generated ``_get_kwargs`` describes.
    Every ``Call`` is built here, so every path goes through ``check_path``.

    Args:
        kwargs: What the generated ``_get_kwargs`` returned.
        parse: Reads the success answer.
        timeout: The caller's ``timeout``.
        default_timeout: The timeout when the caller gave none, in place of
            the client's. Calls the server holds open use a longer one.
        extra_body: Fields merged over the JSON body.
        checked: The caller has checked the path's ids itself, because one
            may hold an encoded slash (a model id). Only ``_model_path`` sets it.
    """
    body = kwargs.get("json")
    if extra_body:
        body = {**(body or {}), **extra_body}
    content = kwargs.get("content")
    if content is not None and not isinstance(content, bytes):
        content = read_source(content)
    headers = {k: str(v) for k, v in kwargs.get("headers", {}).items()}
    return Call(
        method=kwargs["method"].upper(),
        path=kwargs["url"] if checked else check_path(kwargs["url"]),
        parse=parse,
        params=dict(kwargs.get("params", {})),
        json=body,
        content=content,
        headers=headers,
        timeout=default_timeout if isinstance(timeout, NotGiven) else timeout,
        stream=stream,
        download=download,
        auth=auth,
        auto_idempotency=auto_idempotency,
    )


def parse_response(call: Call[T], response: httpx.Response, secret: Secrets = None) -> T:
    """The result of a bounded success answer. A model that comes back
    carries the answer's ``x-request-id`` as ``_request_id``.

    Raises:
        InvalidResponseError: the answer does not parse. It quotes nothing.
    """
    try:
        result = call.parse(response)
    except MeadowError:
        raise
    except Exception as err:
        raise InvalidResponseError(request=response.request, raw_error=err) from None
    if hasattr(result, "_request_id"):
        result._request_id = request_id(response, secret)
    return result


def request_id(response: httpx.Response, secret: Secrets = None) -> str | None:
    """The answer's ``x-request-id``, sanitized and bounded the way an
    error's ``request_id`` is, or None when it is missing."""
    return sanitize(response.headers.get("x-request-id"), secret, MAX_FIELD)


def _parser(module: Any, model: type[T]) -> Callable[[httpx.Response], T]:
    """Parse a success answer with the generated module and check that it is
    a ``model``. Anything else (an error model for a status the spec gives
    no success body, or None) fails, and ``parse_response`` turns that into
    InvalidResponseError."""

    def parse(response: httpx.Response) -> T:
        result = module._parse_response(client=_PARSER, response=response)
        if not isinstance(result, model):
            raise TypeError("the answer is not the model the spec names for it")
        return result

    return parse


def _maybe(module: Any, model: type[T]) -> Callable[[httpx.Response], T | None]:
    """``_parser`` for a call that answers 204 with no body or 202 with a ``model``."""
    inner = _parser(module, model)

    def parse(response: httpx.Response) -> T | None:
        return None if response.status_code == 204 else inner(response)

    return parse


def _none(_: httpx.Response) -> None:
    """The parser for a call that answers with no body."""
    return None


def _raw(response: httpx.Response) -> httpx.Response:
    """The parser for a stream: the open response itself."""
    return response


def _bytes(response: httpx.Response) -> bytes:
    """The parser for a file download."""
    return response.content


def _not_none(**values: Any) -> dict[str, Any]:
    """The values that are not None."""
    return {k: v for k, v in values.items() if v is not None}


def _idempotency(key: str | None) -> str:
    """The caller's Idempotency-Key, or a new UUID when none was passed.

    Raises:
        MeadowError: the key is empty. It is never replaced by a random one.
    """
    if key is None:
        return str(uuid.uuid4())
    if not key:
        raise MeadowError("idempotency_key must not be empty")
    return key


def _held_timeout(seconds: int | None, server_default: int) -> float:
    """The client timeout for a call the server holds open for ``seconds``
    (``server_default`` when None), plus ``WAIT_MARGIN``. A 0 is not
    replaced by the default."""
    return (server_default if seconds is None else seconds) + WAIT_MARGIN


def _send_wait_timeout_only_with_wait(kwargs: dict[str, Any], wait: bool) -> None:
    """The generated code always puts ``wait_timeout_seconds`` in the query
    of a create, with a default of its own. It means something only with
    ``wait``, so it is sent only then."""
    if not wait:
        kwargs["params"].pop("wait_timeout_seconds", None)


def _body(model: Any, values: Mapping[str, Any]) -> Any:
    """The generated request ``model`` from the values that are not None."""
    return model.from_dict(_not_none(**values))


def command_body(command: str | Sequence[str]) -> str | list[str]:
    """A command as the API takes it: a string runs through ``sh -c``, a list runs as given."""
    if isinstance(command, str):
        return command
    return list(command)


# Sandboxes


def sandboxes_create(
    *,
    body: Mapping[str, Any],
    wait: bool,
    wait_timeout_seconds: int | None,
    idempotency_key: str | None,
    timeout: Timeout,
    extra_body: Mapping[str, Any] | None,
) -> Call[Sandbox]:
    return _sandbox_create_call(
        _parser(create_sandbox, Sandbox),
        body=body,
        wait=wait,
        wait_timeout_seconds=wait_timeout_seconds,
        idempotency_key=idempotency_key,
        timeout=timeout,
        extra_body=extra_body,
    )


def sandboxes_create_batch(
    *,
    body: Mapping[str, Any],
    wait: bool,
    wait_timeout_seconds: int | None,
    idempotency_key: str | None,
    timeout: Timeout,
    extra_body: Mapping[str, Any] | None,
) -> Call[SandboxBatch]:
    """A create with ``count``: the answer is a batch. An answer with one
    sandbox in place of a batch is read as a batch of that one."""
    inner = _parser(create_sandbox, Sandbox | SandboxBatch)  # type: ignore[arg-type]

    def parse(response: httpx.Response) -> SandboxBatch:
        result = inner(response)
        if isinstance(result, Sandbox):
            return SandboxBatch.from_dict({"object": "list", "data": [{"index": 0, "sandbox": result.to_dict()}]})
        return cast(SandboxBatch, result)

    return _sandbox_create_call(
        parse,
        body=body,
        wait=wait,
        wait_timeout_seconds=wait_timeout_seconds,
        idempotency_key=idempotency_key,
        timeout=timeout,
        extra_body=extra_body,
    )


def _sandbox_create_call(
    parse: Callable[[httpx.Response], T],
    *,
    body: Mapping[str, Any],
    wait: bool,
    wait_timeout_seconds: int | None,
    idempotency_key: str | None,
    timeout: Timeout,
    extra_body: Mapping[str, Any] | None,
) -> Call[T]:
    kwargs = create_sandbox._get_kwargs(
        body=_body(SandboxCreate, body),
        wait=wait,
        idempotency_key=_idempotency(idempotency_key),
        **_not_none(wait_timeout_seconds=wait_timeout_seconds),
    )
    _send_wait_timeout_only_with_wait(kwargs, wait)
    held: float | NotGiven = _held_timeout(wait_timeout_seconds, SANDBOX_WAIT_SECONDS) if wait else NOT_GIVEN
    return _call(
        kwargs,
        parse,
        timeout=timeout,
        default_timeout=held,
        extra_body=extra_body,
        auto_idempotency=idempotency_key is None,
    )


def sandboxes_preview_route(
    *, body: Mapping[str, Any], timeout: Timeout, extra_body: Mapping[str, Any] | None
) -> Call[SandboxRoute]:
    kwargs = route_sandbox._get_kwargs(body=_body(SandboxCreate, body))
    return _call(kwargs, _parser(route_sandbox, SandboxRoute), timeout=timeout, extra_body=extra_body)


def sandboxes_list(
    *, status: str | None, label: Sequence[str] | None, limit: int | None, cursor: str | None, timeout: Timeout
) -> Call[SandboxList]:
    kwargs = list_sandboxes._get_kwargs(
        **_not_none(
            status=SandboxStatus(status) if status else None,
            label=list(label) if label is not None else None,
            limit=limit,
            cursor=cursor,
        )
    )
    return _call(kwargs, _parser(list_sandboxes, SandboxList), timeout=timeout)


def sandboxes_get(sandbox_id: str, *, timeout: Timeout) -> Call[Sandbox]:
    return _call(get_sandbox._get_kwargs(sandbox_id), _parser(get_sandbox, Sandbox), timeout=timeout)


def sandboxes_update(sandbox_id: str, *, network: Mapping[str, Any] | None, timeout: Timeout) -> Call[Sandbox]:
    # The API replaces the whole rule set and takes no null: ``{}`` is the
    # open network, which is what None asks for.
    body = SandboxUpdate.from_dict({"network": dict(network) if network is not None else {}})
    return _call(update_sandbox._get_kwargs(sandbox_id, body=body), _parser(update_sandbox, Sandbox), timeout=timeout)


def sandboxes_delete(sandbox_id: str, *, timeout: Timeout) -> Call[Sandbox | None]:
    return _call(delete_sandbox._get_kwargs(sandbox_id), _maybe(delete_sandbox, Sandbox), timeout=timeout)


def sandboxes_exec(
    sandbox_id: str,
    *,
    body: Mapping[str, Any],
    idempotency_key: str | None,
    timeout: Timeout,
    stream: bool = False,
    read_timeout: float | None = None,
) -> Call[Any]:
    """``POST /v1/sandboxes/{id}/exec`` in one of its three modes.

    - Wait (the default): the answer is an ``ExecResult``, and the client
      waits for the command's ``timeout_seconds`` plus ``WAIT_MARGIN``.
    - Background (``body["background"]``): the answer is an ``Exec``. It
      carries an ``Idempotency-Key``, made here when the caller passed
      none, so a retry cannot start the command twice. A session-token
      client drops a key made here (``Call.drop_auto_idempotency``), since
      the API refuses one on a session.
    - Stream (``stream=True``): the answer is the open event stream. It has
      no overall timeout; ``read_timeout`` bounds each wait for more bytes.
    """
    values = {**body, "stream": True} if stream else dict(body)
    background = bool(values.get("background"))
    key = _idempotency(idempotency_key) if background else idempotency_key
    kwargs = exec_in_sandbox._get_kwargs(
        sandbox_id, body=ExecRequest.from_dict(_not_none(**values)), **_not_none(idempotency_key=key)
    )
    if stream:
        kwargs.setdefault("headers", {})["Accept"] = "text/event-stream"
        call = _call(kwargs, _raw, timeout=timeout, default_timeout=None, stream=True)
        call.read_timeout = read_timeout
        return call
    if background:
        parse_exec = _parser(exec_in_sandbox, Exec)
        return _call(kwargs, parse_exec, timeout=timeout, auto_idempotency=idempotency_key is None)
    held = _held_timeout(values.get("timeout_seconds"), EXEC_TIMEOUT_SECONDS)
    return _call(kwargs, _parser(exec_in_sandbox, ExecResult), timeout=timeout, default_timeout=held)


def sandboxes_get_exec(
    sandbox_id: str,
    exec_id: str,
    *,
    stdout_offset: int | None,
    stderr_offset: int | None,
    wait_seconds: int | None,
    timeout: Timeout,
) -> Call[Exec]:
    kwargs = get_exec._get_kwargs(
        sandbox_id,
        exec_id,
        **_not_none(stdout_offset=stdout_offset, stderr_offset=stderr_offset, wait_seconds=wait_seconds),
    )
    return _call(
        kwargs,
        _parser(get_exec, Exec),
        timeout=timeout,
        # The server holds the read for up to wait_seconds before it answers.
        default_timeout=(wait_seconds or 0) + DEFAULT_TIMEOUT,
    )


def sandboxes_kill_exec(sandbox_id: str, exec_id: str, *, timeout: Timeout) -> Call[Exec]:
    return _call(kill_exec._get_kwargs(sandbox_id, exec_id), _parser(kill_exec, Exec), timeout=timeout)


def sandboxes_write_stdin(
    sandbox_id: str, exec_id: str, *, data: str, close: bool | None, timeout: Timeout
) -> Call[None]:
    body = WriteExecStdinBody.from_dict(_not_none(data=data, close=close))
    return _call(write_exec_stdin._get_kwargs(sandbox_id, exec_id, body=body), _none, timeout=timeout)


def sandboxes_pause(sandbox_id: str, *, timeout: Timeout) -> Call[Sandbox]:
    return _call(pause_sandbox._get_kwargs(sandbox_id), _parser(pause_sandbox, Sandbox), timeout=timeout)


def sandboxes_resume(sandbox_id: str, *, timeout: Timeout) -> Call[Sandbox]:
    return _call(resume_sandbox._get_kwargs(sandbox_id), _parser(resume_sandbox, Sandbox), timeout=timeout)


def sandboxes_snapshot(
    sandbox_id: str,
    *,
    body: Mapping[str, Any],
    wait: bool,
    wait_timeout_seconds: int | None,
    idempotency_key: str | None,
    timeout: Timeout,
) -> Call[Snapshot]:
    kwargs = create_snapshot._get_kwargs(
        sandbox_id,
        body=_body(SnapshotCreate, body),
        wait=wait,
        idempotency_key=_idempotency(idempotency_key),
        **_not_none(wait_timeout_seconds=wait_timeout_seconds),
    )
    _send_wait_timeout_only_with_wait(kwargs, wait)
    held = _held_timeout(wait_timeout_seconds, SNAPSHOT_WAIT_SECONDS) if wait else NOT_GIVEN
    return _call(
        kwargs,
        _parser(create_snapshot, Snapshot),
        timeout=timeout,
        default_timeout=held,
        auto_idempotency=idempotency_key is None,
    )


def sandboxes_get_desktop_screen(sandbox_id: str, *, timeout: Timeout) -> Call[bytes]:
    """``GET /v1/sandboxes/{id}/desktop/screen``. The generator writes no parser
    for its PNG answer, so the bytes are read here."""
    kwargs = get_desktop_screen._get_kwargs(sandbox_id)
    kwargs.setdefault("headers", {})["Accept"] = "image/png"
    return _call(kwargs, _bytes, timeout=timeout)


def sandboxes_get_desktop_stream(
    sandbox_id: str, *, ttl_seconds: int | None, view_only: bool | None, timeout: Timeout
) -> Call[DesktopStream]:
    given = _not_none(ttl_seconds=ttl_seconds, view_only=view_only)
    kwargs = get_desktop_stream._get_kwargs(sandbox_id, **given)
    # The generated code sends the spec's defaults for what was left out; the server applies its own.
    kwargs["params"] = {k: v for k, v in kwargs.get("params", {}).items() if k in given}
    return _call(kwargs, _parser(get_desktop_stream, DesktopStream), timeout=timeout)


def sandboxes_send_desktop_input(sandbox_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[None]:
    kwargs = send_desktop_input._get_kwargs(sandbox_id, body=_body(DesktopInput, body))
    return _call(kwargs, _none, timeout=timeout)


def sandboxes_get_port_access(sandbox_id: str, port: int, *, timeout: Timeout) -> Call[PortAccess]:
    return _call(get_port._get_kwargs(sandbox_id, check_port(port)), _parser(get_port, PortAccess), timeout=timeout)


def sandboxes_create_ssh(sandbox_id: str, *, ttl_seconds: int | None, timeout: Timeout) -> Call[SshAccess]:
    # No body unless a TTL is asked for: a body with ttl_seconds needs a feature flag.
    given = _not_none(ttl_seconds=ttl_seconds)
    kwargs = create_ssh_access._get_kwargs(sandbox_id, **({"body": SshAccessRequest.from_dict(given)} if given else {}))
    return _call(kwargs, _parser(create_ssh_access, SshAccess), timeout=timeout)


def sandboxes_revoke_ssh(sandbox_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(revoke_ssh_access._get_kwargs(sandbox_id), _none, timeout=timeout)


def sandboxes_upload_file(
    sandbox_id: str, *, path: str, data: bytes | str | Any, archive: str | None, timeout: Timeout
) -> Call[None]:
    # Read the source now, so a failing file object gives a fixed-message
    # error before any request is sent.
    payload = io.BytesIO(read_source(data))
    params: dict[str, Any] = {"body": File(payload=payload), "path": path}
    if archive:
        params["archive"] = UploadFileArchive(archive)
    kwargs = upload_file._get_kwargs(sandbox_id, **params)
    return _call(kwargs, _none, timeout=timeout, default_timeout=FILE_TRANSFER_TIMEOUT)


def sandboxes_download_file(
    sandbox_id: str, *, path: str, archive: str | None, timeout: Timeout, stream: bool = False
) -> Call[bytes]:
    params: dict[str, Any] = {"path": path}
    if archive:
        params["archive"] = DownloadFileArchive(archive)
    kwargs = download_file._get_kwargs(sandbox_id, **params)
    kwargs.setdefault("headers", {})["Accept"] = "application/octet-stream"
    return _call(kwargs, _bytes, timeout=timeout, default_timeout=FILE_TRANSFER_TIMEOUT, stream=stream, download=True)


def check_port(port: int) -> int:
    """``port`` when it is an integer from 1 to 65535."""
    if isinstance(port, bool) or not isinstance(port, int) or not 1 <= port <= 65535:
        raise MeadowError("port must be an integer from 1 to 65535")
    return port


def _given_params(kwargs: dict[str, Any], given: Mapping[str, Any]) -> dict[str, Any]:
    """``kwargs`` with only the query parameters in ``given`` and the ones
    the spec requires. The generated code sends the spec's default for a
    parameter that was left out; the server applies its own."""
    kwargs["params"] = {k: v for k, v in kwargs.get("params", {}).items() if k in given}
    return kwargs


# Sandbox files


def files_delete(sandbox_id: str, *, path: str, recursive: bool | None, timeout: Timeout) -> Call[None]:
    given = _not_none(path=path, recursive=recursive)
    kwargs = _given_params(delete_file._get_kwargs(sandbox_id, **given), given)
    return _call(kwargs, _none, timeout=timeout)


def files_list(
    sandbox_id: str, *, path: str, limit: int | None, cursor: str | None, timeout: Timeout
) -> Call[FileList]:
    given = _not_none(path=path, limit=limit, cursor=cursor)
    kwargs = _given_params(list_files._get_kwargs(sandbox_id, **given), given)
    return _call(kwargs, _parser(list_files, FileList), timeout=timeout)


def files_stat(sandbox_id: str, *, path: str, timeout: Timeout) -> Call[FileEntry]:
    return _call(stat_file._get_kwargs(sandbox_id, path=path), _parser(stat_file, FileEntry), timeout=timeout)


def files_move(sandbox_id: str, *, path: str, to: str, overwrite: bool | None, timeout: Timeout) -> Call[None]:
    given = _not_none(path=path, to=to, overwrite=overwrite)
    kwargs = _given_params(move_file._get_kwargs(sandbox_id, **given), given)
    return _call(kwargs, _none, timeout=timeout)


def files_mkdir(sandbox_id: str, *, path: str, timeout: Timeout) -> Call[None]:
    return _call(make_directory._get_kwargs(sandbox_id, path=path), _none, timeout=timeout)


def files_chmod(sandbox_id: str, *, path: str, mode: str, timeout: Timeout) -> Call[None]:
    return _call(chmod_file._get_kwargs(sandbox_id, path=path, mode=mode), _none, timeout=timeout)


def files_set_permissions(sandbox_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[None]:
    kwargs = set_file_permissions._get_kwargs(sandbox_id, body=_body(FilePermissionsRequest, body))
    return _call(kwargs, _none, timeout=timeout)


def files_symlink(sandbox_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[None]:
    kwargs = create_symlink._get_kwargs(sandbox_id, body=_body(FileSymlinkRequest, body))
    return _call(kwargs, _none, timeout=timeout)


def files_copy(sandbox_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[None]:
    kwargs = copy_file._get_kwargs(sandbox_id, body=_body(FileCopyRequest, body))
    return _call(kwargs, _none, timeout=timeout)


def files_search_contents(
    sandbox_id: str, *, path: str, query: str, limit: int | None, timeout: Timeout
) -> Call[FileContentSearchResult]:
    given = _not_none(path=path, query=query, limit=limit)
    kwargs = _given_params(search_file_contents._get_kwargs(sandbox_id, **given), given)
    return _call(kwargs, _parser(search_file_contents, FileContentSearchResult), timeout=timeout)


def files_search(sandbox_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[FileSearchResult]:
    kwargs = search_files._get_kwargs(sandbox_id, body=_body(FileSearchRequest, body))
    return _call(kwargs, _parser(search_files, FileSearchResult), timeout=timeout)


def files_find(sandbox_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[FileFindResult]:
    kwargs = find_in_files._get_kwargs(sandbox_id, body=_body(FileFindRequest, body))
    return _call(kwargs, _parser(find_in_files, FileFindResult), timeout=timeout)


def files_replace(sandbox_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[FileReplaceResult]:
    kwargs = replace_in_files._get_kwargs(sandbox_id, body=_body(FileReplaceRequest, body))
    return _call(kwargs, _parser(replace_in_files, FileReplaceResult), timeout=timeout)


def bulk_write_entry(path: str, data: bytes | str | Any) -> dict[str, str]:
    """One file of a bulk write: text goes as ``content``, anything else is
    read as bytes and goes as ``content_base64``."""
    if isinstance(data, str):
        return {"path": path, "content": data}
    return {"path": path, "content_base64": base64.b64encode(read_source(data)).decode("ascii")}


def files_write_many(
    sandbox_id: str, *, files: Mapping[str, bytes | str | Any], timeout: Timeout
) -> Call[FileBulkWriteResponse]:
    entries = [bulk_write_entry(path, data) for path, data in files.items()]
    kwargs = bulk_write_files._get_kwargs(sandbox_id, body=FileBulkWriteRequest.from_dict({"files": entries}))
    return _call(
        kwargs,
        _parser(bulk_write_files, FileBulkWriteResponse),
        timeout=timeout,
        default_timeout=FILE_TRANSFER_TIMEOUT,
    )


def files_read_many(sandbox_id: str, *, paths: Sequence[str], timeout: Timeout) -> Call[FileBulkReadResponse]:
    kwargs = bulk_read_files._get_kwargs(sandbox_id, body=FileBulkReadRequest(paths=list(paths)))
    return _call(
        kwargs,
        _parser(bulk_read_files, FileBulkReadResponse),
        timeout=timeout,
        default_timeout=FILE_TRANSFER_TIMEOUT,
    )


def files_sign_link(sandbox_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[FileLink]:
    kwargs = sign_file_link._get_kwargs(sandbox_id, body=_body(FileLinkRequest, body))
    return _call(kwargs, _parser(sign_file_link, FileLink), timeout=timeout)


def files_revoke_links(sandbox_id: str, *, timeout: Timeout) -> Call[FileLinkRevocation]:
    kwargs = revoke_file_links._get_kwargs(sandbox_id)
    return _call(kwargs, _parser(revoke_file_links, FileLinkRevocation), timeout=timeout)


def files_watch(
    sandbox_id: str, *, path: str, idle_timeout_seconds: int | None, read_timeout: float | None
) -> Call[httpx.Response]:
    """``GET .../files/watch``: a stream of server-sent events, returned open."""
    given = _not_none(path=path, idle_timeout_seconds=idle_timeout_seconds)
    kwargs = _given_params(watch_files._get_kwargs(sandbox_id, **given), given)
    kwargs.setdefault("headers", {})["Accept"] = "text/event-stream"
    call = _call(kwargs, _raw, timeout=None, stream=True)
    call.read_timeout = read_timeout
    return call


# Sandbox ports


def ports_publish(
    sandbox_id: str,
    port: int,
    *,
    ttl_seconds: int | None,
    cors_origins: Sequence[str] | None,
    timeout: Timeout,
) -> Call[PortAccess]:
    body = {"public": True, "ttl_seconds": ttl_seconds, "cors_origins": list(cors_origins) if cors_origins else None}
    kwargs = publish_port._get_kwargs(sandbox_id, check_port(port), body=_body(PortPublishRequest, body))
    return _call(kwargs, _parser(publish_port, PortAccess), timeout=timeout)


def ports_unpublish(sandbox_id: str, port: int, *, timeout: Timeout) -> Call[None]:
    return _call(unpublish_port._get_kwargs(sandbox_id, check_port(port)), _none, timeout=timeout)


def ports_list_for_exec(sandbox_id: str, exec_id: str, *, timeout: Timeout) -> Call[ExecPortList]:
    kwargs = list_exec_ports._get_kwargs(sandbox_id, exec_id)
    return _call(kwargs, _parser(list_exec_ports, ExecPortList), timeout=timeout)


# Snapshots


def snapshots_list(
    *, sandbox_id: str | None, limit: int | None, cursor: str | None, timeout: Timeout
) -> Call[SnapshotList]:
    kwargs = list_snapshots._get_kwargs(**_not_none(sandbox_id=sandbox_id, limit=limit, cursor=cursor))
    return _call(kwargs, _parser(list_snapshots, SnapshotList), timeout=timeout)


def snapshots_get(snapshot_id: str, *, timeout: Timeout) -> Call[Snapshot]:
    return _call(get_snapshot._get_kwargs(snapshot_id), _parser(get_snapshot, Snapshot), timeout=timeout)


def snapshots_delete(snapshot_id: str, *, timeout: Timeout) -> Call[Snapshot | None]:
    return _call(delete_snapshot._get_kwargs(snapshot_id), _maybe(delete_snapshot, Snapshot), timeout=timeout)


# Volumes


def volumes_create(*, name: str, idempotency_key: str | None, timeout: Timeout) -> Call[Volume]:
    kwargs = create_volume._get_kwargs(body=VolumeCreate(name=name), idempotency_key=_idempotency(idempotency_key))
    return _call(kwargs, _parser(create_volume, Volume), timeout=timeout, auto_idempotency=idempotency_key is None)


def volumes_list(*, limit: int | None, cursor: str | None, timeout: Timeout) -> Call[VolumeList]:
    kwargs = list_volumes._get_kwargs(**_not_none(limit=limit, cursor=cursor))
    return _call(kwargs, _parser(list_volumes, VolumeList), timeout=timeout)


def volumes_get(volume_id: str, *, timeout: Timeout) -> Call[Volume]:
    return _call(get_volume._get_kwargs(volume_id), _parser(get_volume, Volume), timeout=timeout)


def volumes_delete(volume_id: str, *, timeout: Timeout) -> Call[Volume | None]:
    return _call(delete_volume._get_kwargs(volume_id), _maybe(delete_volume, Volume), timeout=timeout)


# Providers


def _provider_body(body: Any) -> Any:
    """A provider as the API sends it, with ``configurations`` filled in as
    empty when it is left out. The spec requires the field and says it is
    empty for a provider whose ``access`` is ``not_allowed``; a server that
    leaves an empty list out must not make the whole answer fail to parse."""
    if isinstance(body, dict) and "configurations" not in body:
        return {**body, "configurations": []}
    return body


def _parse_provider_list(response: httpx.Response) -> ProviderList:
    """``GET /v1/providers``: ``{"providers": [...], "capabilities": [...]}``.
    A left-out ``capabilities`` or ``configurations`` reads as empty."""
    body = response.json()
    if not isinstance(body, dict):
        raise TypeError("the answer is not an object")
    providers = body.get("providers")
    if not isinstance(providers, list):
        raise TypeError("the answer has no providers list")
    fixed = {**body, "providers": [_provider_body(p) for p in providers]}
    fixed.setdefault("capabilities", [])
    return ProviderList.from_dict(fixed)


def _parse_provider(response: httpx.Response) -> Provider:
    return Provider.from_dict(_provider_body(response.json()))


def providers_list(*, timeout: Timeout) -> Call[ProviderList]:
    return _call(list_providers._get_kwargs(), _parse_provider_list, timeout=timeout)


def providers_get(provider: str, *, timeout: Timeout) -> Call[Provider]:
    return _call(get_provider._get_kwargs(provider), _parse_provider, timeout=timeout)


# Models

# A model id: a check_id segment that may also hold slashes, such as
# ``openrouter/meta-llama/llama-3.3-70b-instruct``. Sent with each slash as ``%2F``.
_MODEL_ID = re.compile(r"[A-Za-z0-9._:@-]+(?:/[A-Za-z0-9._:@-]+)*")


def _model_path(kwargs: dict[str, Any], model: str) -> dict[str, Any]:
    """``kwargs`` with a model id checked. The generated code puts it in the
    path with ``quote(model, safe="")``, so a slash goes as ``%2F``, as the
    API asks; ``check_path`` would refuse that, so it is checked here."""
    if not isinstance(model, str) or len(model) > 256 or not _MODEL_ID.fullmatch(model):
        raise MeadowError("invalid model id")
    if any(part in (".", "..") for part in model.split("/")):
        raise MeadowError("invalid model id")
    return kwargs


def models_list(*, timeout: Timeout) -> Call[ModelList]:
    return _call(list_models._get_kwargs(), _parser(list_models, ModelList), timeout=timeout)


def models_get(model: str, *, timeout: Timeout) -> Call[Model]:
    kwargs = _model_path(get_model._get_kwargs(model), model)
    return _call(kwargs, _parser(get_model, Model), timeout=timeout, checked=True)


def models_list_gemini(*, page_size: int | None, page_token: str | None, timeout: Timeout) -> Call[GeminiModelList]:
    kwargs = list_gemini_models._get_kwargs(**_not_none(page_size=page_size, page_token=page_token))
    return _call(kwargs, _parser(list_gemini_models, GeminiModelList), timeout=timeout)


def models_get_gemini(model: str, *, timeout: Timeout) -> Call[GeminiModel]:
    kwargs = _model_path(get_gemini_model._get_kwargs(model), model)
    return _call(kwargs, _parser(get_gemini_model, GeminiModel), timeout=timeout, checked=True)


# Images


def images_create(
    *,
    body: Mapping[str, Any],
    wait: bool,
    wait_timeout_seconds: int | None,
    idempotency_key: str | None,
    timeout: Timeout,
) -> Call[Image]:
    kwargs = create_image._get_kwargs(
        body=_body(ImageCreate, body),
        wait=wait,
        idempotency_key=_idempotency(idempotency_key),
        **_not_none(wait_timeout_seconds=wait_timeout_seconds),
    )
    _send_wait_timeout_only_with_wait(kwargs, wait)
    held = _held_timeout(wait_timeout_seconds, IMAGE_WAIT_SECONDS) if wait else NOT_GIVEN
    return _call(
        kwargs,
        _parser(create_image, Image),
        timeout=timeout,
        default_timeout=held,
        auto_idempotency=idempotency_key is None,
    )


def images_list(*, limit: int | None, cursor: str | None, timeout: Timeout) -> Call[ImageList]:
    kwargs = list_images._get_kwargs(**_not_none(limit=limit, cursor=cursor))
    return _call(kwargs, _parser(list_images, ImageList), timeout=timeout)


def images_get(image_id: str, *, timeout: Timeout) -> Call[Image]:
    return _call(get_image._get_kwargs(image_id), _parser(get_image, Image), timeout=timeout)


def images_delete(image_id: str, *, timeout: Timeout) -> Call[Image | None]:
    return _call(delete_image._get_kwargs(image_id), _maybe(delete_image, Image), timeout=timeout)


def images_create_build_context(data: bytes | Any, *, timeout: Timeout) -> Call[BuildContext]:
    """``POST /v1/build-contexts``. The generator skips this operation, because
    its body is a gzip stream, so the request is written here."""
    if not isinstance(data, bytes | bytearray):
        data = read_source(data)
    kwargs = {
        "method": "post",
        "url": "/v1/build-contexts",
        "content": bytes(data),
        "headers": {"Content-Type": "application/gzip"},
    }

    def parse(response: httpx.Response) -> BuildContext:
        return BuildContext.from_dict(response.json())

    return _call(kwargs, parse, timeout=timeout, default_timeout=FILE_TRANSFER_TIMEOUT)


# Projects


def projects_create(*, body: Mapping[str, Any], idempotency_key: str | None, timeout: Timeout) -> Call[Project]:
    kwargs = create_project._get_kwargs(body=_body(ProjectCreate, body), idempotency_key=_idempotency(idempotency_key))
    return _call(kwargs, _parser(create_project, Project), timeout=timeout, auto_idempotency=idempotency_key is None)


def projects_list(*, timeout: Timeout) -> Call[ProjectList]:
    return _call(list_projects._get_kwargs(), _parser(list_projects, ProjectList), timeout=timeout)


def projects_get(project_id: str, *, timeout: Timeout) -> Call[Project]:
    return _call(get_project._get_kwargs(project_id), _parser(get_project, Project), timeout=timeout)


def projects_update(project_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[Project]:
    kwargs = update_project._get_kwargs(project_id, body=ProjectUpdate.from_dict(dict(body)))
    return _call(kwargs, _parser(update_project, Project), timeout=timeout)


def projects_delete(project_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_project._get_kwargs(project_id), _none, timeout=timeout)


def projects_list_members(project_id: str, *, timeout: Timeout) -> Call[ProjectMemberList]:
    kwargs = list_project_members._get_kwargs(project_id)
    return _call(kwargs, _parser(list_project_members, ProjectMemberList), timeout=timeout)


def projects_add_member(project_id: str, user_id: str, *, timeout: Timeout) -> Call[ProjectMember]:
    kwargs = add_project_member._get_kwargs(project_id, user_id)
    return _call(kwargs, _parser(add_project_member, ProjectMember), timeout=timeout)


def projects_remove_member(project_id: str, user_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(remove_project_member._get_kwargs(project_id, user_id), _none, timeout=timeout)


# Keys


def keys_create(*, body: Mapping[str, Any], idempotency_key: str | None, timeout: Timeout) -> Call[CreatedKey]:
    kwargs = create_key._get_kwargs(body=_body(KeyCreate, body), idempotency_key=_idempotency(idempotency_key))
    return _call(kwargs, _parser(create_key, CreatedKey), timeout=timeout, auto_idempotency=idempotency_key is None)


def keys_list(
    *,
    limit: int | None,
    cursor: str | None,
    include_revoked: bool | None,
    include_expired: bool | None,
    source: str | None = None,
    timeout: Timeout,
) -> Call[KeyList]:
    values = _not_none(
        limit=limit,
        cursor=cursor,
        include_revoked=include_revoked,
        include_expired=include_expired,
        source=source,
    )
    if "source" in values:
        values["source"] = ListKeysSource(values["source"])
    kwargs = list_keys._get_kwargs(**values)
    return _call(kwargs, _parser(list_keys, KeyList), timeout=timeout)


def keys_get(key_id: str, *, timeout: Timeout) -> Call[Key]:
    return _call(get_key._get_kwargs(key_id), _parser(get_key, Key), timeout=timeout)


def keys_get_current(*, timeout: Timeout) -> Call[Key]:
    return _call(get_current_key._get_kwargs(), _parser(get_current_key, Key), timeout=timeout)


def keys_update(key_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[Key]:
    kwargs = update_key._get_kwargs(key_id, body=KeyUpdate.from_dict(dict(body)))
    return _call(kwargs, _parser(update_key, Key), timeout=timeout)


def keys_revoke(key_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(revoke_key._get_kwargs(key_id), _none, timeout=timeout)


def keys_rotate(
    key_id: str, *, grace_period_seconds: int | None, idempotency_key: str | None, timeout: Timeout
) -> Call[RotatedKey]:
    body = KeyRotate.from_dict(_not_none(grace_period_seconds=grace_period_seconds))
    kwargs = rotate_key._get_kwargs(key_id, body=body, idempotency_key=_idempotency(idempotency_key))
    return _call(kwargs, _parser(rotate_key, RotatedKey), timeout=timeout, auto_idempotency=idempotency_key is None)


# Budgets


def budgets_get(project_id: str | None, *, timeout: Timeout) -> Call[Budget]:
    if project_id is None:
        return _call(get_account_budget._get_kwargs(), _parser(get_account_budget, Budget), timeout=timeout)
    return _call(get_project_budget._get_kwargs(project_id), _parser(get_project_budget, Budget), timeout=timeout)


def budgets_set(project_id: str | None, *, body: Mapping[str, Any], timeout: Timeout) -> Call[Budget]:
    model = BudgetWrite.from_dict(dict(body))
    if project_id is None:
        return _call(put_account_budget._get_kwargs(body=model), _parser(put_account_budget, Budget), timeout=timeout)
    kwargs = put_project_budget._get_kwargs(project_id, body=model)
    return _call(kwargs, _parser(put_project_budget, Budget), timeout=timeout)


def budgets_delete(project_id: str | None, *, timeout: Timeout) -> Call[None]:
    if project_id is None:
        return _call(delete_account_budget._get_kwargs(), _none, timeout=timeout)
    return _call(delete_project_budget._get_kwargs(project_id), _none, timeout=timeout)


# Audit log


def audit_logs_list(*, query: Mapping[str, Any], timeout: Timeout) -> Call[AuditLogList]:
    values = _not_none(**query)
    if "type" in values:
        values["type_"] = values.pop("type")
    return _call(list_audit_logs._get_kwargs(**values), _parser(list_audit_logs, AuditLogList), timeout=timeout)


# Provider keys


def _provider(provider: str) -> ProviderSlug:
    """The provider slug, or MeadowError before any request for a value that
    is not one of the spec's slugs. The generated enum takes any string
    (scripts/open_enums.py), so the check is against its listed members."""
    if provider not in {slug.value for slug in ProviderSlug}:
        raise MeadowError("invalid id in the request path: not a known provider")
    return ProviderSlug(provider)


def provider_keys_list(*, timeout: Timeout) -> Call[ProviderKeyList]:
    return _call(list_provider_keys._get_kwargs(), _parser(list_provider_keys, ProviderKeyList), timeout=timeout)


def provider_keys_set(provider: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[ProviderKey]:
    kwargs = put_provider_key._get_kwargs(_provider(provider), body=_body(ProviderKeyWrite, body))
    return _call(kwargs, _parser(put_provider_key, ProviderKey), timeout=timeout)


def provider_keys_delete(provider: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_provider_key._get_kwargs(_provider(provider)), _none, timeout=timeout)


def provider_keys_verify(provider: str, *, timeout: Timeout) -> Call[ProviderKey]:
    kwargs = verify_provider_key._get_kwargs(_provider(provider))
    return _call(kwargs, _parser(verify_provider_key, ProviderKey), timeout=timeout)


def provider_keys_set_key(provider: str, name: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[ProviderKey]:
    kwargs = put_named_provider_key._get_kwargs(
        _provider(provider), name, body=NamedProviderKeyWrite.from_dict(dict(body))
    )
    return _call(kwargs, _parser(put_named_provider_key, ProviderKey), timeout=timeout)


def provider_keys_update_key(
    provider: str, name: str, *, body: Mapping[str, Any], timeout: Timeout
) -> Call[ProviderKey]:
    kwargs = update_named_provider_key._get_kwargs(
        _provider(provider), name, body=ProviderKeyUpdate.from_dict(dict(body))
    )
    return _call(kwargs, _parser(update_named_provider_key, ProviderKey), timeout=timeout)


def provider_keys_delete_key(provider: str, name: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_named_provider_key._get_kwargs(_provider(provider), name), _none, timeout=timeout)


def provider_keys_verify_key(provider: str, name: str, *, timeout: Timeout) -> Call[ProviderKey]:
    kwargs = verify_named_provider_key._get_kwargs(_provider(provider), name)
    return _call(kwargs, _parser(verify_named_provider_key, ProviderKey), timeout=timeout)


def provider_keys_reorder(provider: str, names: Sequence[str], *, timeout: Timeout) -> Call[ProviderKeyOrderList]:
    kwargs = reorder_provider_keys._get_kwargs(_provider(provider), body=ProviderKeyOrder(order=list(names)))
    return _call(kwargs, _parser(reorder_provider_keys, ProviderKeyOrderList), timeout=timeout)


def provider_keys_list_modal_environments(
    *, token_id: str, token_secret: str, timeout: Timeout
) -> Call[ModalEnvironmentList]:
    body = ModalEnvironmentsRequest(token_id=token_id, token_secret=token_secret)
    kwargs = list_modal_environments._get_kwargs(body=body)
    return _call(kwargs, _parser(list_modal_environments, ModalEnvironmentList), timeout=timeout)


# Agent sign-ins


def agent_credentials_list(*, timeout: Timeout) -> Call[AgentCredentialList]:
    kwargs = list_agent_credentials._get_kwargs()
    return _call(kwargs, _parser(list_agent_credentials, AgentCredentialList), timeout=timeout)


def agent_credentials_put(agent: str, name: str | None, *, credential: str, timeout: Timeout) -> Call[AgentCredential]:
    body = AgentCredentialPut(credential=credential)
    if name is None:
        kwargs = put_agent_credential._get_kwargs(Agent(agent), body=body)
        return _call(kwargs, _parser(put_agent_credential, AgentCredential), timeout=timeout)
    kwargs = put_named_agent_credential._get_kwargs(Agent(agent), name, body=body)
    return _call(kwargs, _parser(put_named_agent_credential, AgentCredential), timeout=timeout)


def agent_credentials_delete(agent: str, name: str | None, *, timeout: Timeout) -> Call[None]:
    if name is None:
        return _call(delete_agent_credential._get_kwargs(Agent(agent)), _none, timeout=timeout)
    return _call(delete_named_agent_credential._get_kwargs(Agent(agent), name), _none, timeout=timeout)


# Usage


def usage_get(*, query: Mapping[str, Any], timeout: Timeout) -> Call[UsageReport]:
    values = _not_none(**query)
    if "bucket" in values:
        values["bucket"] = GetUsageBucket(values["bucket"])
    if "group_by" in values:
        values["group_by"] = GetUsageGroupBy(values["group_by"])
    return _call(get_usage._get_kwargs(**values), _parser(get_usage, UsageReport), timeout=timeout)


def usage_list_requests(*, query: Mapping[str, Any], timeout: Timeout) -> Call[UsageRequestList]:
    values = _not_none(**query)
    if "status" in values:
        values["status"] = ListUsageRequestsStatus(values["status"])
    if "outcome" in values:
        values["outcome"] = CallOutcome(values["outcome"])
    kwargs = list_usage_requests._get_kwargs(**values)
    return _call(kwargs, _parser(list_usage_requests, UsageRequestList), timeout=timeout)


def usage_get_pricing(*, timeout: Timeout) -> Call[PricingTable]:
    # Public: it needs no credential, so none is sent.
    return _call(get_pricing._get_kwargs(), _parser(get_pricing, PricingTable), timeout=timeout, auth=False)


def usage_get_retention(*, timeout: Timeout) -> Call[Retention]:
    return _call(get_retention._get_kwargs(), _parser(get_retention, Retention), timeout=timeout)


def usage_get_generation(generation_id: str, *, timeout: Timeout) -> Call[Generation]:
    # The answer is {"data": Generation} and holds nothing else, so the call
    # returns the Generation, which then carries the request id.
    parse = _parser(get_generation, GenerationResponse)
    return _call(get_generation._get_kwargs(id=generation_id), lambda r: parse(r).data, timeout=timeout)


# People: the account's members, its invites, the signed-in person, and access requests


def members_list(*, timeout: Timeout) -> Call[MemberList]:
    return _call(list_members._get_kwargs(), _parser(list_members, MemberList), timeout=timeout)


def members_update(user_id: str, *, role: str, timeout: Timeout) -> Call[Member]:
    kwargs = update_member._get_kwargs(user_id, body=MemberUpdate.from_dict({"role": role}))
    return _call(kwargs, _parser(update_member, Member), timeout=timeout)


def members_remove(user_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(remove_member._get_kwargs(user_id), _none, timeout=timeout)


def invites_list(*, timeout: Timeout) -> Call[InviteList]:
    return _call(list_invites._get_kwargs(), _parser(list_invites, InviteList), timeout=timeout)


def invites_create(*, email: str, role: str, timeout: Timeout) -> Call[Invite]:
    kwargs = create_invite._get_kwargs(body=InviteCreate.from_dict({"email": email, "role": role}))
    return _call(kwargs, _parser(create_invite, Invite), timeout=timeout)


def invites_revoke(invite_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(revoke_invite._get_kwargs(invite_id), _none, timeout=timeout)


def invites_resend(invite_id: str, *, timeout: Timeout) -> Call[Invite]:
    return _call(resend_invite._get_kwargs(invite_id), _parser(resend_invite, Invite), timeout=timeout)


def invites_accept(invite_id: str, *, timeout: Timeout) -> Call[Membership]:
    return _call(accept_invite._get_kwargs(invite_id), _parser(accept_invite, Membership), timeout=timeout)


def invites_get_link(token: str, *, timeout: Timeout) -> Call[InviteLink]:
    # Public: it needs no credential, so none is sent.
    kwargs = get_invite_link._get_kwargs(token)
    return _call(kwargs, _parser(get_invite_link, InviteLink), timeout=timeout, auth=False)


def me_get(*, timeout: Timeout) -> Call[Me]:
    return _call(get_me._get_kwargs(), _parser(get_me, Me), timeout=timeout)


def me_get_preferences(*, timeout: Timeout) -> Call[UserPreferences]:
    return _call(get_my_preferences._get_kwargs(), _parser(get_my_preferences, UserPreferences), timeout=timeout)


def me_set_preferences(*, home_layout: Mapping[str, Any], timeout: Timeout) -> Call[UserPreferences]:
    body = UserPreferencesWrite.from_dict({"home_layout": dict(home_layout)})
    kwargs = put_my_preferences._get_kwargs(body=body)
    return _call(kwargs, _parser(put_my_preferences, UserPreferences), timeout=timeout)


def access_requests_create(*, body: Mapping[str, Any], timeout: Timeout) -> Call[AccessRequestReceived]:
    # Public: it needs no credential, so none is sent.
    kwargs = create_access_request._get_kwargs(body=AccessRequestCreate.from_dict(dict(body)))
    return _call(kwargs, _parser(create_access_request, AccessRequestReceived), timeout=timeout, auth=False)


__all__ = ["NOT_GIVEN", "NotGiven", "Call"]


def _times(kwargs: dict[str, Any], **values: Any) -> dict[str, Any]:
    """``kwargs`` with each time in ``values`` put in the query as an ISO 8601
    string. A string passes through; None is left out. The generated code
    takes only a datetime."""
    for name, value in values.items():
        if value is not None:
            kwargs.setdefault("params", {})[name] = value.isoformat() if hasattr(value, "isoformat") else value
    return kwargs


# The longest the server holds a volume reload (Modal), and the default
# ``timeout_seconds`` of a code run and of a sidecar command.
RELOAD_WAIT_SECONDS = 55
CODE_TIMEOUT_SECONDS = 60
SIDECAR_EXEC_TIMEOUT_SECONDS = 60


# More calls on one sandbox


def sandboxes_recover(sandbox_id: str, *, timeout: Timeout) -> Call[Sandbox]:
    return _call(recover_sandbox._get_kwargs(sandbox_id), _parser(recover_sandbox, Sandbox), timeout=timeout)


def sandboxes_fork(
    sandbox_id: str,
    *,
    body: Mapping[str, Any],
    wait: bool,
    wait_timeout_seconds: int | None,
    idempotency_key: str | None,
    timeout: Timeout,
) -> Call[SandboxFork]:
    kwargs = fork_sandbox._get_kwargs(
        sandbox_id,
        body=_body(SandboxForkCreate, body),
        wait=wait,
        idempotency_key=_idempotency(idempotency_key),
        **_not_none(wait_timeout_seconds=wait_timeout_seconds),
    )
    _send_wait_timeout_only_with_wait(kwargs, wait)
    held = _held_timeout(wait_timeout_seconds, SANDBOX_WAIT_SECONDS) if wait else NOT_GIVEN
    return _call(
        kwargs,
        _parser(fork_sandbox, SandboxFork),
        timeout=timeout,
        default_timeout=held,
        auto_idempotency=idempotency_key is None,
    )


def sandboxes_attach_exec(sandbox_id: str, exec_id: str, *, mode: str | None, timeout: Timeout) -> Call[ExecAttach]:
    given = _not_none(mode=AttachExecMode(mode) if mode else None)
    kwargs = _given_params(attach_exec._get_kwargs(sandbox_id, exec_id, **given), given)
    return _call(kwargs, _parser(attach_exec, ExecAttach), timeout=timeout)


def sandboxes_create_mcp_token(sandbox_id: str, *, timeout: Timeout) -> Call[MCPGatewayToken]:
    kwargs = create_mcp_token._get_kwargs(sandbox_id)
    return _call(kwargs, _parser(create_mcp_token, MCPGatewayToken), timeout=timeout)


def sandboxes_reload_volumes(sandbox_id: str, *, timeout: Timeout) -> Call[None]:
    kwargs = reload_sandbox_volumes._get_kwargs(sandbox_id)
    return _call(kwargs, _none, timeout=timeout, default_timeout=RELOAD_WAIT_SECONDS + WAIT_MARGIN)


# Sandbox code


def code_run(
    sandbox_id: str,
    *,
    body: Mapping[str, Any],
    timeout: Timeout,
    stream: bool = False,
    read_timeout: float | None = None,
) -> Call[Any]:
    """``POST .../code``. Wait mode answers a ``CodeRunResult``; stream mode
    (``stream=True``) answers the open event stream."""
    values = {**body, "stream": True} if stream else dict(body)
    kwargs = run_sandbox_code._get_kwargs(sandbox_id, body=_body(CodeRunRequest, values))
    if stream:
        kwargs.setdefault("headers", {})["Accept"] = "text/event-stream"
        call = _call(kwargs, _raw, timeout=timeout, default_timeout=None, stream=True)
        call.read_timeout = read_timeout
        return call
    held = _held_timeout(values.get("timeout_seconds"), CODE_TIMEOUT_SECONDS)
    return _call(kwargs, _parser(run_sandbox_code, CodeRunResult), timeout=timeout, default_timeout=held)


def code_list_contexts(sandbox_id: str, *, timeout: Timeout) -> Call[CodeContextList]:
    kwargs = list_sandbox_code_contexts._get_kwargs(sandbox_id)
    return _call(kwargs, _parser(list_sandbox_code_contexts, CodeContextList), timeout=timeout)


def code_delete_context(sandbox_id: str, context_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_sandbox_code_context._get_kwargs(sandbox_id, context_id), _none, timeout=timeout)


def code_restart_context(sandbox_id: str, context_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(restart_sandbox_code_context._get_kwargs(sandbox_id, context_id), _none, timeout=timeout)


# Sandbox desktop: its displays and windows, accessibility, and recordings


def desktop_get_info(sandbox_id: str, *, timeout: Timeout) -> Call[DesktopInfo]:
    return _call(get_desktop_info._get_kwargs(sandbox_id), _parser(get_desktop_info, DesktopInfo), timeout=timeout)


def desktop_list_windows(sandbox_id: str, *, application: str | None, timeout: Timeout) -> Call[DesktopWindowList]:
    kwargs = list_desktop_windows._get_kwargs(sandbox_id, **_not_none(application=application))
    return _call(kwargs, _parser(list_desktop_windows, DesktopWindowList), timeout=timeout)


def a11y_get_tree(
    sandbox_id: str, *, scope: str | None, pid: int | None, max_depth: int | None, timeout: Timeout
) -> Call[DesktopA11YTree]:
    given = _not_none(scope=GetDesktopA11YTreeScope(scope) if scope else None, pid=pid, max_depth=max_depth)
    kwargs = get_desktop_a11_y_tree._get_kwargs(sandbox_id, **given)
    return _call(kwargs, _parser(get_desktop_a11_y_tree, DesktopA11YTree), timeout=timeout)


def a11y_find(sandbox_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[DesktopA11YFindResult]:
    kwargs = find_desktop_a11_y_nodes._get_kwargs(sandbox_id, body=_body(DesktopA11YFindRequest, body))
    return _call(kwargs, _parser(find_desktop_a11_y_nodes, DesktopA11YFindResult), timeout=timeout)


def a11y_run_action(sandbox_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[None]:
    kwargs = run_desktop_a11_y_action._get_kwargs(sandbox_id, body=_body(DesktopA11YActionRequest, body))
    return _call(kwargs, _none, timeout=timeout)


def recordings_list(sandbox_id: str, *, timeout: Timeout) -> Call[DesktopRecordingList]:
    kwargs = list_desktop_recordings._get_kwargs(sandbox_id)
    return _call(kwargs, _parser(list_desktop_recordings, DesktopRecordingList), timeout=timeout)


def recordings_start(sandbox_id: str, *, label: str | None, timeout: Timeout) -> Call[DesktopRecording]:
    kwargs = start_desktop_recording._get_kwargs(sandbox_id, body=_body(DesktopRecordingStart, {"label": label}))
    return _call(kwargs, _parser(start_desktop_recording, DesktopRecording), timeout=timeout)


def recordings_stop(sandbox_id: str, recording_id: str, *, timeout: Timeout) -> Call[DesktopRecording]:
    kwargs = stop_desktop_recording._get_kwargs(sandbox_id, recording_id)
    return _call(kwargs, _parser(stop_desktop_recording, DesktopRecording), timeout=timeout)


def recordings_delete(sandbox_id: str, recording_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_desktop_recording._get_kwargs(sandbox_id, recording_id), _none, timeout=timeout)


def recordings_download(sandbox_id: str, recording_id: str, *, timeout: Timeout, stream: bool = False) -> Call[bytes]:
    """The recording's video. The generator writes no parser for an
    ``video/mp4`` answer, so the bytes are read here."""
    kwargs = download_desktop_recording._get_kwargs(sandbox_id, recording_id)
    kwargs.setdefault("headers", {})["Accept"] = "video/mp4"
    return _call(kwargs, _bytes, timeout=timeout, default_timeout=FILE_TRANSFER_TIMEOUT, stream=stream, download=True)


# Sandbox logs and metrics


def logs_list(sandbox_id: str, *, query: Mapping[str, Any], timeout: Timeout) -> Call[SandboxLogPage]:
    given = _not_none(**query)
    if "stream" in given:
        given["stream"] = GetSandboxLogsStream(given["stream"])
    if "direction" in given:
        given["direction"] = GetSandboxLogsDirection(given["direction"])
    kwargs = _given_params(get_sandbox_logs._get_kwargs(sandbox_id, **given), given)
    return _call(kwargs, _parser(get_sandbox_logs, SandboxLogPage), timeout=timeout)


def metrics_get(sandbox_id: str, *, start: Any, end: Any, timeout: Timeout) -> Call[SandboxMetrics]:
    kwargs = _times(get_sandbox_metrics._get_kwargs(sandbox_id), start=start, end=end)
    return _call(kwargs, _parser(get_sandbox_metrics, SandboxMetrics), timeout=timeout)


# Sandbox mounts


def mounts_add(sandbox_id: str, *, path: str, snapshot_id: str | None, timeout: Timeout) -> Call[None]:
    body = _body(SandboxMountCreate, {"path": path, "snapshot_id": snapshot_id})
    return _call(mount_sandbox_snapshot._get_kwargs(sandbox_id, body=body), _none, timeout=timeout)


def mounts_remove(sandbox_id: str, *, path: str, timeout: Timeout) -> Call[None]:
    return _call(unmount_sandbox_snapshot._get_kwargs(sandbox_id, path=path), _none, timeout=timeout)


# Sandbox sidecars


def sidecars_list(sandbox_id: str, *, timeout: Timeout) -> Call[SandboxSidecarList]:
    kwargs = list_sandbox_sidecars._get_kwargs(sandbox_id)
    return _call(kwargs, _parser(list_sandbox_sidecars, SandboxSidecarList), timeout=timeout)


def sidecars_start(sandbox_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[SandboxSidecar]:
    kwargs = start_sandbox_sidecar._get_kwargs(sandbox_id, body=_body(SandboxSidecarCreate, body))
    return _call(kwargs, _parser(start_sandbox_sidecar, SandboxSidecar), timeout=timeout)


def sidecars_get(sandbox_id: str, name: str, *, timeout: Timeout) -> Call[SandboxSidecar]:
    kwargs = get_sandbox_sidecar._get_kwargs(sandbox_id, name)
    return _call(kwargs, _parser(get_sandbox_sidecar, SandboxSidecar), timeout=timeout)


def sidecars_terminate(sandbox_id: str, name: str, *, timeout: Timeout) -> Call[None]:
    return _call(terminate_sandbox_sidecar._get_kwargs(sandbox_id, name), _none, timeout=timeout)


def sidecars_exec(
    sandbox_id: str, name: str, *, body: Mapping[str, Any], timeout: Timeout
) -> Call[SandboxSidecarExecResult]:
    kwargs = exec_in_sandbox_sidecar._get_kwargs(sandbox_id, name, body=_body(SandboxSidecarExec, body))
    held = _held_timeout(body.get("timeout_seconds"), SIDECAR_EXEC_TIMEOUT_SECONDS)
    return _call(
        kwargs, _parser(exec_in_sandbox_sidecar, SandboxSidecarExecResult), timeout=timeout, default_timeout=held
    )


def sidecars_read_file(sandbox_id: str, name: str, *, path: str, timeout: Timeout) -> Call[bytes]:
    kwargs = download_sandbox_sidecar_file._get_kwargs(sandbox_id, name, path=path)
    kwargs.setdefault("headers", {})["Accept"] = "application/octet-stream"
    return _call(kwargs, _bytes, timeout=timeout, default_timeout=FILE_TRANSFER_TIMEOUT, download=True)


def sidecars_write_file(
    sandbox_id: str, name: str, *, path: str, data: bytes | str | Any, timeout: Timeout
) -> Call[None]:
    payload = io.BytesIO(read_source(data))
    kwargs = upload_sandbox_sidecar_file._get_kwargs(sandbox_id, name, body=File(payload=payload), path=path)
    return _call(kwargs, _none, timeout=timeout, default_timeout=FILE_TRANSFER_TIMEOUT)


# Volumes, more


def volumes_fork(volume_id: str, *, name: str, idempotency_key: str | None, timeout: Timeout) -> Call[Volume]:
    kwargs = fork_volume._get_kwargs(
        volume_id, body=VolumeFork(name=name), idempotency_key=_idempotency(idempotency_key)
    )
    return _call(kwargs, _parser(fork_volume, Volume), timeout=timeout, auto_idempotency=idempotency_key is None)


# Providers, more: account facts and templates


def providers_get_account(
    provider: str, *, region: str | None, start: Any, end: Any, timeout: Timeout
) -> Call[ProviderAccountFacts]:
    kwargs = get_provider_account_facts._get_kwargs(provider, **_not_none(region=region))
    kwargs = _times(kwargs, start=start, end=end)
    return _call(kwargs, _parser(get_provider_account_facts, ProviderAccountFacts), timeout=timeout)


def templates_list(provider: str, *, meadow_only: bool | None, timeout: Timeout) -> Call[ProviderTemplateList]:
    given = _not_none(meadow_only=meadow_only)
    kwargs = _given_params(list_provider_templates._get_kwargs(provider, **given), given)
    return _call(kwargs, _parser(list_provider_templates, ProviderTemplateList), timeout=timeout)


def templates_cleanup(
    provider: str, *, body: Mapping[str, Any], timeout: Timeout
) -> Call[ProviderTemplateCleanupResult]:
    kwargs = cleanup_provider_templates._get_kwargs(provider, body=_body(ProviderTemplateCleanupRequest, body))
    return _call(kwargs, _parser(cleanup_provider_templates, ProviderTemplateCleanupResult), timeout=timeout)


def templates_list_tags(provider: str, *, template: str, timeout: Timeout) -> Call[ProviderTemplateTagList]:
    kwargs = list_provider_template_tags._get_kwargs(provider, template=template)
    return _call(kwargs, _parser(list_provider_template_tags, ProviderTemplateTagList), timeout=timeout)


def templates_assign_tags(
    provider: str, *, target: str, tags: Sequence[str], timeout: Timeout
) -> Call[ProviderTemplateTagsAssignResult]:
    body = ProviderTemplateTagsAssignRequest(target=target, tags=list(tags))
    kwargs = assign_provider_template_tags._get_kwargs(provider, body=body)
    return _call(kwargs, _parser(assign_provider_template_tags, ProviderTemplateTagsAssignResult), timeout=timeout)


def templates_delete_tags(provider: str, *, template: str, tags: Sequence[str], timeout: Timeout) -> Call[None]:
    body = ProviderTemplateTagsDeleteRequest(template=template, tags=list(tags))
    return _call(delete_provider_template_tags._get_kwargs(provider, body=body), _none, timeout=timeout)


# Images, more


def images_get_build_logs(
    image_id: str, provider: str, *, limit: int | None, timeout: Timeout
) -> Call[ImageBuildLogList]:
    given = _not_none(limit=limit)
    kwargs = get_image_build_logs._get_kwargs(image_id, GetImageBuildLogsProvider(provider), **given)
    kwargs = _given_params(kwargs, given)
    return _call(kwargs, _parser(get_image_build_logs, ImageBuildLogList), timeout=timeout)


# Private networks


def networks_create(*, body: Mapping[str, Any], timeout: Timeout) -> Call[SandboxNetwork]:
    kwargs = create_sandbox_network._get_kwargs(body=_body(SandboxNetworkCreate, body))
    return _call(kwargs, _parser(create_sandbox_network, SandboxNetwork), timeout=timeout)


def networks_list(*, timeout: Timeout) -> Call[SandboxNetworkList]:
    kwargs = list_sandbox_networks._get_kwargs()
    return _call(kwargs, _parser(list_sandbox_networks, SandboxNetworkList), timeout=timeout)


def networks_get(network_id: str, *, timeout: Timeout) -> Call[SandboxNetwork]:
    kwargs = get_sandbox_network._get_kwargs(network_id)
    return _call(kwargs, _parser(get_sandbox_network, SandboxNetwork), timeout=timeout)


def networks_delete(network_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_sandbox_network._get_kwargs(network_id), _none, timeout=timeout)


# Egress secrets and MCP secrets


def egress_secrets_list(*, timeout: Timeout) -> Call[EgressSecretList]:
    kwargs = list_egress_secrets._get_kwargs()
    return _call(kwargs, _parser(list_egress_secrets, EgressSecretList), timeout=timeout)


def egress_secrets_set(name: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[EgressSecret]:
    kwargs = put_egress_secret._get_kwargs(name, body=_body(EgressSecretPut, body))
    return _call(kwargs, _parser(put_egress_secret, EgressSecret), timeout=timeout)


def egress_secrets_delete(name: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_egress_secret._get_kwargs(name), _none, timeout=timeout)


def mcp_secrets_list(*, timeout: Timeout) -> Call[MCPSecretList]:
    return _call(list_mcp_secrets._get_kwargs(), _parser(list_mcp_secrets, MCPSecretList), timeout=timeout)


def mcp_secrets_set(name: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[MCPSecret]:
    kwargs = put_mcp_secret._get_kwargs(name, body=_body(MCPSecretPut, body))
    return _call(kwargs, _parser(put_mcp_secret, MCPSecret), timeout=timeout)


def mcp_secrets_delete(name: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_mcp_secret._get_kwargs(name), _none, timeout=timeout)


# E2B webhook receivers


def e2b_webhooks_list(*, timeout: Timeout) -> Call[ProviderWebhookList]:
    return _call(list_e2b_webhooks._get_kwargs(), _parser(list_e2b_webhooks, ProviderWebhookList), timeout=timeout)


def e2b_webhooks_create(*, timeout: Timeout) -> Call[ProviderWebhookCreated]:
    kwargs = create_e2b_webhook._get_kwargs()
    return _call(kwargs, _parser(create_e2b_webhook, ProviderWebhookCreated), timeout=timeout)


def e2b_webhooks_delete(webhook_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_e2b_webhook._get_kwargs(webhook_id), _none, timeout=timeout)


# Provider keys: zero data retention attestations


def provider_keys_set_zdr(provider: str, name: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[ProviderKey]:
    kwargs = put_provider_key_zdr._get_kwargs(
        _provider(provider), name, body=_body(ProviderKeyZDRAttestationWrite, body)
    )
    return _call(kwargs, _parser(put_provider_key_zdr, ProviderKey), timeout=timeout)


def provider_keys_delete_zdr(provider: str, name: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_provider_key_zdr._get_kwargs(_provider(provider), name), _none, timeout=timeout)
