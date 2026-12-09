"""What a request sent is redacted from errors, local file failures give
fixed messages, cleanup never replaces an error, and a stalled read ends at
the call's deadline."""

from __future__ import annotations

import asyncio
import io
import socket
import threading
import time
import traceback
from collections.abc import Iterator

import httpx2 as httpx
import pytest

import meadow
from tests.conftest import API_KEY, Recorder, client_for, reply

MACHINE = "mch_0000000000000000000000a1"
OPAQUE = "Zq81opaqueProviderValue"


def echo(status: int, text: str) -> httpx.Response:
    return reply(status, {"error": {"type": "invalid_request", "code": "bad", "message": text, "param": text}})


def test_a_provider_credential_echoed_in_an_error_is_redacted() -> None:
    recorder = Recorder(echo(400, f"the provider refused token {OPAQUE}"))
    with pytest.raises(meadow.BadRequestError) as caught:
        client_for(recorder).provider_keys.set("modal", credentials={"token_id": "ak-short", "token_secret": OPAQUE})
    err = caught.value
    assert OPAQUE not in str(err) + repr(err) + str(err.param)
    assert "[redacted]" in err.message


def test_a_registry_password_echoed_in_an_error_is_redacted() -> None:
    password = "Pw-7f3opaque-registry"
    recorder = Recorder(echo(422, f"login failed for password {password}"))
    with pytest.raises(meadow.UnprocessableEntityError) as caught:
        client_for(recorder).images.create(
            dockerfile="FROM alpine", registry_auth={"username": "u", "password": password}
        )
    assert password not in str(caught.value)


def test_an_opaque_value_in_a_transport_error_never_prints(no_sleep: list[float]) -> None:
    raised = [httpx.ReadError(f"peer sent {OPAQUE}") for _ in range(3)]
    with pytest.raises(meadow.APIConnectionError) as caught:
        client_for(Recorder(*raised)).keys.get_current()
    shown = str(caught.value) + repr(caught.value) + "".join(traceback.format_exception(caught.value))
    assert OPAQUE not in shown


class Broken(io.RawIOBase):
    def readable(self) -> bool:
        return True

    def read(self, size: int = -1) -> bytes:  # type: ignore[override]
        raise OSError(f"cannot read /home/user/{OPAQUE}")


def test_a_failing_upload_source_gives_a_fixed_message() -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError, match="could not read the upload source") as caught:
        client_for(recorder).machines.upload_file(MACHINE, "/tmp/f", Broken())
    assert OPAQUE not in str(caught.value) + "".join(traceback.format_exception(caught.value))
    assert isinstance(caught.value.raw_error, OSError)
    assert recorder.requests == []
    with pytest.raises(meadow.MeadowError, match="could not read the upload source"):
        client_for(Recorder()).images.create_build_context(Broken())


class FailingWriter(io.RawIOBase):
    def writable(self) -> bool:
        return True

    def write(self, b) -> int:  # type: ignore[override]
        raise OSError(f"disk full at /home/user/{OPAQUE}")


class NoCount(io.RawIOBase):
    def writable(self) -> bool:
        return True

    def write(self, b):  # type: ignore[override]
        return None


def test_a_failing_writer_gives_a_fixed_message() -> None:
    with pytest.raises(meadow.MeadowError, match="could not write") as caught:
        client_for(Recorder(reply(200, b"abc"))).machines.download_file_to(MACHINE, "/f", FailingWriter())
    assert OPAQUE not in str(caught.value) + "".join(traceback.format_exception(caught.value))


def test_a_writer_that_returns_no_count_is_no_progress() -> None:
    with pytest.raises(meadow.MeadowError, match="no progress"):
        client_for(Recorder(reply(200, b"abc"))).machines.download_file_to(MACHINE, "/f", NoCount())


class CloseFails(httpx.SyncByteStream):
    """A body whose first close fails; later closes do nothing, as a real
    transport's do once the connection is gone."""

    def __init__(self) -> None:
        self.closed = False

    def __iter__(self) -> Iterator[bytes]:
        yield b"x" * 5000

    def close(self) -> None:
        if not self.closed:
            self.closed = True
            raise RuntimeError(f"close failed {OPAQUE}")


@pytest.mark.filterwarnings("error::pytest.PytestUnraisableExceptionWarning")
def test_a_failing_close_does_not_replace_the_error() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, stream=CloseFails())

    with pytest.raises(meadow.ResponseTooLargeError):
        client_for(Recorder(handler), max_response_bytes=100).keys.get_current()


def stalling_server() -> tuple[str, threading.Event]:
    """A local server that sends headers, then one byte of the body every
    0.35 seconds: each read finishes within a read timeout of 0.4 seconds,
    so only a deadline enforced on the read itself ends the call at 0.4."""
    listener = socket.socket()
    listener.bind(("127.0.0.1", 0))
    listener.listen(4)
    done = threading.Event()

    def serve() -> None:
        while not done.is_set():
            try:
                listener.settimeout(0.2)
                conn, _ = listener.accept()
            except OSError:
                continue
            conn.recv(65536)
            conn.sendall(b"HTTP/1.1 200 OK\r\ncontent-type: application/json\r\ncontent-length: 100\r\n\r\n{")
            try:
                while not done.wait(0.35):
                    conn.sendall(b" ")
            except OSError:
                pass
            conn.close()
        listener.close()

    threading.Thread(target=serve, daemon=True).start()
    return f"http://127.0.0.1:{listener.getsockname()[1]}", done


def test_a_stalled_read_ends_at_the_deadline() -> None:
    url, done = stalling_server()
    client = meadow.Meadow(api_key=API_KEY, base_url=url, timeout=10.0)
    try:
        started = time.monotonic()
        with pytest.raises(meadow.APITimeoutError):
            client.keys.get_current(timeout=0.4)
        assert time.monotonic() - started < 0.65
    finally:
        done.set()
        client.close()


def test_a_stalled_read_ends_at_the_deadline_async() -> None:
    url, done = stalling_server()

    async def run() -> float:
        async with meadow.AsyncMeadow(api_key=API_KEY, base_url=url, timeout=10.0) as client:
            started = time.monotonic()
            with pytest.raises(meadow.APITimeoutError):
                await client.keys.get_current(timeout=0.4)
            return time.monotonic() - started

    try:
        assert asyncio.run(run()) < 0.65
    finally:
        done.set()


def test_raw_error_is_declared_on_every_meadow_error() -> None:
    # Typed code reads it without a type: ignore; it is None when nothing failed below.
    assert meadow.MeadowError("x").raw_error is None
    assert meadow.APIError("x").raw_error is None
