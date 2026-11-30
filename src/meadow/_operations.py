"""One function per API operation: it builds the request with the generated
code in ``meadow._generated`` and says how to read the answer.

Nothing here sends a request. ``_async_api`` and ``_sync_api`` send them.
"""

from __future__ import annotations

import io
import re
import urllib.parse
import uuid
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from types import SimpleNamespace
from typing import Any, Generic, TypeVar

import httpx2 as httpx

from ._exceptions import MAX_FIELD, InvalidResponseError, MeadowError, Secrets, sanitize
from ._generated.api.audit_log import list_audit_logs
from ._generated.api.budgets import (
    delete_account_budget,
    delete_project_budget,
    get_account_budget,
    get_project_budget,
    put_account_budget,
    put_project_budget,
)
from ._generated.api.images import create_image, delete_image, get_image, list_images
from ._generated.api.keys import create_key, get_current_key, get_key, list_keys, revoke_key, rotate_key, update_key
from ._generated.api.projects import create_project, delete_project, get_project, list_projects, update_project
from ._generated.api.provider_keys import delete_provider_key, list_provider_keys, put_provider_key
from ._generated.api.sandboxes import (
    create_sandbox,
    create_ssh_access,
    delete_sandbox,
    download_file,
    exec_in_sandbox,
    get_exec,
    get_port,
    get_sandbox,
    kill_exec,
    list_sandboxes,
    update_sandbox,
    upload_file,
    write_exec_stdin,
)
from ._generated.api.usage import get_usage, list_usage_requests
from ._generated.models import (
    Budget,
    BudgetWrite,
    BuildContext,
    CreateKeyResponse201,
    DownloadFileArchive,
    Exec,
    ExecRequest,
    ExecResult,
    GetUsageBucket,
    GetUsageGroupBy,
    Image,
    ImageCreate,
    Key,
    KeyCreate,
    KeyRotate,
    KeyUpdate,
    ListAuditLogsResponse200,
    ListImagesResponse200,
    ListKeysResponse200,
    ListProjectsResponse200,
    ListProviderKeysResponse200,
    ListSandboxesResponse200,
    ListUsageRequestsResponse200,
    ListUsageRequestsStatus,
    PortAccess,
    Project,
    ProjectCreate,
    ProjectUpdate,
    ProviderKey,
    ProviderKeyWrite,
    ProviderSlug,
    RotateKeyResponse200,
    Sandbox,
    SandboxCreate,
    SandboxStatus,
    SandboxUpdate,
    SshAccess,
    UploadFileArchive,
    UsageReport,
    WriteExecStdinBody,
)
from ._generated.types import UNSET, File
from ._retry import replay_safe

T = TypeVar("T")

DEFAULT_TIMEOUT = 60.0
WAIT_MARGIN = 30.0
# The generated parsers read only this flag from the client they are given.
# The generated network client is not used and cannot be built (see
# scripts/stub_client.py).
_PARSER = SimpleNamespace(raise_on_unexpected_status=False)
_SEGMENT = re.compile(r"[A-Za-z0-9._:-]{1,256}")


MIN_SENT_SECRET = 8


def request_values(call: Call[Any]) -> tuple[str, ...]:
    """Every string of 8 or more characters this request sent: body fields at
    any depth (provider credentials, registry passwords, env values,
    commands), header values and query values. An error built from the
    answer redacts each of them, since a server may echo what it was sent."""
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
    """The one reader of an upload source (a file object or bytes-like). A
    failure becomes a fixed-message MeadowError; the raw exception is on
    ``raw_error`` and never chained."""
    try:
        data = source.read() if hasattr(source, "read") else source
        if isinstance(data, str):
            data = data.encode("utf-8")
        return bytes(data)
    except Exception as err:
        error = MeadowError("could not read the upload source")
        error.raw_error = err  # type: ignore[attr-defined]
        raise error from None


