"""One deadline per call, a safe parse boundary, what a client prints, full
writes on download, and full-string id checks."""

from __future__ import annotations

import io
import time
import traceback

import pytest

import meadow
from tests.conftest import API_KEY, Recorder, client_for, fixture, reply

SANDBOX = "sbx_0000000000000000000000a1"
UNAVAILABLE = {"error": {"type": "unavailable", "code": "server_restarting", "message": "restarting"}}


def test_one_deadline_covers_retries_and_their_waits() -> None:
    restart = reply(503, UNAVAILABLE, {"retry-after": "0.2"})
    recorder = Recorder(restart, restart, restart)
    client = client_for(recorder, timeout=0.3)
    started = time.monotonic()
    with pytest.raises(meadow.InternalServerError):
        client.keys.get_current()
    elapsed = time.monotonic() - started
    assert 1 <= len(recorder.requests) <= 2
    assert elapsed < 0.35


def test_an_error_body_is_read_within_the_deadline() -> None:
    import httpx2 as httpx

    class Drip(httpx.SyncByteStream):
        def __iter__(self):
            for _ in range(40):
                time.sleep(0.02)
                yield b" "

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(400, stream=Drip())

    client = client_for(Recorder(handler), timeout=0.2)
    started = time.monotonic()
    with pytest.raises(meadow.APITimeoutError):
        client.keys.get_current()
    assert time.monotonic() - started < 0.5


def test_a_success_answer_that_does_not_parse_quotes_nothing() -> None:
    body = {**fixture("sandbox_running.json"), "status": f"weird-{API_KEY}", "created_at": f"not a time {API_KEY}"}
    with pytest.raises(meadow.InvalidResponseError) as caught:
        client_for(Recorder(reply(200, body))).sandboxes.get(SANDBOX)
    err = caught.value
    assert API_KEY not in str(err) + repr(err) + "".join(traceback.format_exception(err))
    assert err.raw_error is not None


def test_a_client_prints_only_the_origin_of_its_base_url() -> None:
    client = meadow.Meadow(api_key=API_KEY, base_url="https://gateway.example:8443/tok_0000aaaabbbbcccc/meadow")
    assert repr(client) == "Meadow(base_url='https://gateway.example:8443', api_key='[redacted]')"


def test_sandbox_wait_errors_do_not_echo_the_id() -> None:
    """A ``SandboxFailedError`` names its sandbox on purpose; the other wait errors do not."""
    gone = {**fixture("sandbox_running.json"), "status": "terminated"}
    sandbox = client_for(Recorder(reply(200, gone))).sandboxes.get(SANDBOX)
    with pytest.raises(meadow.MeadowError) as caught:
        sandbox.wait_running(timeout=1, interval=0.01)
    assert SANDBOX not in str(caught.value)
    assert "terminated" in str(caught.value)


class Trickle(io.RawIOBase):
    """A writer that takes at most three bytes per call."""

    def __init__(self) -> None:
        self.data = bytearray()

    def writable(self) -> bool:
        return True

    def write(self, b) -> int:  # type: ignore[override]
        part = bytes(b[:3])
        self.data += part
        return len(part)


class Stuck(io.RawIOBase):
    def writable(self) -> bool:
        return True

    def write(self, b) -> int:  # type: ignore[override]
        return 0


def test_a_short_write_is_retried_until_all_bytes_are_written() -> None:
    out = Trickle()
    count = client_for(Recorder(reply(200, b"abcdefghij" * 10))).sandboxes.download_file_to(SANDBOX, "/f", out)
    assert count == 100
    assert bytes(out.data) == b"abcdefghij" * 10


def test_a_writer_that_takes_nothing_fails_the_download() -> None:
    with pytest.raises(meadow.MeadowError, match="incomplete"):
        client_for(Recorder(reply(200, b"abc"))).sandboxes.download_file_to(SANDBOX, "/f", Stuck())


@pytest.mark.parametrize("bad", ["a\n", "sbx_0000a1\n", "\na"])
def test_an_id_with_a_newline_is_refused(bad: str) -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError, match="invalid id"):
        client_for(recorder).sandboxes.get(bad)
    assert recorder.requests == []
