"""The errors the Meadow client raises.

Every error is a ``MeadowError``. The classes for HTTP statuses, and the
status each maps to, follow the OpenAI Python SDK, so code that handles
OpenAI errors reads the same way here::

    MeadowError
        APIError
            APIConnectionError
                APITimeoutError
            APIStatusError
                BadRequestError           400
                AuthenticationError       401
                PermissionDeniedError     403
                    FeatureDisabledError  403 feature_disabled
                NotFoundError             404
                ConflictError             409
                UnprocessableEntityError  422
                RateLimitError            429
                InternalServerError       5xx
            ResponseTooLargeError
            InvalidResponseError
        ExecStreamError
            ExecStreamTimeoutError
        CommandFailedError
        SandboxFailedError

Server text is sanitized before it reaches an error's message and its
display fields (``type``, ``code``, ``param``, ``request_id``,
``attempts``, ``details``): see ``sanitize``. The raw attributes kept for debugging are
not sanitized, and must not be logged: ``body``, ``response`` and
``headers`` of an ``APIStatusError``, ``event`` of an ``ExecStreamError``,
``transport_error`` and ``raw_error``.
"""

from __future__ import annotations

import json
import re
import urllib.parse
from typing import Any

import httpx2 as httpx

__all__ = [
    "MeadowError",
    "APIError",
    "APIConnectionError",
    "APITimeoutError",
    "APIStatusError",
    "BadRequestError",
    "AuthenticationError",
    "PermissionDeniedError",
    "FeatureDisabledError",
    "NotFoundError",
    "ConflictError",
    "UnprocessableEntityError",
    "RateLimitError",
    "InternalServerError",
    "ExecStreamError",
    "ExecStreamTimeoutError",
    "CommandFailedError",
    "SandboxFailedError",
    "ResponseTooLargeError",
    "InvalidResponseError",
]

# The most bytes of an error answer that are read and parsed.
MAX_ERROR_BODY = 1 << 20
# The most characters of a server message an error shows.
MAX_MESSAGE = 500
# The most characters of a short field (type, code, param, request id) an error shows.
MAX_FIELD = 128
# Common credential shapes, redacted from server text even when the request did not send them.
_CREDENTIALS = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?(?:-----END [A-Z ]*PRIVATE KEY-----|$)"
    r"|mdw_[A-Za-z0-9_-]{8,}|sk-ant-[A-Za-z0-9_-]{8,}|sk-(?:proj-)?[A-Za-z0-9_-]{16,}|Bearer\s+\S+"
    r"|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{20,}|xai-[A-Za-z0-9]{16,}"
    r"|\bak-[A-Za-z0-9]{10,}|\bas-[A-Za-z0-9]{10,}|dtn_[A-Za-z0-9]{8,}|whsec_[A-Za-z0-9+/=_-]{8,}"
)
_CONTROL = re.compile(r"[\x00-\x1f\x7f-\x9f]")

# The values to redact from server text: one string, several, or none.
Secrets = str | tuple[str, ...] | None


def _secret_values(secret: Secrets) -> list[str]:
    if secret is None:
        return []
    if isinstance(secret, str):
        return [secret] if secret else []
    return [s for s in secret if isinstance(s, str) and s]


def sanitize(text: Any, secret: Secrets = None, limit: int = MAX_MESSAGE) -> str | None:
    """Make text from the server safe to show.

    The steps, in order: every value in ``secret`` (the client's credential
    and the values this request sent, longest first) becomes
    ``[redacted]``; then every common credential shape; then control
    characters are escaped as ``\\uXXXX``; then the text is cut to
    ``limit`` characters. A secret the request did not send is caught only
    when it has one of the known shapes.

    Args:
        text: The server's value. Anything that is not a non-empty string gives None.
        secret: The values to redact.
        limit: The most characters to keep. Longer text ends with ``...``.

    Returns:
        The sanitized text, or None.
    """
    if not isinstance(text, str) or not text:
        return None
    value: str = text
    for known in sorted(_secret_values(secret), key=len, reverse=True):
        value = value.replace(known, "[redacted]")
    value = _CREDENTIALS.sub("[redacted]", value)
    value = _CONTROL.sub(lambda m: f"\\u{ord(m.group(0)):04x}", value)
    return value if len(value) <= limit else value[:limit] + "..."