def check_id(value: str) -> bool:
    """True when an id may go into a URL path: 1 to 256 characters of
    letters, digits, `.`, `_`, `:` and `-`, and not `.` or `..`."""
    return value not in (".", "..") and _SEGMENT.fullmatch(value) is not None


def check_path(path: str) -> str:
    """Refuse a path whose ids could reach another route. The generated code
    encodes each id once with ``quote(id, safe="")``, so decoding a segment
    once gives back exactly the id the caller passed: that raw id is what is
    checked. An id with a slash, a percent sign, a space, a non-ASCII
    character or a control character fails, before any request is sent."""
    for segment in path.split("/")[1:]:
        try:
            raw = urllib.parse.unquote(segment, errors="strict")
        except UnicodeDecodeError:
            raw = ""
        if not check_id(raw):
            raise MeadowError("invalid id in the request path")
    return path


class NotGiven:
    """Marks an argument the caller did not pass, where None has a meaning."""

    def __bool__(self) -> bool:
        return False

    def __repr__(self) -> str:
        return "NOT_GIVEN"


NOT_GIVEN = NotGiven()
Timeout = float | None | NotGiven


@dataclass(repr=False)
class Call(Generic[T]):
    method: str
    path: str
    parse: Callable[[httpx.Response], T]
    params: dict[str, Any] = field(default_factory=dict, repr=False)
    json: Any = field(default=None, repr=False)
    content: bytes | None = field(default=None, repr=False)
    headers: dict[str, str] = field(default_factory=dict, repr=False)
    timeout: float | None | NotGiven = NOT_GIVEN
    stream: bool = False
    # A file download: its body is bounded by max_download_bytes, not max_response_bytes.
    download: bool = False

    @property
    def safe(self) -> bool:
        return replay_safe(self.method, self.path, self.json)


def _call(
    kwargs: dict[str, Any],
    parse: Callable[[httpx.Response], T],
    *,
    timeout: Timeout,
    default_timeout: float | None | NotGiven = NOT_GIVEN,
    extra_headers: Mapping[str, str] | None = None,
    extra_body: Mapping[str, Any] | None = None,
    stream: bool = False,
    download: bool = False,
) -> Call[T]:
    body = kwargs.get("json")
    if extra_body:
        body = {**(body or {}), **extra_body}
    content = kwargs.get("content")
    if content is not None and not isinstance(content, bytes):
        content = read_source(content)
    headers = {k: str(v) for k, v in kwargs.get("headers", {}).items()}
    headers.update(extra_headers or {})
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
    )


def parse_response(call: Call[T], response: httpx.Response, secret: Secrets = None) -> T:
    """The one boundary between a bounded success answer and the caller: a
    parse failure becomes InvalidResponseError, which quotes nothing. A
    model that comes back carries the answer's ``x-request-id`` as
    ``_request_id``."""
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
    return None


def _raw(response: httpx.Response) -> httpx.Response:
    return response


def _bytes(response: httpx.Response) -> bytes:
    return response.content


def _given(**values: Any) -> dict[str, Any]:
    return {k: v for k, v in values.items() if v is not None}


def _idempotency(key: str | None) -> str:
    """The caller's Idempotency-Key, or a new one when none was passed. An
    empty key is refused: it is never replaced by a random one."""
    if key is None:
        return str(uuid.uuid4())
    if not key:
        raise MeadowError("idempotency_key must not be empty")
    return key


def _held(seconds: int | None, default: int) -> float:
    """How long the client waits for a call the server holds for ``seconds``
    (its default when None), plus a margin. A 0 stays 0."""
    return (default if seconds is None else seconds) + WAIT_MARGIN


def _body(model: Any, values: Mapping[str, Any]) -> Any:
    return model.from_dict(_given(**values))


