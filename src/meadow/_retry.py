"""When to send a call again, and how long to wait first.

At most three sends. A 429 is retried for every call. A 5xx, a timeout or a
lost connection is retried only for a call that is safe to repeat, and a
503 that the server marks safe (``x-should-retry: true`` with
``server_restarting`` or ``database_unavailable``) is retried for every call.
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

_UNSAFE = (
    ("POST", re.compile(r"^/v1/keys$")),
    ("POST", re.compile(r"^/v1/keys/[^/]+/rotate$")),
    ("POST", re.compile(r"^/v1/projects$")),
    ("POST", re.compile(r"^/v1/images$")),
    ("POST", re.compile(r"^/v1/sandboxes/[^/]+/exec$")),
    ("POST", re.compile(r"^/v1/sandboxes/[^/]+/execs/[^/]+/stdin$")),
    ("POST", re.compile(r"^/v1/invites$")),
    ("POST", re.compile(r"^/v1/invites/[^/]+/accept$")),
    ("POST", re.compile(r"^/v1/access-requests$")),
)
_PROJECT = re.compile(r"^/v1/projects/[^/]+$")
_SANDBOX_CREATE = re.compile(r"^/v1/sandboxes$")
_SERVER_SAYS_RETRY = frozenset({"server_restarting", "database_unavailable"})


def replay_safe(method: str, path: str, body: Any = None, *, idempotency_key: bool = True) -> bool:
    """False for the calls that are sent once after an ambiguous failure,
    because a second send could repeat a side effect: minting or rotating a
    key, creating a project, creating an image (a failed create is not saved
    for replay, so a retry can start a second build), rotating a project's
    webhook secret, running a command, writing stdin, creating or accepting
    an invite, and asking for access. A sandbox create is safe: the server
    replays it by its Idempotency-Key, so without one (a session token sends
    none) it is sent once too. A route preview, a provider key check
    and the people calls that set a value (a role, a project member, the
    preferences) are safe to repeat."""
    method = method.upper()
    if any(method == m and pattern.match(path) for m, pattern in _UNSAFE):
        return False
    if method == "PATCH" and _PROJECT.match(path) and isinstance(body, dict) and body.get("rotate_webhook_secret"):
        return False
    if method == "POST" and _SANDBOX_CREATE.match(path) and not idempotency_key:
        return False
    return True


def retries_status(status: int, code: str | None, headers: Mapping[str, str], safe: bool) -> bool:
    if status == 429:
        return True
    if status < 500:
        return False
    if safe:
        return True
    return status == 503 and headers.get("x-should-retry", "").lower() == "true" and code in _SERVER_SAYS_RETRY


def retry_after(headers: Mapping[str, str], now: float | None = None) -> float | None:
    """Seconds from the ``retry-after`` header, in seconds or as an HTTP date.
    None when the header is missing or cannot be read, so the caller backs
    off on its own."""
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
    """0.5 seconds doubled per try, at most 60, then a point in its upper half."""
    delay = min(INITIAL_DELAY * 2.0 ** min(attempt, 16), MAX_DELAY)
    draw = rng.random() if rng is not None else random.random()
    return delay / 2 + draw * delay / 2


def delay_before_retry(attempt: int, headers: Mapping[str, str]) -> float | None:
    """The wait before try ``attempt + 1``, or None when the server asked for
    more than 60 seconds, so the error is returned instead."""
    asked = retry_after(headers)
    if asked is None:
        return backoff(attempt)
    return asked if asked <= MAX_DELAY else None