def safe_text(text: Any, secret: Secrets = None) -> str:
    """The message for an error that holds any outside value: the sanitized
    text, or ``(no message)`` when nothing is left. Every such message is
    built here."""
    return sanitize(text, secret) or "(no message)"


def origin(url: str) -> str:
    """``scheme://host[:port]`` of ``url``, with no user name, password, path
    or query. A URL that does not parse gives ``an unreadable location``."""
    try:
        parts = urllib.parse.urlsplit(url)
        hostname = parts.hostname
        port = parts.port
    except ValueError:
        return "an unreadable location"
    if not hostname or not re.fullmatch(r"[a-z][a-z0-9+.-]*", parts.scheme):
        return "an unreadable location"
    host = f"[{hostname}]" if ":" in hostname else hostname
    return f"{parts.scheme}://{host}" + (f":{port}" if port else "")


def _sanitize_attempt(attempt: dict[str, Any], secret: Secrets) -> dict[str, Any]:
    """One entry of ``error.attempts``, with every text value sanitized and
    every value that is not text, a number, a boolean or null left out."""
    out: dict[str, Any] = {}
    for key, value in list(attempt.items())[:32]:
        name = sanitize(key, secret, MAX_FIELD)
        if name is None:
            continue
        if isinstance(value, str):
            out[name] = sanitize(value, secret)
        elif value is None or isinstance(value, bool | int | float):
            out[name] = value
    return out


def _sanitize_json(value: Any, secret: Secrets, depth: int = 0) -> Any:
    """A JSON value from the server with every string sanitized, keys
    included. Lists and objects keep their first 32 entries and end 8 levels
    down; a value that is not JSON is left out."""
    if isinstance(value, str):
        return sanitize(value, secret)
    if value is None or isinstance(value, bool | int | float):
        return value
    if depth >= 8:
        return None
    if isinstance(value, list):
        return [_sanitize_json(v, secret, depth + 1) for v in value[:32]]
    if isinstance(value, dict):
        out: dict[str, Any] = {}
        for key, item in list(value.items())[:32]:
            name = sanitize(key, secret, MAX_FIELD)
            if name is not None:
                out[name] = _sanitize_json(item, secret, depth + 1)
        return out
    return None


# The longest docs link an error keeps.
MAX_URL = 512


def _docs_url(value: Any, secret: Secrets) -> str | None:
    """``value`` when it is an ``https`` URL with a host and no user name or
    password, sanitized and at most ``MAX_URL`` characters, else None."""
    if not isinstance(value, str) or len(value) > MAX_URL:
        return None
    try:
        parts = urllib.parse.urlsplit(value)
    except ValueError:
        return None
    if parts.scheme != "https" or not parts.hostname or parts.username or parts.password:
        return None
    text = sanitize(value, secret, MAX_URL)
    return text if text == value else None


class MeadowError(Exception):
    """The base class of every error this package raises.

    A ``MeadowError`` itself means the client refused to send the call, or
    could not finish it on your side: a missing credential, an invalid
    argument or id, a sandbox that ended while ``wait_running`` waited, or a
    local file that could not be read or written. Such an error is raised
    before any request when it is about the arguments.

    Example::

        try:
            client.sandboxes.get(sandbox_id)
        except meadow.NotFoundError:
            ...  # the sandbox does not exist
        except meadow.MeadowError as err:
            print(err)
    """

    def __init__(self, *args: object, raw_error: BaseException | None = None) -> None:
        super().__init__(*args)
        self._raw_error = raw_error

    @property
    def raw_error(self) -> BaseException | None:
        """The exception behind a local failure, such as reading an upload
        source or writing a download, or None. Unsanitized, and never
        chained."""
        return self._raw_error


class APIError(MeadowError):
    """A call to the Meadow API failed.

    Attributes:
        message: What went wrong, safe to log.
        request: The request that failed, when one was sent.
    """

    message: str
    request: httpx.Request | None

    def __init__(self, message: str, *, request: httpx.Request | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.request = request


class APIConnectionError(APIError):
    """No answer came back: the connection could not be opened, or it was cut.

    The message names only the kind of transport error, such as
    ``Connection error (ReadError).``. The transport's own exception may
    hold headers, so it is not chained to this one: read it from
    ``transport_error``.
    """

    def __init__(
        self,
        message: str = "Connection error.",
        *,
        request: httpx.Request | None = None,
        transport_error: BaseException | None = None,
    ) -> None:
        if transport_error is not None:
            message = f"{message.rstrip('.')} ({type(transport_error).__name__})."
        super().__init__(message, request=request)
        self._transport_error = transport_error

    @property
    def transport_error(self) -> BaseException | None:
        """The transport's exception, unsanitized. Do not log it."""
        return self._transport_error

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.message!r})"