def command_body(command: str | Sequence[str]) -> str | list[str]:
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
    extra_headers: Mapping[str, str] | None,
    extra_body: Mapping[str, Any] | None,
) -> Call[Sandbox]:
    params: dict[str, Any] = {"body": _body(SandboxCreate, body), "wait": wait}
    if wait_timeout_seconds is not None:
        params["wait_timeout_seconds"] = wait_timeout_seconds
    kwargs = create_sandbox._get_kwargs(**params, idempotency_key=_idempotency(idempotency_key))
    if not wait:
        kwargs["params"].pop("wait_timeout_seconds", None)
    held: float | NotGiven = _held(wait_timeout_seconds, 300) if wait else NOT_GIVEN
    return _call(
        kwargs,
        _parser(create_sandbox, Sandbox),
        timeout=timeout,
        default_timeout=held,
        extra_headers=extra_headers,
        extra_body=extra_body,
    )


def sandboxes_list(
    *, status: str | None, label: Sequence[str] | None, limit: int | None, cursor: str | None, timeout: Timeout
) -> Call[ListSandboxesResponse200]:
    kwargs = list_sandboxes._get_kwargs(
        **_given(
            status=SandboxStatus(status) if status else None,
            label=list(label) if label is not None else None,
            limit=limit,
            cursor=cursor,
        )
    )
    return _call(kwargs, _parser(list_sandboxes, ListSandboxesResponse200), timeout=timeout)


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
) -> Call[Any]:
    values = dict(body)
    if stream:
        values["stream"] = True
    request = ExecRequest.from_dict(_given(**values))
    key = _idempotency(idempotency_key) if values.get("background") else idempotency_key
    kwargs = exec_in_sandbox._get_kwargs(sandbox_id, body=request, **_given(idempotency_key=key))
    if stream:
        kwargs.setdefault("headers", {})["Accept"] = "text/event-stream"
        return _call(kwargs, _raw, timeout=timeout, default_timeout=None, stream=True)
    held: float | NotGiven = NOT_GIVEN if values.get("background") else _held(values.get("timeout_seconds"), 60)
    model: type[Exec] | type[ExecResult] = Exec if values.get("background") else ExecResult
    return _call(kwargs, _parser(exec_in_sandbox, model), timeout=timeout, default_timeout=held)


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
        **_given(stdout_offset=stdout_offset, stderr_offset=stderr_offset, wait_seconds=wait_seconds),
    )
    return _call(
        kwargs,
        _parser(get_exec, Exec),
        timeout=timeout,
        default_timeout=(wait_seconds if wait_seconds is not None else 0) + DEFAULT_TIMEOUT,
    )


def sandboxes_kill_exec(sandbox_id: str, exec_id: str, *, timeout: Timeout) -> Call[Exec]:
    return _call(kill_exec._get_kwargs(sandbox_id, exec_id), _parser(kill_exec, Exec), timeout=timeout)


def sandboxes_write_stdin(
    sandbox_id: str, exec_id: str, *, data: str, close: bool | None, timeout: Timeout
) -> Call[None]:
    body = WriteExecStdinBody.from_dict(_given(data=data, close=close))
    return _call(write_exec_stdin._get_kwargs(sandbox_id, exec_id, body=body), _none, timeout=timeout)


def sandboxes_get_port(sandbox_id: str, port: int, *, timeout: Timeout) -> Call[PortAccess]:
    if isinstance(port, bool) or not isinstance(port, int) or not 1 <= port <= 65535:
        raise MeadowError("port must be an integer from 1 to 65535")
    return _call(get_port._get_kwargs(sandbox_id, port), _parser(get_port, PortAccess), timeout=timeout)


def sandboxes_create_ssh(sandbox_id: str, *, timeout: Timeout) -> Call[SshAccess]:
    return _call(create_ssh_access._get_kwargs(sandbox_id), _parser(create_ssh_access, SshAccess), timeout=timeout)


