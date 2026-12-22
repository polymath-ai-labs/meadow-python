"""One function per API operation. Each builds a ``Call``: the request, made
with the generated code in ``meadow._generated``, and how to read the answer.

Nothing here sends a request: ``_async_api`` and ``_sync_api`` do. Every id
that goes into a URL path is checked here (``check_path``), and every upload
source is read here (``read_source``).
"""

from __future__ import annotations

import datetime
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
    create_agent_profile,
    delete_agent_credential,
    delete_agent_profile,
    delete_named_agent_credential,
    delete_named_user_api_key,
    delete_user_api_key,
    get_agent_profile,
    list_agent_credentials,
    list_agent_profiles,
    list_user_api_keys,
    put_agent_credential,
    put_named_agent_credential,
    put_named_user_api_key,
    put_user_api_key,
    rename_agent_credential,
    update_agent_profile,
    verify_agent_credential,
)
from ._generated.api.audit_log import list_audit_logs
from ._generated.api.budgets import (
    delete_account_budget,
    delete_project_budget,
    get_account_budget,
    get_project_budget,
    patch_project_budget_notification_channel,
    put_account_budget,
    put_project_budget,
)
from ._generated.api.egress_secrets import delete_egress_secret, list_egress_secrets, put_egress_secret
from ._generated.api.images import create_image, delete_image, get_image, list_images
from ._generated.api.keys import create_key, get_current_key, get_key, list_keys, revoke_key, rotate_key, update_key
from ._generated.api.machine_secrets import delete_machine_secret, list_machine_secrets, put_machine_secret
from ._generated.api.machines import (
    ack_machine_inbox_message,
    attach_machine_agent_sign_in,
    attach_machine_secret,
    bulk_read_files,
    bulk_write_files,
    chmod_file,
    copy_file,
    create_bus_channel,
    create_machine,
    create_machine_network,
    create_snapshot,
    create_ssh_access,
    create_symlink,
    create_volume,
    delete_bus_channel,
    delete_file,
    delete_machine,
    delete_machine_network,
    delete_snapshot,
    delete_volume,
    detach_machine_agent_sign_in,
    download_file,
    exec_in_machine,
    find_in_files,
    fork_machine,
    get_desktop_screen,
    get_desktop_stream,
    get_exec,
    get_machine,
    get_machine_logs,
    get_machine_metrics,
    get_machine_network,
    get_machine_status,
    get_port,
    get_provider,
    get_snapshot,
    get_volume,
    kill_exec,
    list_bus_channel_messages,
    list_bus_channels,
    list_files,
    list_machine_inbox_messages,
    list_machine_networks,
    list_machines,
    list_providers,
    list_snapshots,
    list_volumes,
    make_directory,
    move_file,
    pause_machine,
    post_bus_channel_message,
    publish_port,
    recover_machine,
    reload_machine_volumes,
    replace_in_files,
    resume_machine,
    revoke_file_links,
    revoke_ssh_access,
    rotate_machine_agent_sign_in,
    route_machine,
    run_desktop_actions,
    run_machine_code,
    search_file_contents,
    search_files,
    send_desktop_input,
    send_machine_inbox_message,
    set_file_permissions,
    sign_file_link,
    stat_file,
    unpublish_port,
    update_machine,
    upload_file,
    write_exec_stdin,
)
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
    get_project_alert_preferences,
    list_project_members,
    list_projects,
    put_project_alert_preferences,
    remove_project_member,
    update_project,
)
from ._generated.api.provider_keys import (
    delete_named_provider_key,
    delete_provider_key,
    list_modal_environments,
    list_provider_keys,
    put_named_provider_key,
    put_provider_key,
    reorder_provider_keys,
    update_named_provider_key,
    verify_named_provider_key,
    verify_provider_key,
)
from ._generated.api.usage import get_generation, get_pricing, get_retention, get_usage, list_usage_requests
from ._generated.models import (
    AccessRequestCreate,
    AccessRequestReceived,
    Agent,
    AgentCredential,
    AgentCredentialList,
    AgentCredentialPatch,
    AgentCredentialPut,
    AgentCredentialVerification,
    AgentCredentialVerifyRequest,
    AgentProfile,
    AgentProfileCreate,
    AgentProfileList,
    AgentProfilePatch,
    AttachMachineAgentSignInRequest,
    AttachMachineSecretRequest,
    AuditLogList,
    Budget,
    BudgetNotificationChannelPatch,
    BudgetWrite,
    BuildContext,
    BusChannel,
    BusChannelList,
    BusMessage,
    BusMessageList,
    CodeRunRequest,
    CodeRunResult,
    CreateBusChannelRequest,
    CreatedKey,
    DesktopActionsRequest,
    DesktopActionsResult,
    DesktopInput,
    DesktopStream,
    DownloadFileArchive,
    EgressSecret,
    EgressSecretList,
    EgressSecretPut,
    Exec,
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
    Generation,
    GenerationResponse,
    GetMachineLogsDirection,
    GetMachineLogsStream,
    GetUsageBucket,
    GetUsageGroupBy,
    Image,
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
    ListUsageRequestsStatus,
    Machine,
    MachineAgentSignInRotation,
    MachineBatch,
    MachineCreate,
    MachineFork,
    MachineForkCreate,
    MachineInboxMessage,
    MachineInboxMessageList,
    MachineInboxMessageMetadata,
    MachineList,
    MachineLogPage,
    MachineMetrics,
    MachineNetwork,
    MachineNetworkCreate,
    MachineNetworkList,
    MachineRoute,
    MachineSecret,
    MachineSecretList,
    MachineSecretPut,
    MachineStatus,
    MachineStatusSnapshot,
    MachineUpdate,
    Me,
    Member,
    MemberList,
    Membership,
    MemberUpdate,
    ModalEnvironmentList,
    ModalEnvironmentsRequest,
    NamedProviderKeyWrite,
    PersonalAPIKeyProvider,
    PortAccess,
    PortPublishRequest,
    PostBusChannelMessageRequest,
    PricingTable,
    Project,
    ProjectAlertPreferences,
    ProjectAlertPreferencesWrite,
    ProjectCreate,
    ProjectList,
    ProjectMember,
    ProjectMemberList,
    ProjectUpdate,
    Provider,
    ProviderKey,
    ProviderKeyList,
    ProviderKeyOrder,
    ProviderKeyOrderList,
    ProviderKeyUpdate,
    ProviderKeyWrite,
    ProviderList,
    ProviderSlug,
    Retention,
    RotatedKey,
    RotateMachineAgentSignInRequest,
    SendMachineInboxMessageRequest,
    Snapshot,
    SnapshotCreate,
    SnapshotList,
    SshAccess,
    UploadFileArchive,
    UsageReport,
    UsageRequestList,
    UserAPIKey,
    UserAPIKeyList,
    UserAPIKeyPut,
    UserPreferences,
    UserPreferencesWrite,
    Volume,
    VolumeCreate,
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
# The server's defaults for how long it holds a call: a machine create, an
# image create and a snapshot with ``wait``, and a command's ``timeout_seconds``.
MACHINE_WAIT_SECONDS = 300
IMAGE_WAIT_SECONDS = 600
SNAPSHOT_WAIT_SECONDS = 600
EXEC_TIMEOUT_SECONDS = 600
# The server's default for how long a code run may take (timeout_seconds).
CODE_TIMEOUT_SECONDS = 60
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

    In ``keys.update``, ``projects.update`` and ``machines.update``, None sends
    null, which removes a limit or turns off ``idle_timeout_seconds``, while
    leaving the argument out (``NOT_GIVEN``) sends nothing. For ``timeout``,
    None means no limit and ``NOT_GIVEN`` means the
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
    # The path below the base URL, such as ``/v1/machines``. Checked by ``check_path``.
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
        path=check_path(kwargs["url"]),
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


# Machines


def machines_create(
    *,
    body: Mapping[str, Any],
    wait: bool,
    wait_timeout_seconds: int | None,
    idempotency_key: str | None,
    timeout: Timeout,
    extra_body: Mapping[str, Any] | None,
) -> Call[Machine]:
    return _machine_create_call(
        _parser(create_machine, Machine),
        body=body,
        wait=wait,
        wait_timeout_seconds=wait_timeout_seconds,
        idempotency_key=idempotency_key,
        timeout=timeout,
        extra_body=extra_body,
    )


def machines_create_batch(
    *,
    body: Mapping[str, Any],
    wait: bool,
    wait_timeout_seconds: int | None,
    idempotency_key: str | None,
    timeout: Timeout,
    extra_body: Mapping[str, Any] | None,
) -> Call[MachineBatch]:
    """A create with ``count``: the answer is a batch. An answer with one
    machine in place of a batch is read as a batch of that one."""
    inner = _parser(create_machine, Machine | MachineBatch)  # type: ignore[arg-type]

    def parse(response: httpx.Response) -> MachineBatch:
        result = inner(response)
        if isinstance(result, Machine):
            return MachineBatch.from_dict({"object": "list", "data": [{"index": 0, "machine": result.to_dict()}]})
        return cast(MachineBatch, result)

    return _machine_create_call(
        parse,
        body=body,
        wait=wait,
        wait_timeout_seconds=wait_timeout_seconds,
        idempotency_key=idempotency_key,
        timeout=timeout,
        extra_body=extra_body,
    )


def _machine_create_call(
    parse: Callable[[httpx.Response], T],
    *,
    body: Mapping[str, Any],
    wait: bool,
    wait_timeout_seconds: int | None,
    idempotency_key: str | None,
    timeout: Timeout,
    extra_body: Mapping[str, Any] | None,
) -> Call[T]:
    kwargs = create_machine._get_kwargs(
        body=_body(MachineCreate, body),
        wait=wait,
        idempotency_key=_idempotency(idempotency_key),
        **_not_none(wait_timeout_seconds=wait_timeout_seconds),
    )
    _send_wait_timeout_only_with_wait(kwargs, wait)
    held: float | NotGiven = _held_timeout(wait_timeout_seconds, MACHINE_WAIT_SECONDS) if wait else NOT_GIVEN
    return _call(
        kwargs,
        parse,
        timeout=timeout,
        default_timeout=held,
        extra_body=extra_body,
        auto_idempotency=idempotency_key is None,
    )


def machines_preview_route(
    *, body: Mapping[str, Any], timeout: Timeout, extra_body: Mapping[str, Any] | None
) -> Call[MachineRoute]:
    kwargs = route_machine._get_kwargs(body=_body(MachineCreate, body))
    return _call(kwargs, _parser(route_machine, MachineRoute), timeout=timeout, extra_body=extra_body)


def machines_list(
    *,
    status: str | None,
    active_only: bool | None,
    label: Sequence[str] | None,
    limit: int | None,
    cursor: str | None,
    timeout: Timeout,
) -> Call[MachineList]:
    kwargs = list_machines._get_kwargs(
        **_not_none(
            status=MachineStatus(status) if status else None,
            active_only=active_only,
            label=list(label) if label is not None else None,
            limit=limit,
            cursor=cursor,
        )
    )
    return _call(kwargs, _parser(list_machines, MachineList), timeout=timeout)


def machines_get(machine_id: str, *, timeout: Timeout) -> Call[Machine]:
    return _call(get_machine._get_kwargs(machine_id), _parser(get_machine, Machine), timeout=timeout)


def machines_status(machine_id: str, *, timeout: Timeout) -> Call[MachineStatusSnapshot]:
    return _call(
        get_machine_status._get_kwargs(machine_id), _parser(get_machine_status, MachineStatusSnapshot), timeout=timeout
    )


def machines_update(
    machine_id: str, *, body: Mapping[str, Any], extra_body: Mapping[str, Any] | None, timeout: Timeout
) -> Call[Machine]:
    kwargs = update_machine._get_kwargs(machine_id, body=MachineUpdate.from_dict(dict(body)))
    return _call(kwargs, _parser(update_machine, Machine), timeout=timeout, extra_body=extra_body)


def machines_delete(machine_id: str, *, timeout: Timeout) -> Call[Machine | None]:
    return _call(delete_machine._get_kwargs(machine_id), _maybe(delete_machine, Machine), timeout=timeout)


def machines_exec(
    machine_id: str,
    *,
    body: Mapping[str, Any],
    idempotency_key: str | None,
    timeout: Timeout,
    stream: bool = False,
    read_timeout: float | None = None,
) -> Call[Any]:
    """``POST /v1/machines/{id}/exec`` in one of its three modes.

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
    kwargs = exec_in_machine._get_kwargs(
        machine_id, body=ExecRequest.from_dict(_not_none(**values)), **_not_none(idempotency_key=key)
    )
    if stream:
        kwargs.setdefault("headers", {})["Accept"] = "text/event-stream"
        call = _call(kwargs, _raw, timeout=timeout, default_timeout=None, stream=True)
        call.read_timeout = read_timeout
        return call
    if background:
        parse_exec = _parser(exec_in_machine, Exec)
        return _call(kwargs, parse_exec, timeout=timeout, auto_idempotency=idempotency_key is None)
    held = _held_timeout(values.get("timeout_seconds"), EXEC_TIMEOUT_SECONDS)
    return _call(kwargs, _parser(exec_in_machine, ExecResult), timeout=timeout, default_timeout=held)


def machines_get_exec(
    machine_id: str,
    exec_id: str,
    *,
    stdout_offset: int | None,
    stderr_offset: int | None,
    wait_seconds: int | None,
    timeout: Timeout,
) -> Call[Exec]:
    kwargs = get_exec._get_kwargs(
        machine_id,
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


def machines_kill_exec(machine_id: str, exec_id: str, *, timeout: Timeout) -> Call[Exec]:
    return _call(kill_exec._get_kwargs(machine_id, exec_id), _parser(kill_exec, Exec), timeout=timeout)


def machines_write_stdin(
    machine_id: str, exec_id: str, *, data: str, close: bool | None, timeout: Timeout
) -> Call[None]:
    body = WriteExecStdinBody.from_dict(_not_none(data=data, close=close))
    return _call(write_exec_stdin._get_kwargs(machine_id, exec_id, body=body), _none, timeout=timeout)


def machines_pause(machine_id: str, *, timeout: Timeout) -> Call[Machine]:
    return _call(pause_machine._get_kwargs(machine_id), _parser(pause_machine, Machine), timeout=timeout)


def machines_resume(machine_id: str, *, timeout: Timeout) -> Call[Machine]:
    return _call(resume_machine._get_kwargs(machine_id), _parser(resume_machine, Machine), timeout=timeout)


def machines_snapshot(
    machine_id: str,
    *,
    body: Mapping[str, Any],
    wait: bool,
    wait_timeout_seconds: int | None,
    idempotency_key: str | None,
    timeout: Timeout,
) -> Call[Snapshot]:
    kwargs = create_snapshot._get_kwargs(
        machine_id,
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


def machines_get_desktop_screen(machine_id: str, *, timeout: Timeout) -> Call[bytes]:
    """``GET /v1/machines/{id}/desktop/screen``. The generator writes no parser
    for its PNG answer, so the bytes are read here."""
    kwargs = get_desktop_screen._get_kwargs(machine_id)
    kwargs.setdefault("headers", {})["Accept"] = "image/png"
    return _call(kwargs, _bytes, timeout=timeout)


def machines_get_desktop_stream(
    machine_id: str, *, ttl_seconds: int | None, view_only: bool | None, timeout: Timeout
) -> Call[DesktopStream]:
    given = _not_none(ttl_seconds=ttl_seconds, view_only=view_only)
    kwargs = get_desktop_stream._get_kwargs(machine_id, **given)
    # The generated code sends the spec's defaults for what was left out; the server applies its own.
    kwargs["params"] = {k: v for k, v in kwargs.get("params", {}).items() if k in given}
    return _call(kwargs, _parser(get_desktop_stream, DesktopStream), timeout=timeout)


def machines_send_desktop_input(machine_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[None]:
    kwargs = send_desktop_input._get_kwargs(machine_id, body=_body(DesktopInput, body))
    return _call(kwargs, _none, timeout=timeout)


def machines_get_port_access(machine_id: str, port: int, *, timeout: Timeout) -> Call[PortAccess]:
    return _call(get_port._get_kwargs(machine_id, _check_port(port)), _parser(get_port, PortAccess), timeout=timeout)


def machines_create_ssh(machine_id: str, *, timeout: Timeout) -> Call[SshAccess]:
    return _call(create_ssh_access._get_kwargs(machine_id), _parser(create_ssh_access, SshAccess), timeout=timeout)


def machines_upload_file(
    machine_id: str, *, path: str, data: bytes | str | Any, archive: str | None, timeout: Timeout
) -> Call[None]:
    # Read the source now, so a failing file object gives a fixed-message
    # error before any request is sent.
    payload = io.BytesIO(read_source(data))
    params: dict[str, Any] = {"body": File(payload=payload), "path": path}
    if archive:
        params["archive"] = UploadFileArchive(archive)
    kwargs = upload_file._get_kwargs(machine_id, **params)
    return _call(kwargs, _none, timeout=timeout, default_timeout=FILE_TRANSFER_TIMEOUT)


def machines_download_file(
    machine_id: str, *, path: str, archive: str | None, timeout: Timeout, stream: bool = False
) -> Call[bytes]:
    params: dict[str, Any] = {"path": path}
    if archive:
        params["archive"] = DownloadFileArchive(archive)
    kwargs = download_file._get_kwargs(machine_id, **params)
    kwargs.setdefault("headers", {})["Accept"] = "application/octet-stream"
    return _call(kwargs, _bytes, timeout=timeout, default_timeout=FILE_TRANSFER_TIMEOUT, stream=stream, download=True)


def _check_port(port: int) -> int:
    if isinstance(port, bool) or not isinstance(port, int) or not 1 <= port <= 65535:
        raise MeadowError("port must be an integer from 1 to 65535")
    return port


def machines_revoke_ssh(machine_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(revoke_ssh_access._get_kwargs(machine_id), _none, timeout=timeout)


def machines_publish_port(machine_id: str, port: int, *, body: Mapping[str, Any], timeout: Timeout) -> Call[PortAccess]:
    kwargs = publish_port._get_kwargs(machine_id, _check_port(port), body=_body(PortPublishRequest, body))
    return _call(kwargs, _parser(publish_port, PortAccess), timeout=timeout)


def machines_unpublish_port(machine_id: str, port: int, *, timeout: Timeout) -> Call[None]:
    return _call(unpublish_port._get_kwargs(machine_id, _check_port(port)), _none, timeout=timeout)


def machines_fork(
    machine_id: str,
    *,
    body: Mapping[str, Any],
    wait: bool,
    wait_timeout_seconds: int | None,
    idempotency_key: str | None,
    timeout: Timeout,
) -> Call[MachineFork]:
    kwargs = fork_machine._get_kwargs(
        machine_id,
        body=_body(MachineForkCreate, body),
        wait=wait,
        idempotency_key=_idempotency(idempotency_key),
        **_not_none(wait_timeout_seconds=wait_timeout_seconds),
    )
    _send_wait_timeout_only_with_wait(kwargs, wait)
    held: float | NotGiven = _held_timeout(wait_timeout_seconds, MACHINE_WAIT_SECONDS) if wait else NOT_GIVEN
    return _call(
        kwargs,
        _parser(fork_machine, MachineFork),
        timeout=timeout,
        default_timeout=held,
        auto_idempotency=idempotency_key is None,
    )


def machines_recover(machine_id: str, *, timeout: Timeout) -> Call[Machine]:
    return _call(recover_machine._get_kwargs(machine_id), _parser(recover_machine, Machine), timeout=timeout)


def machines_send_inbox_message(
    machine_id: str, *, body: Mapping[str, Any], idempotency_key: str | None, timeout: Timeout
) -> Call[MachineInboxMessage]:
    kwargs = send_machine_inbox_message._get_kwargs(
        machine_id,
        body=SendMachineInboxMessageRequest.from_dict(dict(body)),
        idempotency_key=_idempotency(idempotency_key),
    )
    return _call(
        kwargs,
        _parser(send_machine_inbox_message, MachineInboxMessage),
        timeout=timeout,
        auto_idempotency=idempotency_key is None,
    )


def machines_list_inbox_messages(
    machine_id: str, *, limit: int, include_acked: bool, timeout: Timeout
) -> Call[MachineInboxMessageList]:
    kwargs = list_machine_inbox_messages._get_kwargs(machine_id, limit=limit, include_acked=include_acked)
    return _call(kwargs, _parser(list_machine_inbox_messages, MachineInboxMessageList), timeout=timeout)


def machines_ack_inbox_message(
    machine_id: str, message_id: str, *, timeout: Timeout
) -> Call[MachineInboxMessageMetadata]:
    kwargs = ack_machine_inbox_message._get_kwargs(machine_id, message_id)
    return _call(kwargs, _parser(ack_machine_inbox_message, MachineInboxMessageMetadata), timeout=timeout)


def machines_detach_agent_sign_in(machine_id: str, agent: str, *, timeout: Timeout) -> Call[Machine]:
    kwargs = detach_machine_agent_sign_in._get_kwargs(machine_id, Agent(agent))
    return _call(kwargs, _parser(detach_machine_agent_sign_in, Machine), timeout=timeout)


def machines_rotate_agent_sign_in(
    machine_id: str, *, body: Mapping[str, Any], idempotency_key: str | None, timeout: Timeout
) -> Call[MachineAgentSignInRotation]:
    kwargs = rotate_machine_agent_sign_in._get_kwargs(
        machine_id, body=_body(RotateMachineAgentSignInRequest, body), idempotency_key=_idempotency(idempotency_key)
    )
    return _call(
        kwargs,
        _parser(rotate_machine_agent_sign_in, MachineAgentSignInRotation),
        timeout=timeout,
        auto_idempotency=idempotency_key is None,
    )


def bus_create_channel(*, body: Mapping[str, Any], timeout: Timeout) -> Call[BusChannel]:
    kwargs = create_bus_channel._get_kwargs(body=_body(CreateBusChannelRequest, body))
    return _call(kwargs, _parser(create_bus_channel, BusChannel), timeout=timeout)


def bus_list_channels(*, limit: int, timeout: Timeout) -> Call[BusChannelList]:
    kwargs = list_bus_channels._get_kwargs(limit=limit)
    return _call(kwargs, _parser(list_bus_channels, BusChannelList), timeout=timeout)


def bus_post_message(
    channel: str, *, body: Mapping[str, Any], idempotency_key: str | None, timeout: Timeout
) -> Call[BusMessage]:
    kwargs = post_bus_channel_message._get_kwargs(
        channel, body=_body(PostBusChannelMessageRequest, body), idempotency_key=_idempotency(idempotency_key)
    )
    return _call(
        kwargs, _parser(post_bus_channel_message, BusMessage), timeout=timeout, auto_idempotency=idempotency_key is None
    )


def bus_list_messages(channel: str, *, limit: int, timeout: Timeout) -> Call[BusMessageList]:
    kwargs = list_bus_channel_messages._get_kwargs(channel, limit=limit)
    return _call(kwargs, _parser(list_bus_channel_messages, BusMessageList), timeout=timeout)


def bus_delete_channel(channel: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_bus_channel._get_kwargs(channel), _none, timeout=timeout)


def machines_attach_agent_sign_in(machine_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[Machine]:
    kwargs = attach_machine_agent_sign_in._get_kwargs(machine_id, body=_body(AttachMachineAgentSignInRequest, body))
    return _call(kwargs, _parser(attach_machine_agent_sign_in, Machine), timeout=timeout)


def machines_attach_secret(machine_id: str, *, name: str, timeout: Timeout) -> Call[Machine]:
    kwargs = attach_machine_secret._get_kwargs(machine_id, body=AttachMachineSecretRequest(name=name))
    return _call(kwargs, _parser(attach_machine_secret, Machine), timeout=timeout)


def machines_logs(
    machine_id: str,
    *,
    limit: int | None,
    cursor: str | None,
    stream: str | None,
    level: str | None,
    search: str | None,
    direction: str | None,
    tail: bool | None,
    timeout: Timeout,
) -> Call[MachineLogPage]:
    given = _not_none(
        limit=limit,
        cursor=cursor,
        stream=GetMachineLogsStream(stream) if stream else None,
        level=level,
        search=search,
        direction=GetMachineLogsDirection(direction) if direction else None,
        tail=tail,
    )
    kwargs = get_machine_logs._get_kwargs(machine_id, **given)
    # The generated code sends the spec's defaults for what was left out; the server applies its own.
    kwargs["params"] = {k: v for k, v in kwargs.get("params", {}).items() if k in given}
    return _call(kwargs, _parser(get_machine_logs, MachineLogPage), timeout=timeout)


def machines_metrics(
    machine_id: str,
    *,
    start: datetime.datetime | None,
    end: datetime.datetime | None,
    cached_only: bool | None = None,
    timeout: Timeout,
) -> Call[MachineMetrics]:
    kwargs = get_machine_metrics._get_kwargs(machine_id, **_not_none(start=start, end=end, cached_only=cached_only))
    return _call(kwargs, _parser(get_machine_metrics, MachineMetrics), timeout=timeout)


def machines_reload_volumes(machine_id: str, *, timeout: Timeout) -> Call[None]:
    # The server holds the call until the reload ends (up to 55 seconds on Modal).
    kwargs = reload_machine_volumes._get_kwargs(machine_id)
    return _call(kwargs, _none, timeout=timeout, default_timeout=DEFAULT_TIMEOUT + WAIT_MARGIN)


def machines_run_code(machine_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[CodeRunResult]:
    kwargs = run_machine_code._get_kwargs(machine_id, body=_body(CodeRunRequest, body))
    held = _held_timeout(body.get("timeout_seconds"), CODE_TIMEOUT_SECONDS)
    return _call(kwargs, _parser(run_machine_code, CodeRunResult), timeout=timeout, default_timeout=held)


def machines_desktop_actions(
    machine_id: str, *, body: Mapping[str, Any], timeout: Timeout
) -> Call[DesktopActionsResult]:
    kwargs = run_desktop_actions._get_kwargs(machine_id, body=_body(DesktopActionsRequest, body))
    return _call(kwargs, _parser(run_desktop_actions, DesktopActionsResult), timeout=timeout)


# Files inside a machine


def files_delete(machine_id: str, *, path: str, recursive: bool | None, timeout: Timeout) -> Call[None]:
    given = _not_none(recursive=recursive)
    kwargs = delete_file._get_kwargs(machine_id, path=path, **given)
    kwargs["params"] = {k: v for k, v in kwargs.get("params", {}).items() if k == "path" or k in given}
    return _call(kwargs, _none, timeout=timeout)


def files_list(
    machine_id: str, *, path: str, limit: int | None, cursor: str | None, timeout: Timeout
) -> Call[FileList]:
    given = _not_none(limit=limit, cursor=cursor)
    kwargs = list_files._get_kwargs(machine_id, path=path, **given)
    kwargs["params"] = {k: v for k, v in kwargs.get("params", {}).items() if k == "path" or k in given}
    return _call(kwargs, _parser(list_files, FileList), timeout=timeout)


def files_stat(machine_id: str, *, path: str, timeout: Timeout) -> Call[FileEntry]:
    return _call(stat_file._get_kwargs(machine_id, path=path), _parser(stat_file, FileEntry), timeout=timeout)


def files_move(machine_id: str, *, path: str, to: str, overwrite: bool | None, timeout: Timeout) -> Call[None]:
    given = _not_none(overwrite=overwrite)
    kwargs = move_file._get_kwargs(machine_id, path=path, to=to, **given)
    kwargs["params"] = {k: v for k, v in kwargs.get("params", {}).items() if k in ("path", "to") or k in given}
    return _call(kwargs, _none, timeout=timeout)


def files_mkdir(machine_id: str, *, path: str, timeout: Timeout) -> Call[None]:
    return _call(make_directory._get_kwargs(machine_id, path=path), _none, timeout=timeout)


def files_chmod(machine_id: str, *, path: str, mode: str, timeout: Timeout) -> Call[None]:
    return _call(chmod_file._get_kwargs(machine_id, path=path, mode=mode), _none, timeout=timeout)


def files_set_permissions(machine_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[None]:
    kwargs = set_file_permissions._get_kwargs(machine_id, body=_body(FilePermissionsRequest, body))
    return _call(kwargs, _none, timeout=timeout)


def files_symlink(machine_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[None]:
    kwargs = create_symlink._get_kwargs(machine_id, body=_body(FileSymlinkRequest, body))
    return _call(kwargs, _none, timeout=timeout)


def files_copy(machine_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[None]:
    return _call(copy_file._get_kwargs(machine_id, body=_body(FileCopyRequest, body)), _none, timeout=timeout)


def files_search_contents(
    machine_id: str, *, path: str, query: str, limit: int | None, timeout: Timeout
) -> Call[FileContentSearchResult]:
    given = _not_none(limit=limit)
    kwargs = search_file_contents._get_kwargs(machine_id, path=path, query=query, **given)
    kwargs["params"] = {k: v for k, v in kwargs.get("params", {}).items() if k in ("path", "query") or k in given}
    return _call(kwargs, _parser(search_file_contents, FileContentSearchResult), timeout=timeout)


def files_search(machine_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[FileSearchResult]:
    kwargs = search_files._get_kwargs(machine_id, body=_body(FileSearchRequest, body))
    return _call(kwargs, _parser(search_files, FileSearchResult), timeout=timeout)


def files_find(machine_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[FileFindResult]:
    kwargs = find_in_files._get_kwargs(machine_id, body=_body(FileFindRequest, body))
    return _call(kwargs, _parser(find_in_files, FileFindResult), timeout=timeout)


def files_replace(machine_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[FileReplaceResult]:
    kwargs = replace_in_files._get_kwargs(machine_id, body=_body(FileReplaceRequest, body))
    return _call(kwargs, _parser(replace_in_files, FileReplaceResult), timeout=timeout)


def files_write_many(
    machine_id: str, *, files: Sequence[Mapping[str, Any]], timeout: Timeout
) -> Call[FileBulkWriteResponse]:
    body = FileBulkWriteRequest.from_dict({"files": [dict(f) for f in files]})
    kwargs = bulk_write_files._get_kwargs(machine_id, body=body)
    return _call(
        kwargs, _parser(bulk_write_files, FileBulkWriteResponse), timeout=timeout, default_timeout=FILE_TRANSFER_TIMEOUT
    )


def files_read_many(machine_id: str, *, paths: Sequence[str], timeout: Timeout) -> Call[FileBulkReadResponse]:
    kwargs = bulk_read_files._get_kwargs(machine_id, body=FileBulkReadRequest(paths=list(paths)))
    return _call(
        kwargs, _parser(bulk_read_files, FileBulkReadResponse), timeout=timeout, default_timeout=FILE_TRANSFER_TIMEOUT
    )


def files_sign_link(machine_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[FileLink]:
    kwargs = sign_file_link._get_kwargs(machine_id, body=_body(FileLinkRequest, body))
    return _call(kwargs, _parser(sign_file_link, FileLink), timeout=timeout)


def files_revoke_links(machine_id: str, *, timeout: Timeout) -> Call[FileLinkRevocation]:
    kwargs = revoke_file_links._get_kwargs(machine_id)
    return _call(kwargs, _parser(revoke_file_links, FileLinkRevocation), timeout=timeout)


# Snapshots


def snapshots_list(
    *, machine_id: str | None, limit: int | None, cursor: str | None, timeout: Timeout
) -> Call[SnapshotList]:
    kwargs = list_snapshots._get_kwargs(**_not_none(machine_id=machine_id, limit=limit, cursor=cursor))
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


def providers_list(*, timeout: Timeout) -> Call[ProviderList]:
    return _call(list_providers._get_kwargs(), _parser(list_providers, ProviderList), timeout=timeout)


def providers_get(provider: str, *, timeout: Timeout) -> Call[Provider]:
    return _call(get_provider._get_kwargs(provider), _parser(get_provider, Provider), timeout=timeout)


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


def projects_get_alert_preferences(project_id: str, *, timeout: Timeout) -> Call[ProjectAlertPreferences]:
    kwargs = get_project_alert_preferences._get_kwargs(project_id)
    return _call(kwargs, _parser(get_project_alert_preferences, ProjectAlertPreferences), timeout=timeout)


def projects_set_alert_preferences(
    project_id: str, *, body: Mapping[str, Any], timeout: Timeout
) -> Call[ProjectAlertPreferences]:
    kwargs = put_project_alert_preferences._get_kwargs(project_id, body=_body(ProjectAlertPreferencesWrite, body))
    return _call(kwargs, _parser(put_project_alert_preferences, ProjectAlertPreferences), timeout=timeout)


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
    project_id: str | None,
    timeout: Timeout,
) -> Call[KeyList]:
    kwargs = list_keys._get_kwargs(
        **_not_none(
            limit=limit,
            cursor=cursor,
            include_revoked=include_revoked,
            include_expired=include_expired,
            project_id=project_id,
        )
    )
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


def budgets_update_project_notification_channel(
    project_id: str,
    *,
    expected_updated_at: datetime.datetime | str,
    notification_channel: Mapping[str, Any] | None,
    timeout: Timeout,
) -> Call[Budget]:
    updated_at = (
        expected_updated_at.isoformat() if isinstance(expected_updated_at, datetime.datetime) else expected_updated_at
    )
    body = BudgetNotificationChannelPatch.from_dict(
        {
            "expected_updated_at": updated_at,
            "notification_channel": None if notification_channel is None else dict(notification_channel),
        }
    )
    kwargs = patch_project_budget_notification_channel._get_kwargs(project_id, body=body)
    return _call(kwargs, _parser(patch_project_budget_notification_channel, Budget), timeout=timeout)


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


def agent_credentials_verify(
    credential_id: str, *, body: Mapping[str, Any], timeout: Timeout
) -> Call[AgentCredentialVerification]:
    kwargs = verify_agent_credential._get_kwargs(credential_id, body=_body(AgentCredentialVerifyRequest, body))
    return _call(kwargs, _parser(verify_agent_credential, AgentCredentialVerification), timeout=timeout)


def agent_credentials_put(agent: str, name: str | None, *, credential: str, timeout: Timeout) -> Call[AgentCredential]:
    body = AgentCredentialPut(credential=credential)
    if name is None:
        kwargs = put_agent_credential._get_kwargs(Agent(agent), body=body)
        return _call(kwargs, _parser(put_agent_credential, AgentCredential), timeout=timeout)
    kwargs = put_named_agent_credential._get_kwargs(Agent(agent), name, body=body)
    return _call(kwargs, _parser(put_named_agent_credential, AgentCredential), timeout=timeout)


def agent_credentials_rename(
    agent: str,
    name: str,
    *,
    new_name: str,
    expected_updated_at: datetime.datetime | str | None,
    timeout: Timeout,
) -> Call[AgentCredential]:
    updated_at = (
        expected_updated_at.isoformat() if isinstance(expected_updated_at, datetime.datetime) else expected_updated_at
    )
    body = _body(AgentCredentialPatch, {"name": new_name, "expected_updated_at": updated_at})
    kwargs = rename_agent_credential._get_kwargs(Agent(agent), name, body=body)
    return _call(kwargs, _parser(rename_agent_credential, AgentCredential), timeout=timeout)


def agent_credentials_delete(agent: str, name: str | None, *, timeout: Timeout) -> Call[None]:
    if name is None:
        return _call(delete_agent_credential._get_kwargs(Agent(agent)), _none, timeout=timeout)
    return _call(delete_named_agent_credential._get_kwargs(Agent(agent), name), _none, timeout=timeout)


# Agent profiles


def _normalize_harnesses(harnesses: Mapping[str, Any]) -> dict[str, dict[str, Any]]:
    return {slug: (cfg.to_dict() if hasattr(cfg, "to_dict") else dict(cfg)) for slug, cfg in harnesses.items()}


def agent_profiles_create(
    *,
    name: str,
    harnesses: Mapping[str, Any],
    is_default: bool | None,
    timeout: Timeout,
) -> Call[AgentProfile]:
    body = _body(
        AgentProfileCreate,
        {"name": name, "harnesses": _normalize_harnesses(harnesses), "is_default": is_default},
    )
    kwargs = create_agent_profile._get_kwargs(body=body)
    return _call(kwargs, _parser(create_agent_profile, AgentProfile), timeout=timeout)


def agent_profiles_list(*, timeout: Timeout) -> Call[AgentProfileList]:
    kwargs = list_agent_profiles._get_kwargs()
    return _call(kwargs, _parser(list_agent_profiles, AgentProfileList), timeout=timeout)


def agent_profiles_get(profile: str, *, timeout: Timeout) -> Call[AgentProfile]:
    kwargs = get_agent_profile._get_kwargs(profile)
    return _call(kwargs, _parser(get_agent_profile, AgentProfile), timeout=timeout)


def agent_profiles_update(
    profile: str,
    *,
    name: str | None,
    is_default: bool | None,
    harnesses: Mapping[str, Any] | None,
    expected_updated_at: datetime.datetime | str | None,
    timeout: Timeout,
) -> Call[AgentProfile]:
    updated_at = (
        expected_updated_at.isoformat() if isinstance(expected_updated_at, datetime.datetime) else expected_updated_at
    )
    body = _body(
        AgentProfilePatch,
        {
            "name": name,
            "is_default": is_default,
            "harnesses": _normalize_harnesses(harnesses) if harnesses is not None else None,
            "expected_updated_at": updated_at,
        },
    )
    kwargs = update_agent_profile._get_kwargs(profile, body=body)
    return _call(kwargs, _parser(update_agent_profile, AgentProfile), timeout=timeout)


def agent_profiles_delete(profile: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_agent_profile._get_kwargs(profile), _none, timeout=timeout)


# User API keys


def _personal_api_key_provider(provider: str) -> PersonalAPIKeyProvider:
    if provider not in {slug.value for slug in PersonalAPIKeyProvider}:
        raise MeadowError("invalid id in the request path: not a known personal API key provider")
    return PersonalAPIKeyProvider(provider)


def user_api_keys_list(*, timeout: Timeout) -> Call[UserAPIKeyList]:
    kwargs = list_user_api_keys._get_kwargs()
    return _call(kwargs, _parser(list_user_api_keys, UserAPIKeyList), timeout=timeout)


def user_api_keys_put(
    provider: str,
    name: str | None,
    *,
    credentials: str | Mapping[str, Any],
    create_only: bool | None,
    expected_updated_at: datetime.datetime | str | None,
    timeout: Timeout,
) -> Call[UserAPIKey]:
    updated_at = (
        expected_updated_at.isoformat() if isinstance(expected_updated_at, datetime.datetime) else expected_updated_at
    )
    creds: str | dict[str, Any] = dict(credentials) if isinstance(credentials, Mapping) else credentials
    body = _body(
        UserAPIKeyPut,
        {"credentials": creds, "create_only": create_only, "expected_updated_at": updated_at},
    )
    slug = _personal_api_key_provider(provider)
    if name is None:
        kwargs = put_user_api_key._get_kwargs(slug, body=body)
        return _call(kwargs, _parser(put_user_api_key, UserAPIKey), timeout=timeout)
    kwargs = put_named_user_api_key._get_kwargs(slug, name, body=body)
    return _call(kwargs, _parser(put_named_user_api_key, UserAPIKey), timeout=timeout)


def user_api_keys_delete(provider: str, name: str | None, *, timeout: Timeout) -> Call[None]:
    slug = _personal_api_key_provider(provider)
    if name is None:
        return _call(delete_user_api_key._get_kwargs(slug), _none, timeout=timeout)
    return _call(delete_named_user_api_key._get_kwargs(slug, name), _none, timeout=timeout)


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


# Networks


def networks_create(*, body: Mapping[str, Any], timeout: Timeout) -> Call[MachineNetwork]:
    kwargs = create_machine_network._get_kwargs(body=_body(MachineNetworkCreate, body))
    return _call(kwargs, _parser(create_machine_network, MachineNetwork), timeout=timeout)


def networks_list(*, timeout: Timeout) -> Call[MachineNetworkList]:
    kwargs = list_machine_networks._get_kwargs()
    return _call(kwargs, _parser(list_machine_networks, MachineNetworkList), timeout=timeout)


def networks_get(network_id: str, *, timeout: Timeout) -> Call[MachineNetwork]:
    kwargs = get_machine_network._get_kwargs(network_id)
    return _call(kwargs, _parser(get_machine_network, MachineNetwork), timeout=timeout)


def networks_delete(network_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_machine_network._get_kwargs(network_id), _none, timeout=timeout)


# Egress secrets


def egress_secrets_list(*, timeout: Timeout) -> Call[EgressSecretList]:
    return _call(list_egress_secrets._get_kwargs(), _parser(list_egress_secrets, EgressSecretList), timeout=timeout)


def egress_secrets_set(name: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[EgressSecret]:
    kwargs = put_egress_secret._get_kwargs(name, body=_body(EgressSecretPut, body))
    return _call(kwargs, _parser(put_egress_secret, EgressSecret), timeout=timeout)


def egress_secrets_delete(name: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_egress_secret._get_kwargs(name), _none, timeout=timeout)


# Machine secrets


def machine_secrets_list(*, timeout: Timeout) -> Call[MachineSecretList]:
    return _call(list_machine_secrets._get_kwargs(), _parser(list_machine_secrets, MachineSecretList), timeout=timeout)


def machine_secrets_set(name: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[MachineSecret]:
    kwargs = put_machine_secret._get_kwargs(name, body=_body(MachineSecretPut, body))
    return _call(kwargs, _parser(put_machine_secret, MachineSecret), timeout=timeout)


def machine_secrets_delete(name: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_machine_secret._get_kwargs(name), _none, timeout=timeout)


__all__ = ["NOT_GIVEN", "NotGiven", "Call"]
