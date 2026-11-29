"""Errors raised by the Meadow client.

The classes and the status they map to follow the OpenAI Python SDK, so code
that already handles OpenAI errors reads the same way here.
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
    "NotFoundError",
    "ConflictError",
    "UnprocessableEntityError",
    "RateLimitError",
    "InternalServerError",
    "ExecStreamError",
    "ResponseTooLargeError",
    "InvalidResponseError",
]

MAX_ERROR_BODY = 1 << 20
MAX_MESSAGE = 500
MAX_FIELD = 128
_CREDENTIALS = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?(?:-----END [A-Z ]*PRIVATE KEY-----|$)"
    r"|mdw_[A-Za-z0-9_-]{8,}|sk-ant-[A-Za-z0-9_-]{8,}|sk-(?:proj-)?[A-Za-z0-9_-]{16,}|Bearer\s+\S+"
    r"|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{20,}|xai-[A-Za-z0-9]{16,}"
    r"|\bak-[A-Za-z0-9]{10,}|\bas-[A-Za-z0-9]{10,}|dtn_[A-Za-z0-9]{8,}|whsec_[A-Za-z0-9+/=_-]{8,}"
)
_CONTROL = re.compile(r"[\x00-\x1f\x7f-\x9f]")


Secrets = str | tuple[str, ...] | None


def _secret_values(secret: Secrets) -> list[str]:
    if secret is None:
        return []
    if isinstance(secret, str):
        return [secret] if secret else []
    return [s for s in secret if isinstance(s, str) and s]


def sanitize(text: Any, secret: Secrets = None, limit: int = MAX_MESSAGE) -> str | None:
    """Text from the server, safe to show: None unless it is a string; the
    client's key and every value in ``secret`` (the values this request
    sent, longest first) replaced by [redacted], then common credential
    shapes, then control characters escaped, then cut to `limit`
    characters. A secret the request did not send is caught only when it
    has one of the known shapes."""
    if not isinstance(text, str) or not text:
        return None
    value: str = text
    for known in sorted(_secret_values(secret), key=len, reverse=True):
        value = value.replace(known, "[redacted]")
    value = _CREDENTIALS.sub("[redacted]", value)
    value = _CONTROL.sub(lambda m: f"\\u{ord(m.group(0)):04x}", value)
    return value if len(value) <= limit else value[:limit] + "..."


def origin(url: str) -> str:
    """scheme://host[:port] of a URL, with no user name, password, path or
    query. A URL that does not parse gives a fixed phrase."""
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
    """One entry of `error.attempts` with every text value sanitized and
    anything that is not text, a number, a boolean or null left out."""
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


class MeadowError(Exception):
    """Base class of every error this package raises."""


class APIError(MeadowError):
    """A call to the Meadow API failed."""

    message: str
    request: httpx.Request | None

    def __init__(self, message: str, *, request: httpx.Request | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.request = request


class APIConnectionError(APIError):
    """No response came back: the connection failed or was cut.

    The message names only the kind of transport error. The transport's own
    exception, which a custom transport may fill with headers, is not
    chained: read it from ``transport_error``."""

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
        """The transport's exception. Unsanitized."""
        return self._transport_error

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.message!r})"


class APITimeoutError(APIConnectionError):
    """The call took longer than its timeout."""

    def __init__(self, *, request: httpx.Request | None = None, transport_error: BaseException | None = None) -> None:
        super().__init__("Request timed out.", request=request, transport_error=transport_error)


class ResponseTooLargeError(APIError):
    """A response body was larger than the client's limit: ``max_response_bytes``
    for JSON, ``max_download_bytes`` for a file. The body was not read further."""


class InvalidResponseError(APIError):
    """A success answer did not match the API schema. The message never
    quotes the answer; the parser's own exception is ``raw_error``."""

    def __init__(self, *, request: httpx.Request | None = None, raw_error: BaseException | None = None) -> None:
        super().__init__("the response did not match the API schema", request=request)
        self._raw_error = raw_error

    @property
    def raw_error(self) -> BaseException | None:
        """The parser's exception. Unsanitized."""
        return self._raw_error

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.message!r})"


def safe_text(text: Any, secret: Secrets = None) -> str:
    """The one way a message that holds any outside value is built: the
    sanitized text, or a fixed phrase when nothing is left."""
    return sanitize(text, secret) or "(no message)"


def transport_error(err: BaseException, *, request: httpx.Request | None, timed_out: bool) -> APIConnectionError:
    """The one way a transport exception becomes an SDK error: the kind is
    named, the raw exception is kept on ``transport_error`` and never chained."""
    if timed_out:
        return APITimeoutError(request=request, transport_error=err)
    return APIConnectionError(request=request, transport_error=err)