def sandboxes_upload_file(
    sandbox_id: str, *, path: str, data: bytes | str | Any, archive: str | None, timeout: Timeout
) -> Call[None]:
    # The source is read here, through read_source, so a failing file object
    # gives a fixed-message error before any request is sent.
    payload = io.BytesIO(read_source(data))
    params: dict[str, Any] = {"body": File(payload=payload), "path": path}
    if archive:
        params["archive"] = UploadFileArchive(archive)
    return _call(upload_file._get_kwargs(sandbox_id, **params), _none, timeout=timeout, default_timeout=600.0)


def sandboxes_download_file(
    sandbox_id: str, *, path: str, archive: str | None, timeout: Timeout, stream: bool = False
) -> Call[bytes]:
    params: dict[str, Any] = {"path": path}
    if archive:
        params["archive"] = DownloadFileArchive(archive)
    kwargs = download_file._get_kwargs(sandbox_id, **params)
    kwargs.setdefault("headers", {})["Accept"] = "application/octet-stream"
    return _call(kwargs, _bytes, timeout=timeout, default_timeout=600.0, stream=stream, download=True)


# Images


def images_create(
    *,
    body: Mapping[str, Any],
    wait: bool,
    wait_timeout_seconds: int | None,
    idempotency_key: str | None,
    timeout: Timeout,
) -> Call[Image]:
    params: dict[str, Any] = {"body": _body(ImageCreate, body), "wait": wait}
    if wait_timeout_seconds is not None:
        params["wait_timeout_seconds"] = wait_timeout_seconds
    kwargs = create_image._get_kwargs(**params, idempotency_key=_idempotency(idempotency_key))
    if not wait:
        kwargs["params"].pop("wait_timeout_seconds", None)
    held = _held(wait_timeout_seconds, 600) if wait else NOT_GIVEN
    return _call(kwargs, _parser(create_image, Image), timeout=timeout, default_timeout=held)


def images_list(*, limit: int | None, cursor: str | None, timeout: Timeout) -> Call[ListImagesResponse200]:
    kwargs = list_images._get_kwargs(**_given(limit=limit, cursor=cursor))
    return _call(kwargs, _parser(list_images, ListImagesResponse200), timeout=timeout)


def images_get(image_id: str, *, timeout: Timeout) -> Call[Image]:
    return _call(get_image._get_kwargs(image_id), _parser(get_image, Image), timeout=timeout)


def images_delete(image_id: str, *, timeout: Timeout) -> Call[Image | None]:
    return _call(delete_image._get_kwargs(image_id), _maybe(delete_image, Image), timeout=timeout)


def images_create_build_context(data: bytes | Any, *, timeout: Timeout) -> Call[BuildContext]:
    """POST /v1/build-contexts. The generator skips this operation because its
    body is a gzip stream, so the request is written here."""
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

    return _call(kwargs, parse, timeout=timeout, default_timeout=600.0)


# Projects


def projects_create(*, body: Mapping[str, Any], idempotency_key: str | None, timeout: Timeout) -> Call[Project]:
    kwargs = create_project._get_kwargs(body=_body(ProjectCreate, body), idempotency_key=_idempotency(idempotency_key))
    return _call(kwargs, _parser(create_project, Project), timeout=timeout)


def projects_list(*, timeout: Timeout) -> Call[ListProjectsResponse200]:
    return _call(list_projects._get_kwargs(), _parser(list_projects, ListProjectsResponse200), timeout=timeout)


def projects_get(project_id: str, *, timeout: Timeout) -> Call[Project]:
    return _call(get_project._get_kwargs(project_id), _parser(get_project, Project), timeout=timeout)