class APITimeoutError(APIConnectionError):
    """The call took longer than its ``timeout``. The limit covers every
    attempt, the waits between them and reading the answer."""

    def __init__(self, *, request: httpx.Request | None = None, transport_error: BaseException | None = None) -> None:
        super().__init__("Request timed out.", request=request, transport_error=transport_error)


def transport_error(err: BaseException, *, request: httpx.Request | None, timed_out: bool) -> APIConnectionError:
    """The SDK error for a transport exception: ``APITimeoutError`` or
    ``APIConnectionError``. The kind is named, and ``err`` is kept on
    ``transport_error``, never chained."""
    if timed_out:
        return APITimeoutError(request=request, transport_error=err)
    return APIConnectionError(request=request, transport_error=err)


class ResponseTooLargeError(APIError):
    """An answer was larger than the client's limit: ``max_response_bytes``
    for JSON, ``max_download_bytes`` for a file. The rest of the body was not
    read. Raise the limit on the client, or use ``download_file_to`` for a
    large file."""


class InvalidResponseError(APIError):
    """A success answer did not match the API schema.

    The message never quotes the answer. The parser's exception is
    ``raw_error``. This usually means the SDK is older than the server:
    upgrade the package.
    """

    def __init__(self, *, request: httpx.Request | None = None, raw_error: BaseException | None = None) -> None:
        super().__init__("the response did not match the API schema", request=request)
        self._raw_error = raw_error

    @property
    def raw_error(self) -> BaseException | None:
        """The parser's exception, unsanitized. Do not log it."""
        return self._raw_error

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.message!r})"


class APIStatusError(APIError):
    """Meadow answered with a 3xx, 4xx or 5xx status.

    A status with its own class raises that subclass. Any other status, such
    as 402, raises this class. A redirect is never followed: it is raised as
    this class and names only the scheme, host and port it pointed to.

    The fields come from Meadow's error body,
    ``{"error": {"type", "code", "message", "param", "hint", "docs_url", "attempts", "details"}, "request_id"}``.
    Branch on ``status_code`` and ``code``. Every field below is sanitized:
    credentials redacted, control characters escaped, then cut (``message``
    and ``hint`` to 500 characters, ``docs_url`` to 512, the others to 128).
    ``str(err)`` is the status, the code, the message and the request id,
    then the hint, the docs link and ``details`` as JSON when the answer has
    them::

        404 sandbox_not_found: no such sandbox (request_id: req_123)
        409 sandbox_paused: sandbox is paused (request_id: req_7) hint: resume it first docs: https://docs.usemeadow.ai/...
        400 no_eligible_provider: no provider ... (request_id: req_456) details: {"excluded":[...]}

    Attributes:
        status_code: The HTTP status.
        type: The error's type, such as ``invalid_request``, or None.
        code: The error's code, such as ``sandbox_not_found``, or None.
        param: The request field the error is about, or None.
        message: The server's message alone, or ``""`` when it sent none.
        request_id: The ``request_id`` of the body, else the ``x-request-id``
            header, or None. Quote it when you report a problem.
        hint: What to do about the error, or None when the answer has none.
        docs_url: An ``https`` link to the docs page about the error, or None
            when the answer has none or it is not an ``https`` URL.
        attempts: For a sandbox create, what happened at each provider it tried, as dicts.
        details: More about the error, such as ``{"excluded": [...]}`` for
            ``no_eligible_provider``: the providers the route left out and why.
            An empty dict when the answer has none.
    """

    status_code: int
    type: str | None
    code: str | None
    param: str | None
    request_id: str | None
    hint: str | None
    docs_url: str | None
    attempts: list[dict[str, Any]]
    details: dict[str, Any]

    def __init__(self, message: str, *, response: httpx.Response, body: Any, secret: Secrets = None) -> None:
        super().__init__(message, request=response.request)
        self._response = response
        self._raw_body = body
        self.status_code = response.status_code
        error = body.get("error") if isinstance(body, dict) else None
        error = error if isinstance(error, dict) else {}
        self.type = sanitize(error.get("type"), secret, MAX_FIELD)
        self.code = sanitize(error.get("code"), secret, MAX_FIELD)
        self.param = sanitize(error.get("param"), secret, MAX_FIELD)
        self.hint = sanitize(error.get("hint"), secret) or None
        self.docs_url = _docs_url(error.get("docs_url"), secret)
        attempts = error.get("attempts")
        self.attempts = (
            [_sanitize_attempt(a, secret) for a in attempts[:32] if isinstance(a, dict)]
            if isinstance(attempts, list)
            else []
        )
        details = _sanitize_json(error.get("details"), secret)
        self.details = details if isinstance(details, dict) else {}
        request_id = body.get("request_id") if isinstance(body, dict) else None
        self.request_id = sanitize(request_id, secret, MAX_FIELD) or sanitize(
            response.headers.get("x-request-id"), secret, MAX_FIELD
        )

    @property
    def body(self) -> Any:
        """The response body, parsed as JSON when it is JSON. Unsanitized: do not log it."""
        return self._raw_body

    @property
    def response(self) -> httpx.Response:
        """The response. Unsanitized: do not log it."""
        return self._response

    @property
    def headers(self) -> httpx.Headers:
        """The response headers. Unsanitized: do not log them."""
        return self._response.headers

    def __repr__(self) -> str:
        return f"{type(self).__name__}({str(self)!r})"

    def __str__(self) -> str:
        # "{status} {code}: {message} (request_id: {id})", as in the Node and Go SDKs.
        head = f"{self.status_code} {self.code}" if self.code else f"{self.status_code}"
        text = f"{head}: {self.message or '(no message)'}"
        if self.request_id:
            text += f" (request_id: {self.request_id})"
        if self.hint:
            text += f" hint: {self.hint}"
        if self.docs_url:
            text += f" docs: {self.docs_url}"
        if self.details:
            text += " details: " + (sanitize(json.dumps(self.details, separators=(",", ":"))) or "{}")
        return text


