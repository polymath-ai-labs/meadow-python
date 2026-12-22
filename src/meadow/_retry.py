"""When to send a call again, and how long to wait first.

A call is sent at most ``1 + max_retries`` times (3 by default):

- A 429 is retried for every call.
- A 5xx, a timeout or a lost connection is retried only for a call that is
  safe to repeat (``replay_safe``).
- A 503 that the server marks safe (``x-should-retry: true`` with the code
  ``server_restarting`` or ``database_unavailable``) is retried for every call.
- A connection that could not be opened is retried for every call, since
  nothing was sent.

The wait is the server's ``retry-after`` when it sent one, else an
exponential backoff with jitter. A ``retry-after`` over 60 seconds is not
waited for: the error is raised instead.
"""

from __future__ import annotations

import email.utils
import math
import random
import re
import time
from collections.abc import Mapping
from typing import Any

DEFAULT_MAX_RETRIES = 2
INITIAL_DELAY = 0.5
MAX_DELAY = 60.0

# The calls a second send could repeat a side effect of.
_UNSAFE = (
    ("POST", re.compile(r"^/v1/keys$")),
    ("POST", re.compile(r"^/v1/keys/[^/]+/rotate$")),
    ("POST", re.compile(r"^/v1/projects$")),
    ("POST", re.compile(r"^/v1/images$")),
    ("POST", re.compile(r"^/v1/machines/[^/]+/exec$")),
    ("POST", re.compile(r"^/v1/machines/[^/]+/execs/[^/]+/stdin$")),
    ("POST", re.compile(r"^/v1/machines/[^/]+/desktop/input$")),
    ("POST", re.compile(r"^/v1/machines/[^/]+/desktop/actions$")),
    ("POST", re.compile(r"^/v1/machines/[^/]+/code$")),
    ("POST", re.compile(r"^/v1/machines/[^/]+/files/(move|replace)$")),
    ("POST", re.compile(r"^/v1/machines/[^/]+/machine-secrets$")),
    ("POST", re.compile(r"^/v1/networks$")),
    ("POST", re.compile(r"^/v1/agent-profiles$")),
    ("POST", re.compile(r"^/v1/invites$")),
    ("POST", re.compile(r"^/v1/invites/[^/]+/accept$")),
    ("POST", re.compile(r"^/v1/invites/[^/]+/resend$")),
    ("POST", re.compile(r"^/v1/access-requests$")),
)
_PROJECT = re.compile(r"^/v1/projects/[^/]+$")
# Creates the server replays by their Idempotency-Key.
_KEYED_CREATE = re.compile(r"^/v1/machines$|^/v1/machines/[^/]+/(snapshot|fork)$|^/v1/volumes$")
_SERVER_SAYS_RETRY = frozenset({"server_restarting", "database_unavailable"})


def replay_safe(method: str, path: str, body: Any = None, *, idempotency_key: bool = True) -> bool:
    """Whether a call may be sent again after a 5xx, a timeout or a lost connection.

    These are not sent again after such a failure, because a second send
    could repeat a side effect. Like every call, they are still retried
    after a 429, a 503 the server marks safe, and a connection that could
    not be opened:

    - minting or rotating a key;
    - creating a project;
    - creating an image (the server does not keep a failed create for
      replay, so a retry could start a second build);
    - a project update that rotates the webhook secret;
    - running a command or code, and writing to a command's stdin;
    - a desktop input or a batch of them (a second send would click or type again);
    - moving a file, or replacing text in files (a second replace could
      change the new text);
    - attaching a machine secret (a retry after a lost answer would return 409
      conflict);
    - creating a private network;
    - creating a personal agent profile;
    - creating, accepting or emailing again an invite;
    - an access request;
    - a machine create, a fork, a snapshot or a volume create without an
      ``Idempotency-Key``. With one, the server replays the first create, so
      a retry is safe.

    Everything else is safe to repeat, including a route preview, a provider
    key check and the people calls that set a value (a role, a project
    member, the preferences).

    Args:
        method: The HTTP method.
        path: The request path, such as ``/v1/keys``.
        body: The JSON body, read for ``rotate_webhook_secret``.
        idempotency_key: Whether the request carries an ``Idempotency-Key``.
    """
    method = method.upper()
    if any(method == m and pattern.match(path) for m, pattern in _UNSAFE):
        return False
    if method == "PATCH" and _PROJECT.match(path) and isinstance(body, dict) and body.get("rotate_webhook_secret"):
        return False
    if method == "POST" and _KEYED_CREATE.match(path) and not idempotency_key:
        return False
    return True


def should_retry_status(status: int, code: str | None, headers: Mapping[str, str], safe: bool) -> bool:
    """Whether an answer with this status may be retried.

    Args:
        status: The HTTP status.
        code: The ``error.code`` of the answer, or None.
        headers: The answer's headers, read for ``x-should-retry``.
        safe: Whether the call is safe to repeat (``replay_safe``).
    """
    if status == 429:
        return True
    if status < 500:
        return False
    if safe:
        return True
    return status == 503 and headers.get("x-should-retry", "").lower() == "true" and code in _SERVER_SAYS_RETRY


def retry_after(headers: Mapping[str, str], now: float | None = None) -> float | None:
    """The seconds the ``retry-after`` header asks for, as a number of
    seconds or an HTTP date. None when the header is missing or cannot be
    read, so the caller backs off on its own.

    Args:
        headers: The answer's headers.
        now: The current time for an HTTP date, in seconds since the epoch.
            Defaults to ``time.time()``.
    """
    value = (headers.get("retry-after") or "").strip()
    if not value:
        return None
    try:
        seconds = float(value)
    except ValueError:
        try:
            parsed = email.utils.parsedate_to_datetime(value)
            seconds = float(parsed.timestamp()) - (time.time() if now is None else now)
        except (TypeError, ValueError, IndexError, OverflowError):
            return None
    if not math.isfinite(seconds):
        return None
    return max(seconds, 0.0)


def backoff(attempt: int, rng: random.Random | None = None) -> float:
    """The wait after try ``attempt`` (0 for the first) when the server named
    none: 0.5 seconds doubled per try, at most 60, then a random point in the
    upper half of that."""
    delay = min(INITIAL_DELAY * 2.0 ** min(attempt, 16), MAX_DELAY)
    draw = rng.random() if rng is not None else random.random()
    return delay / 2 + draw * delay / 2


def delay_before_retry(attempt: int, headers: Mapping[str, str]) -> float | None:
    """The wait before the next try, or None when the server asked for more
    than 60 seconds, so the error is raised instead of waited out."""
    asked = retry_after(headers)
    if asked is None:
        return backoff(attempt)
    return asked if asked <= MAX_DELAY else None