def projects_update(project_id: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[Project]:
    kwargs = update_project._get_kwargs(project_id, body=ProjectUpdate.from_dict(dict(body)))
    return _call(kwargs, _parser(update_project, Project), timeout=timeout)


def projects_delete(project_id: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_project._get_kwargs(project_id), _none, timeout=timeout)


# Keys


def keys_create(
    *, body: Mapping[str, Any], idempotency_key: str | None, timeout: Timeout
) -> Call[CreateKeyResponse201]:
    kwargs = create_key._get_kwargs(body=_body(KeyCreate, body), idempotency_key=_idempotency(idempotency_key))
    return _call(kwargs, _parser(create_key, CreateKeyResponse201), timeout=timeout)


def keys_list(
    *,
    limit: int | None,
    cursor: str | None,
    include_revoked: bool | None,
    include_expired: bool | None,
    timeout: Timeout,
) -> Call[ListKeysResponse200]:
    kwargs = list_keys._get_kwargs(
        **_given(limit=limit, cursor=cursor, include_revoked=include_revoked, include_expired=include_expired)
    )
    return _call(kwargs, _parser(list_keys, ListKeysResponse200), timeout=timeout)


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
) -> Call[RotateKeyResponse200]:
    body = KeyRotate.from_dict(_given(grace_period_seconds=grace_period_seconds))
    kwargs = rotate_key._get_kwargs(key_id, body=body, idempotency_key=_idempotency(idempotency_key))
    return _call(kwargs, _parser(rotate_key, RotateKeyResponse200), timeout=timeout)


# Budgets


def budgets_get(project_id: str | None, *, timeout: Timeout) -> Call[Budget]:
    if project_id is None:
        return _call(get_account_budget._get_kwargs(), _parser(get_account_budget, Budget), timeout=timeout)
    return _call(get_project_budget._get_kwargs(project_id), _parser(get_project_budget, Budget), timeout=timeout)


def budgets_put(project_id: str | None, *, body: Mapping[str, Any], timeout: Timeout) -> Call[Budget]:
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


def audit_logs_list(*, query: Mapping[str, Any], timeout: Timeout) -> Call[ListAuditLogsResponse200]:
    values = _given(**query)
    if "type" in values:
        values["type_"] = values.pop("type")
    return _call(
        list_audit_logs._get_kwargs(**values), _parser(list_audit_logs, ListAuditLogsResponse200), timeout=timeout
    )


# Provider keys


def _provider(provider: str) -> ProviderSlug:
    """The provider slug, or MeadowError before any request for a value that
    is not one of the spec's slugs."""
    try:
        return ProviderSlug(provider)
    except ValueError:
        raise MeadowError("invalid id in the request path: not a known provider") from None


def provider_keys_list(*, timeout: Timeout) -> Call[ListProviderKeysResponse200]:
    return _call(
        list_provider_keys._get_kwargs(), _parser(list_provider_keys, ListProviderKeysResponse200), timeout=timeout
    )


def provider_keys_put(provider: str, *, body: Mapping[str, Any], timeout: Timeout) -> Call[ProviderKey]:
    kwargs = put_provider_key._get_kwargs(_provider(provider), body=_body(ProviderKeyWrite, body))
    return _call(kwargs, _parser(put_provider_key, ProviderKey), timeout=timeout)


def provider_keys_delete(provider: str, *, timeout: Timeout) -> Call[None]:
    return _call(delete_provider_key._get_kwargs(_provider(provider)), _none, timeout=timeout)


# Usage


def usage_get(*, query: Mapping[str, Any], timeout: Timeout) -> Call[UsageReport]:
    values = _given(**query)
    if "bucket" in values:
        values["bucket"] = GetUsageBucket(values["bucket"])
    if "group_by" in values:
        values["group_by"] = GetUsageGroupBy(values["group_by"])
    return _call(get_usage._get_kwargs(**values), _parser(get_usage, UsageReport), timeout=timeout)


def usage_list_requests(*, query: Mapping[str, Any], timeout: Timeout) -> Call[ListUsageRequestsResponse200]:
    values = _given(**query)
    if "status" in values:
        values["status"] = ListUsageRequestsStatus(values["status"])
    kwargs = list_usage_requests._get_kwargs(**values)
    return _call(kwargs, _parser(list_usage_requests, ListUsageRequestsResponse200), timeout=timeout)


__all__ = ["NOT_GIVEN", "NotGiven", "Call", "UNSET"]