class BadRequestError(APIStatusError):
    """400: the request is malformed or breaks a rule. ``param`` names the field."""


class AuthenticationError(APIStatusError):
    """401: the key or session token is missing, unknown, revoked or expired."""


class PermissionDeniedError(APIStatusError):
    """403: the key lacks a scope, a limit is used up, or the call needs a
    session token (``code`` ``scope_missing``)."""


class FeatureDisabledError(PermissionDeniedError):
    """403 ``feature_disabled``: the call needs a feature that is off for the
    account or project, such as a sandbox provider (``provider-blaxel``),
    always-on sandboxes (``sandbox-always-on``) or the live desktop link
    (``desktop-stream``). The Meadow team turns features on;
    ``keys.get_current().features`` shows which are on.

    Attributes:
        feature: The feature's key, from ``details.feature``, or None when the
            answer has none.
    """

    feature: str | None

    def __init__(self, message: str, *, response: httpx.Response, body: Any, secret: Secrets = None) -> None:
        super().__init__(message, response=response, body=body, secret=secret)
        feature = self.details.get("feature")
        self.feature = feature[:MAX_FIELD] if isinstance(feature, str) else None


class NotFoundError(APIStatusError):
    """404: no such resource in this project, or no such route."""


class ConflictError(APIStatusError):
    """409: the current state refuses the request, such as a sandbox that is not running."""


class UnprocessableEntityError(APIStatusError):
    """422: no stored provider key can serve the request. ``attempts`` says
    what each provider did."""


class RateLimitError(APIStatusError):
    """429: too many requests. The client already retried as often as
    ``max_retries`` allows."""


class InternalServerError(APIStatusError):
    """5xx: Meadow or the provider failed. A call that is safe to repeat was
    already retried."""


class ExecStreamError(MeadowError):
    """A streamed command ended badly: with an ``error`` event, without an
    ``exit`` event, with an ``exit`` event that has no valid ``exit_code``,
    or with a line or an event over the size limit.

    Attributes:
        message: What went wrong, sanitized like an API error's message.
        code: The ``code`` of an ``error`` event, sanitized, or None.
    """

    def __init__(self, message: str, *, code: str | None = None, event: Any = None) -> None:
        super().__init__(message)
        self.message = message
        self.code = code
        self._event = event

    @property
    def event(self) -> Any:
        """The ``error`` event as received, or None. Unsanitized: do not log it."""
        return self._event


