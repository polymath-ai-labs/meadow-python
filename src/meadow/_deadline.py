"""The call deadline on the body read itself.

``_body_chunks`` reads every body through ``achunks`` (async client) or
``chunks`` (sync client), so a read that stalls ends at the call's deadline
instead of after the next chunk arrives.

- Async: each wait for the next chunk is bounded by the time left.
- Sync: a timer shuts down the connection's socket when the deadline
  passes, which ends a blocked read; the read then reports the timeout.
  A transport that exposes no socket (such as a test transport) gets the
  check between chunks only.
"""

from __future__ import annotations

import asyncio
import socket
import threading
import time
from collections.abc import AsyncIterator, Iterator
from typing import Any


class DeadlinePassed(Exception):
    """The call's deadline passed while a body was being read."""


async def achunks(source: AsyncIterator[bytes], deadline: float | None, response: Any = None) -> AsyncIterator[bytes]:
    iterator = source.__aiter__()
    while True:
        if deadline is None:
            try:
                chunk = await iterator.__anext__()
            except StopAsyncIteration:
                return
        else:
            left = deadline - time.monotonic()
            if left <= 0:
                raise DeadlinePassed
            try:
                chunk = await asyncio.wait_for(iterator.__anext__(), left)
            except StopAsyncIteration:
                return
            except TimeoutError:
                raise DeadlinePassed from None
        yield chunk


def _socket_of(response: Any) -> socket.socket | None:
    stream = getattr(response, "extensions", {}).get("network_stream")
    get = getattr(stream, "get_extra_info", None)
    sock = get("socket") if callable(get) else None
    return sock if isinstance(sock, socket.socket) else None


def chunks(source: Iterator[bytes], deadline: float | None, response: Any = None) -> Iterator[bytes]:
    if deadline is None:
        yield from source
        return
    fired = threading.Event()
    sock = _socket_of(response)

    def stop() -> None:
        fired.set()
        if sock is not None:
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass

    timer = threading.Timer(max(0.0, deadline - time.monotonic()), stop)
    timer.daemon = True
    timer.start()
    try:
        for chunk in source:
            if fired.is_set() or time.monotonic() > deadline:
                raise DeadlinePassed
            yield chunk
    except DeadlinePassed:
        raise
    except Exception:
        if fired.is_set():
            raise DeadlinePassed from None
        raise
    finally:
        timer.cancel()
