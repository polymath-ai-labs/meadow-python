"""The server-sent events of a streamed command (``POST .../exec`` with
``stream``), of a file watch (``GET .../files/watch``) and of a streamed
code run (``POST .../code`` with ``stream``).

``ExecStreamParser`` turns the raw body into ``ExecEvent`` objects: it splits
the bytes into lines (``LineReader``), the lines into events
(``SSEDecoder``), and keeps the event types the API defines. A file watch
uses the same parser with its own event types, and turns each event into a
``FileWatchEvent``. A code run does the same with ``CodeRunEvent``.
"""

from __future__ import annotations

import json
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from typing import Any

# The longest line of the stream, in bytes.
MAX_LINE = 1 << 20
# The largest event of the stream (the sum of its data lines), in bytes.
MAX_EVENT = 4 << 20
KNOWN_EVENTS = frozenset({"stdout", "stderr", "exit", "error"})
WATCH_EVENTS = frozenset({"ready", "created", "modified", "deleted", "end", "error"})
WATCH_CHANGES = frozenset({"created", "modified", "deleted"})
CODE_EVENTS = frozenset({"stdout", "stderr", "result", "error", "done"})


class StreamTooLarge(ValueError):
    """A line or an event of the stream is over its limit. The message is
    built from constants only, so ``safe_message`` may be shown."""

    @property
    def safe_message(self) -> str:
        return str(self.args[0]) if self.args else "the exec stream was too large"


class LineReader:
    """Splits a byte stream into lines, and refuses a line longer than
    ``MAX_LINE`` before it is held in memory."""

    def __init__(self) -> None:
        self._buffer = b""

    def feed(self, chunk: bytes) -> Iterator[str]:
        """Yield each line that ``chunk`` completes, without its newline."""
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
        """Yield the last line when the stream ended without a newline."""
        if self._buffer:
            line, self._buffer = self._buffer, b""
            yield line.decode("utf-8", "replace")


@dataclass(frozen=True)
class ExecEvent:
    """One event of a streamed command, with the API's field names.

    Attributes:
        event: ``stdout``, ``stderr``, ``exit`` or ``error``.
        data: For ``stdout`` and ``stderr``, the chunk of output, a string.
            For ``exit`` and ``error``, the event's JSON object as a dict.

    ``repr()`` shows the length of the output, never the output itself.

    Example::

        for event in sandbox.exec_stream("make test"):
            if event.event == "stdout":
                print(event.data, end="")
            elif event.event == "exit":
                print("exit code", event.exit_code)
    """

    event: str
    data: Any = field(repr=False)

    def __repr__(self) -> str:
        if self.event in ("stdout", "stderr"):
            size = len(self.data) if isinstance(self.data, str) else 0
            return f"ExecEvent(event={self.event!r}, data=<{size} characters>)"
        if self.event == "exit":
            return f"ExecEvent(event='exit', exit_code={self.exit_code!r}, timed_out={self.timed_out!r})"
        return f"ExecEvent(event={self.event!r})"

    @property
    def exit_code(self) -> int | None:
        """The command's exit code on the ``exit`` event, else None."""
        value = self.data.get("exit_code") if isinstance(self.data, dict) else None
        return value if isinstance(value, int) else None

    @property
    def timed_out(self) -> bool:
        """True on the ``exit`` event of a command killed at its ``timeout_seconds``."""
        return bool(isinstance(self.data, dict) and self.data.get("timed_out"))


@dataclass(frozen=True)
class FileWatchEvent:
    """One event of a file watch (``sandbox.files.watch``), with the API's names.

    Attributes:
        event: ``ready`` (the watch started), ``created``, ``modified`` or
            ``deleted`` (an entry of the directory changed), or ``end`` (the
            watch ended; ``reason`` says why).
        data: The event's JSON object as a dict.

    ``repr()`` shows the event type only: a path can be private.

    Example::

        for change in sandbox.files.watch("/tmp/project"):
            if change.entry is not None:
                print(change.event, change.entry.path)
    """

    event: str
    data: Any = field(repr=False)

    def __repr__(self) -> str:
        return f"FileWatchEvent(event={self.event!r})"

    @property
    def entry(self) -> Any:
        """The changed entry as a ``meadow.types.FileEntry`` on a ``created``,
        ``modified`` or ``deleted`` event, else None. A ``deleted`` entry is
        as it was last read."""
        if self.event not in WATCH_CHANGES or not isinstance(self.data, dict):
            return None
        from ._generated.models import FileEntry

        return FileEntry.from_dict(self.data)

    @property
    def reason(self) -> str | None:
        """Why the watch ended on the ``end`` event (``idle_timeout``,
        ``max_duration`` or ``sandbox_stopped``), else None."""
        value = self.data.get("reason") if self.event == "end" and isinstance(self.data, dict) else None
        return value if isinstance(value, str) else None