class ExecStreamTimeoutError(ExecStreamError):
    """A streamed command sent nothing for ``idle_timeout`` seconds, so the
    stream was closed. The connection or the server may be gone. The command
    may still be running in the sandbox, up to its ``timeout_seconds``, and
    it has no id to stop it by: run a command you may need to stop with
    ``exec_background``.

    Attributes:
        idle_timeout: The seconds the stream was quiet.
    """

    def __init__(self, *, idle_timeout: float) -> None:
        super().__init__(
            f"the exec stream sent nothing for {idle_timeout:g} seconds; "
            "the command may still be running until its timeout_seconds"
        )
        self.idle_timeout = idle_timeout


class CommandFailedError(MeadowError):
    """A command run with ``check=True`` ended with an exit code other than 0,
    or, for ``wait_exec``, without one (it was killed or failed to start).

    The message names the exit code only, such as
    ``command exited with code 2``, and says when the command was killed at
    its ``timeout_seconds``. The output is on the error, not in its message
    or its ``repr()``, since a command's output can hold secrets.

    Attributes:
        exit_code: The command's exit code, or None when it has none.
        stdout: What the command wrote to standard output, as the API
            returned it (a long output may be cut: see ``stdout_truncated``
            on the result).
        stderr: What the command wrote to standard error.
        timed_out: True when the command was killed at its ``timeout_seconds``.
        exec_id: The background command's id, or None for a command run with
            ``exec`` or ``exec_stream``.
    """

    def __init__(
        self,
        *,
        exit_code: int | None,
        stdout: str,
        stderr: str,
        timed_out: bool = False,
        exec_id: str | None = None,
    ) -> None:
        message = "command ended without an exit code" if exit_code is None else f"command exited with code {exit_code}"
        if timed_out:
            message += " (killed at its timeout_seconds)"
        super().__init__(message)
        self.message = message
        self.exit_code = exit_code
        self.stdout = stdout
        self.stderr = stderr
        self.timed_out = timed_out
        self.exec_id = exec_id

    def __repr__(self) -> str:
        return f"CommandFailedError(exit_code={self.exit_code!r}, timed_out={self.timed_out!r})"


