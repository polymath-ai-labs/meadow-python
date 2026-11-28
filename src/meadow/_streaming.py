"""Server-sent events of a streamed command (``POST .../exec`` with ``stream``)."""

from __future__ import annotations

import json
from collections.abc import Iterator
from dataclasses import dataclass, field
from typing import Any

MAX_LINE = 1 << 20
MAX_EVENT = 4 << 20
KNOWN_EVENTS = frozenset({"stdout", "stderr", "exit", "error"})


class StreamTooLarge(ValueError):
    """A line or an event of the stream is over its bound. Its message is
    built from constants only (``safe_message``)."""

    @property
    def safe_message(self) -> str:
        return str(self.args[0]) if self.args else "the exec stream was too large"


class LineReader:
    """Splits a byte stream into lines, and refuses a line longer than MAX_LINE
    before it is held in memory."""

    def __init__(self) -> None:
        self._buffer = b""

    def feed(self, chunk: bytes) -> Iterator[str]:
        self._buffer += chunk
        while True:
            end = self._buffer.find(b"\n")
            if end < 0:
                if len(self._buffer) > MAX_LINE:
                    raise StreamTooLarge(f"a line of the exec stream is longer than {MAX_LINE} bytes")
                return
            if end > MAX_LINE:
                raise StreamTooLarge(f"a line of the exec stream is longer than {MAX_LINE} bytes")
            line, self._buffer = self._buffer[:end], self._buffer[end + 1 :]
            yield line.decode("utf-8", "replace")

    def flush(self) -> Iterator[str]:
        if self._buffer:
            line, self._buffer = self._buffer, b""
            yield line.decode("utf-8", "replace")


@dataclass(frozen=True)
class ExecEvent:
    """One event of a streamed command.

    ``event`` is ``stdout``, ``stderr``, ``exit`` or ``error``. For ``stdout``
    and ``stderr`` ``text`` is the chunk of output. For ``exit``,
    ``exit_code`` and ``timed_out`` are set.
    """

    event: str
    data: Any = field(repr=False)

    def __repr__(self) -> str:
        if self.event in ("stdout", "stderr"):
            return f"ExecEvent(event={self.event!r}, text=<{len(self.text)} characters>)"
        if self.event == "exit":
            return f"ExecEvent(event='exit', exit_code={self.exit_code!r}, timed_out={self.timed_out!r})"
        return f"ExecEvent(event={self.event!r})"

    @property
    def text(self) -> str:
        return self.data if isinstance(self.data, str) else ""

    @property
    def exit_code(self) -> int | None:
        value = self.data.get("exit_code") if isinstance(self.data, dict) else None
        return value if isinstance(value, int) else None

    @property
    def timed_out(self) -> bool:
        return bool(isinstance(self.data, dict) and self.data.get("timed_out"))


class SSEDecoder:
    """Turns lines of a ``text/event-stream`` body into events, as the WHATWG
    rules say: ``event:`` and ``data:`` fields, a blank line ends an event, a
    line that starts with ``:`` is a comment."""

    def __init__(self) -> None:
        self._event = ""
        self._data: list[str] = []
        self._size = 0

    def feed(self, line: str) -> Iterator[ExecEvent]:
        line = line.rstrip("\r\n")
        if line == "":
            yield from self.flush()
            return
        if line.startswith(":"):
            return
        name, _, value = line.partition(":")
        value = value[1:] if value.startswith(" ") else value
        if name == "event":
            self._event = value[:64]
        elif name == "data":
            self._size += len(value) + 1
            if self._size > MAX_EVENT:
                raise StreamTooLarge(f"an event of the exec stream is larger than {MAX_EVENT} bytes")
            self._data.append(value)

    def flush(self) -> Iterator[ExecEvent]:
        if not self._data and not self._event:
            return
        raw = "\n".join(self._data)
        event = self._event or "message"
        self._event, self._data, self._size = "", [], 0
        try:
            data: Any = json.loads(raw) if raw else None
        except ValueError:
            data = raw
        yield ExecEvent(event=event, data=data)