@dataclass(frozen=True)
class CodeRunEvent:
    """One event of a streamed code run (``sandbox.code.run_stream``), with
    the API's names.

    Attributes:
        event: ``stdout`` or ``stderr`` (output as it is printed), ``result``
            (a value the code produced), ``error`` (the code raised or timed
            out) or ``done`` (the run ended).
        data: The event's data: a string, or its JSON object as a dict.

    ``repr()`` shows the event type only: output can hold secrets.

    Example::

        for event in sandbox.code.run_stream("print('hi')"):
            if event.event == "stdout":
                print(event.text, end="")
    """

    event: str
    data: Any = field(repr=False)

    def __repr__(self) -> str:
        return f"CodeRunEvent(event={self.event!r})"

    @property
    def text(self) -> str | None:
        """The output on a ``stdout`` or ``stderr`` event, else None. Output
        sent as an object is read from its ``text`` field."""
        if self.event not in ("stdout", "stderr"):
            return None
        if isinstance(self.data, str):
            return self.data
        value = self.data.get("text") if isinstance(self.data, dict) else None
        return value if isinstance(value, str) else None

    @property
    def result(self) -> Any:
        """The value as a ``meadow.types.CodeResult`` on a ``result`` event, else None."""
        if self.event != "result" or not isinstance(self.data, dict):
            return None
        from ._generated.models import CodeResult

        return CodeResult.from_dict(self.data)

    @property
    def error(self) -> Any:
        """The error as a ``meadow.types.CodeError`` on an ``error`` event
        that carries ``name``, ``value`` and ``traceback``, else None."""
        if self.event != "error" or not isinstance(self.data, dict):
            return None
        from ._generated.models import CodeError

        try:
            return CodeError.from_dict(self.data)
        except (KeyError, TypeError, ValueError):
            return None


class SSEDecoder:
    """Turns lines of a ``text/event-stream`` body into events, by the WHATWG
    rules: ``event:`` and ``data:`` fields, a blank line ends an event, and a
    line that starts with ``:`` is a comment. ``data`` that is JSON is
    parsed; other text is kept as a string."""

    def __init__(self) -> None:
        self._event = ""
        self._data: list[str] = []
        self._size = 0

    def feed(self, line: str) -> Iterator[ExecEvent]:
        """Read one line, and yield the event it ends, if any."""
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
        """Yield the event read so far, if any, and start a new one."""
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


class ExecStreamParser:
    """The events of a streamed command, from its raw body.

    Call ``feed`` with each chunk of the body, then ``finish`` once the body
    ends. Both yield only the event types in ``KNOWN_EVENTS``; others, such
    as a keep-alive, are skipped. Both raise ``StreamTooLarge`` for a line
    or an event over its limit.
    """

    def __init__(self, known: frozenset[str] = KNOWN_EVENTS) -> None:
        self._lines = LineReader()
        self._decoder = SSEDecoder()
        self._kinds = known

    def feed(self, chunk: bytes) -> Iterator[ExecEvent]:
        """Yield each event that ``chunk`` completes."""
        yield from self._known(self._lines.feed(chunk))

    def finish(self) -> Iterator[ExecEvent]:
        """Yield the events left when the body ended without a blank line."""
        yield from self._known(self._lines.flush())
        yield from (event for event in self._decoder.flush() if event.event in self._kinds)

    def _known(self, lines: Iterable[str]) -> Iterator[ExecEvent]:
        for line in lines:
            for event in self._decoder.feed(line):
                if event.event in self._kinds:
                    yield event