class APIStatusError(APIError):
    """Meadow answered with a 3xx, 4xx or 5xx status. A redirect is never
    followed: it is reported as this error.

    The fields come from Meadow's error envelope:
    ``{"error": {"type", "code", "message", "param", "attempts"}, "request_id"}``.
    Branch on ``status_code`` and ``code``. Every displayed field is
    sanitized: credentials redacted, control characters escaped, then cut
    (``message`` to 500 characters, the others to 128). The raw, unsanitized
    response is behind the ``body``, ``headers`` and ``response`` properties;
    nothing prints them.
    """

    status_code: int
    type: str | None
    code: str | None
    param: str | None
    request_id: str | None
    attempts: list[dict[str, Any]]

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
        attempts = error.get("attempts")
        self.attempts = (
            [_sanitize_attempt(a, secret) for a in attempts[:32] if isinstance(a, dict)]
            if isinstance(attempts, list)
            else []
        )
        request_id = body.get("request_id") if isinstance(body, dict) else None
        self.request_id = sanitize(request_id, secret, MAX_FIELD) or sanitize(
            response.headers.get("x-request-id"), secret, MAX_FIELD
        )

    @property
    def body(self) -> Any:
        """The raw response body, parsed as JSON when it is JSON. Unsanitized."""
        return self._raw_body

    @property
    def response(self) -> httpx.Response:
        """The raw response. Unsanitized."""
        return self._response

    @property
    def headers(self) -> httpx.Headers:
        """The raw response headers. Unsanitized."""
        return self._response.headers

    def __repr__(self) -> str:
        return f"{type(self).__name__}({str(self)!r})"

    def __str__(self) -> str:
        # The same text in every Meadow SDK:
        # "{status} {code}: {message} (request_id: {id})".
        head = f"{self.status_code} {self.code}" if self.code else f"{self.status_code}"
        text = f"{head}: {self.message or '(no message)'}"
        if self.request_id:
            text += f" (request_id: {self.request_id})"
        return text


class BadRequestError(APIStatusError):
    """400: the request is malformed or breaks a rule."""


class AuthenticationError(APIStatusError):
    """401: the key is missing, unknown, revoked or expired."""


class PermissionDeniedError(APIStatusError):
    """403: the key lacks a scope or a limit is spent."""


class NotFoundError(APIStatusError):
    """404: no such resource in this project, or no such route."""


class ConflictError(APIStatusError):
    """409: the current state refuses the request, such as a sandbox that is not running."""


class UnprocessableEntityError(APIStatusError):
    """422: no stored provider key can serve the request."""


class RateLimitError(APIStatusError):
    """429: too many requests. The client already retried as far as it may."""


class InternalServerError(APIStatusError):
    """5xx: Meadow or the vendor failed."""


class ExecStreamError(MeadowError):
    """A streamed command ended with an ``error`` event, or without an ``exit`` event."""

    def __init__(self, message: str, *, code: str | None = None, event: Any = None) -> None:
        super().__init__(message)
        self.message = message
        self.code = code
        self._event = event

    @property
    def event(self) -> Any:
        """The raw event. Unsanitized."""
        return self._event


_BY_STATUS: dict[int, type[APIStatusError]] = {
    400: BadRequestError,
    401: AuthenticationError,
    403: PermissionDeniedError,
    404: NotFoundError,
    409: ConflictError,
    422: UnprocessableEntityError,
    429: RateLimitError,
}


def _str(value: Any) -> str | None:
    return value if isinstance(value, str) and value else None


def parse_error_body(raw: bytes) -> Any:
    try:
        return json.loads(raw[:MAX_ERROR_BODY])
    except (ValueError, UnicodeDecodeError):
        return raw[:MAX_ERROR_BODY].decode("utf-8", "replace")


def status_error(response: httpx.Response, raw: bytes, secret: Secrets = None) -> APIStatusError:
    """The typed error for a response with a 3xx, 4xx or 5xx status."""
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
    if cls is None and response.status_code >= 500:
        cls = InternalServerError
    return (cls or APIStatusError)(message, response=response, body=body, secret=secret)


def stream_error(event: Any, secret: Secrets = None) -> ExecStreamError:
    """The error for an `error` event of a streamed command, sanitized like a status error."""
    data = getattr(event, "data", None)
    error = data.get("error") if isinstance(data, dict) else None
    error = error if isinstance(error, dict) else {}
    message = sanitize(error.get("message"), secret) or "the exec stream ended with an error event"
    return ExecStreamError(message, code=sanitize(error.get("code"), secret, MAX_FIELD), event=event)