class SandboxFailedError(MeadowError):
    """A sandbox create ended with a sandbox in ``failed``: ``create`` (with or
    without ``wait``), ``create_batch``, or ``wait_running`` saw it.

    The message names the sandbox, its ``failure_reason``, the request id and
    what the providers said, such as::

        sandbox sbx_123 failed: image_pull_failed (request id req_456): daytona: pull access denied

    Every field is sanitized like an ``APIStatusError``'s.

    Attributes:
        message: The text above.
        sandbox_id: The failed sandbox, or None for a copy of a batch that was
            never created (its ``code`` is then the batch item's error code).
        code: The sandbox's ``failure_reason``, such as ``image_pull_failed``,
            or None when it has none.
        request_id: The ``x-request-id`` of the answer that showed the failure.
        attempts: What happened at each provider the create tried, as dicts.
        started_sandbox_ids: For ``create_batch``, the ids of the copies that
            did not fail. They are running or starting and cost money until
            you delete them. Empty otherwise.
        spend_code: Why a spend check stopped the create, from the first
            attempt that has one (``key_spend_limit_exceeded`` or
            ``budget_exceeded``), or None.
    """

    def __init__(
        self,
        message: str,
        *,
        sandbox_id: str | None,
        code: str | None,
        request_id: str | None,
        attempts: list[dict[str, Any]],
        started_sandbox_ids: list[str] | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.sandbox_id = sandbox_id
        self.code = code
        self.request_id = request_id
        self.attempts = attempts
        self.started_sandbox_ids = started_sandbox_ids or []
        self.spend_code = next(
            (a["spend_code"] for a in attempts if isinstance(a.get("spend_code"), str) and a["spend_code"]), None
        )


def sandbox_failed(
    *,
    sandbox_id: Any,
    code: Any,
    request_id: Any,
    attempts: Any,
    error_message: Any = None,
    started_sandbox_ids: list[str] | None = None,
    failed_count: int = 1,
    secret: Secrets = None,
) -> SandboxFailedError:
    """The ``SandboxFailedError`` for a failed sandbox, or for a copy of a batch
    that carries an ``error`` in place of a sandbox.

    Args:
        sandbox_id: The sandbox's id, or None for a copy that was never created.
        code: Its ``failure_reason``, or the batch item's error code.
        request_id: The ``x-request-id`` of the answer.
        attempts: Its ``attempts`` as dicts.
        error_message: The batch item's error message, for a copy with no sandbox.
        started_sandbox_ids: The copies of a batch that did not fail.
        failed_count: How many copies of a batch failed.
        secret: The values to redact.
    """
    sid = sanitize(sandbox_id, secret, MAX_FIELD)
    reason = sanitize(code, secret, MAX_FIELD)
    rid = sanitize(request_id, secret, MAX_FIELD)
    clean = (
        [_sanitize_attempt(a, secret) for a in attempts[:32] if isinstance(a, dict)]
        if isinstance(attempts, list)
        else []
    )
    said = [
        f"{a.get('provider') or 'a provider'}: {a['detail']}"
        for a in clean
        if a.get("outcome") != "served" and isinstance(a.get("detail"), str) and a["detail"]
    ]
    if not said and isinstance(error_message, str) and error_message:
        said = [error_message]
    text = f"sandbox {sid} failed" if sid else "a sandbox of the batch was not created"
    text += f": {reason or 'no failure_reason'}"
    spend = next((a["spend_code"] for a in clean if isinstance(a.get("spend_code"), str) and a["spend_code"]), None)
    if spend:
        text += f" ({spend})"
    if rid:
        text += f" (request id {rid})"
    if said:
        text += ": " + "; ".join(said)
    if failed_count > 1:
        text += f" ({failed_count} copies failed)"
    return SandboxFailedError(
        safe_text(text, secret),
        sandbox_id=sid,
        code=reason,
        request_id=rid,
        attempts=clean,
        started_sandbox_ids=list(started_sandbox_ids or []),
    )


_BY_STATUS: dict[int, type[APIStatusError]] = {
    400: BadRequestError,
    401: AuthenticationError,
    403: PermissionDeniedError,
    404: NotFoundError,
    409: ConflictError,
    422: UnprocessableEntityError,
    429: RateLimitError,
}


def parse_error_body(raw: bytes) -> Any:
    """The first ``MAX_ERROR_BODY`` bytes of an error answer, as JSON, or as
    text when they are not JSON."""
    try:
        return json.loads(raw[:MAX_ERROR_BODY])
    except (ValueError, UnicodeDecodeError):
        return raw[:MAX_ERROR_BODY].decode("utf-8", "replace")


def status_error(response: httpx.Response, raw: bytes, secret: Secrets = None) -> APIStatusError:
    """The typed error for an answer with a 3xx, 4xx or 5xx status.

    Args:
        response: The answer. Its body is not read here.
        raw: The bytes of the body that were read.
        secret: The values to redact from the server's text.
    """
    body = parse_error_body(raw)
    message: str | None = None
    if 300 <= response.status_code < 400:
        where = origin(response.headers.get("location", ""))
        message = sanitize(
            f"Meadow answered with a redirect ({response.status_code}) to {where}; redirects are not followed",
            secret,
        )
    else:
        if isinstance(body, dict) and isinstance(body.get("error"), dict):
            message = sanitize(body["error"].get("message"), secret)
        if message is None:
            message = sanitize(body, secret)
    if message is None:
        # No server message: str(err) shows "(no message)".
        message = ""
    cls = _BY_STATUS.get(response.status_code)
    error = body.get("error") if isinstance(body, dict) else None
    if response.status_code == 403 and isinstance(error, dict) and error.get("code") == "feature_disabled":
        cls = FeatureDisabledError
    if cls is None and response.status_code >= 500:
        cls = InternalServerError
    return (cls or APIStatusError)(message, response=response, body=body, secret=secret)


def stream_error(event: Any, secret: Secrets = None) -> ExecStreamError:
    """The error for an ``error`` event of a streamed command, sanitized like a status error."""
    data = getattr(event, "data", None)
    error = data.get("error") if isinstance(data, dict) else None
    error = error if isinstance(error, dict) else {}
    message = sanitize(error.get("message"), secret) or "the exec stream ended with an error event"
    return ExecStreamError(message, code=sanitize(error.get("code"), secret, MAX_FIELD), event=event)
