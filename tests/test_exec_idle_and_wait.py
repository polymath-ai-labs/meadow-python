"""exec_stream's idle timeout, and waiting for a background command."""

from __future__ import annotations

import asyncio
import socket
import threading
import time
from typing import Any

import pytest

import meadow
from meadow.types import Sandbox as SandboxObject
from tests.conftest import API_KEY, Recorder, async_client_for, client_for, fixture, reply

SANDBOX = "sbx_0000000000000000000000a1"
EXEC_ID = "exec_0000000000000000000000e1"
SSE = {"content-type": "text/event-stream"}
EXIT = b'event: exit\ndata: {"exit_code":0}\n\n'


def silent_stream_server() -> tuple[str, threading.Event]:
    """A local server that sends the headers and one stdout event of an exec
    stream, then nothing, until ``done`` is set."""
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
            conn.sendall(
                b"HTTP/1.1 200 OK\r\ncontent-type: text/event-stream\r\nconnection: close\r\n\r\n"
                b'event: stdout\ndata: "started\\n"\n\n'
            )
            done.wait(10)
            conn.close()
        listener.close()

    threading.Thread(target=serve, daemon=True).start()
    return f"http://127.0.0.1:{listener.getsockname()[1]}", done


def test_a_silent_stream_ends_with_a_timeout_error() -> None:
    url, done = silent_stream_server()
    client = meadow.Meadow(api_key=API_KEY, base_url=url)
    seen: list[str] = []
    try:
        started = time.monotonic()
        with pytest.raises(meadow.ExecStreamTimeoutError) as caught:
            for event in client.sandboxes.exec_stream(SANDBOX, "sleep 600", idle_timeout=0.4):
                seen.append(event.event)
        assert time.monotonic() - started < 3
    finally:
        done.set()
        client.close()
    assert seen == ["stdout"]
    assert caught.value.idle_timeout == 0.4
    assert isinstance(caught.value, meadow.ExecStreamError)


def test_a_silent_stream_ends_with_a_timeout_error_async() -> None:
    url, done = silent_stream_server()

    async def run() -> None:
        async with meadow.AsyncMeadow(api_key=API_KEY, base_url=url) as client:
            sandbox = meadow.AsyncSandbox(client, SandboxObject.from_dict(fixture("sandbox_running.json")))
            with pytest.raises(meadow.ExecStreamTimeoutError):
                async for _ in sandbox.exec_stream("sleep 600", idle_timeout=0.4):
                    pass

    try:
        started = time.monotonic()
        asyncio.run(run())
        assert time.monotonic() - started < 3
    finally:
        done.set()


@pytest.mark.parametrize(("options", "read_timeout"), [({}, 630.0), ({"timeout_seconds": 10}, 40.0)])
def test_a_blocking_exec_waits_its_command_timeout_plus_30(options: dict[str, Any], read_timeout: float) -> None:
    """With no timeout_seconds Meadow kills the command after 600 seconds."""
    ok = {"exit_code": 0, "stdout": "", "stderr": "", "timed_out": False}
    recorder = Recorder(reply(200, ok))
    client_for(recorder).sandboxes.exec(SANDBOX, "make", **options)
    assert recorder.requests[0].extensions["timeout"]["read"] == pytest.approx(read_timeout, abs=0.1)


@pytest.mark.parametrize(
    ("options", "read_timeout"),
    [
        ({}, 120.0),
        ({"timeout_seconds": 30}, 120.0),
        ({"timeout_seconds": 600}, 630.0),
        ({"idle_timeout": 5}, 5),
        ({"idle_timeout": None}, None),
    ],
)
def test_exec_stream_sets_the_idle_timeout_as_the_read_timeout(options: dict[str, Any], read_timeout: Any) -> None:
    recorder = Recorder(reply(200, EXIT, SSE))
    list(client_for(recorder).sandboxes.exec_stream(SANDBOX, "make", **options))
    assert recorder.requests[0].extensions["timeout"]["read"] == read_timeout


def test_exec_stream_refuses_an_idle_timeout_that_is_not_above_0() -> None:
    with pytest.raises(meadow.MeadowError, match="idle_timeout"):
        list(client_for(Recorder()).sandboxes.exec_stream(SANDBOX, "make", idle_timeout=0))


def test_a_keepalive_comment_is_skipped() -> None:
    body = b'event: stdout\ndata: "a\\n"\n\n: keepalive\n\n' + EXIT
    events = list(client_for(Recorder(reply(200, body, SSE))).sandboxes.exec_stream(SANDBOX, "make"))
    assert [e.event for e in events] == ["stdout", "exit"]


def exec_state(status: str, stdout: str, stdout_offset: int, **extra: Any) -> dict[str, Any]:
    return {
        "id": EXEC_ID,
        "status": status,
        "exit_code": 0 if status == "exited" else None,
        "stdout": stdout,
        "stderr": "",
        "stdout_offset": stdout_offset,
        "stderr_offset": 0,
        **extra,
    }


def test_wait_exec_reads_on_from_each_offset_and_returns_all_output() -> None:
    recorder = Recorder(
        reply(200, exec_state("running", "tick 1\n", 7)),
        reply(200, exec_state("exited", "tick 2\n", 14)),
        reply(200, exec_state("exited", "", 14)),
    )
    done = client_for(recorder).sandboxes.wait_exec(SANDBOX, EXEC_ID)
    assert done.status == "exited" and done.exit_code == 0
    assert done.stdout == "tick 1\ntick 2\n" and done.stdout_offset == 14
    params = [dict(r.url.params) for r in recorder.requests]
    assert [p["stdout_offset"] for p in params] == ["0", "7", "14"]
    assert params[0]["wait_seconds"] == "60"
    assert all(r.url.path == f"/v1/sandboxes/{SANDBOX}/execs/{EXEC_ID}" for r in recorder.requests)


def test_wait_exec_keeps_a_truncated_flag_from_any_read() -> None:
    recorder = Recorder(
        reply(200, exec_state("exited", "kept\n", 400000, stdout_truncated=True)),
        reply(200, exec_state("exited", "", 400000)),
    )
    done = client_for(recorder).sandboxes.wait_exec(SANDBOX, EXEC_ID)
    assert done.stdout == "kept\n" and done.stdout_truncated is True


def test_wait_exec_raises_when_the_command_outlives_the_timeout() -> None:
    def running(request: Any) -> Any:
        # The server holds each read; 0.3 s stands in for its wait_seconds.
        time.sleep(0.3)
        return reply(200, exec_state("running", "", 0))

    recorder = Recorder(*[running] * 20)
    with pytest.raises(meadow.MeadowError, match="still running"):
        client_for(recorder).sandboxes.wait_exec(SANDBOX, EXEC_ID, timeout=0.5)
    # Under a second left still asks the server to hold the read, so the
    # end of the wait is not a busy loop.
    assert [dict(r.url.params)["wait_seconds"] for r in recorder.requests] == ["1", "1"]


async def test_the_sandbox_handle_reads_waits_for_and_kills_a_command() -> None:
    recorder = Recorder(
        reply(200, exec_state("running", "a", 1)),
        reply(200, exec_state("exited", "", 1)),
        reply(200, exec_state("killed", "", 1)),
        reply(200, exec_state("exited", "a", 1)),
    )
    client = async_client_for(recorder)
    sandbox = meadow.AsyncSandbox(client, SandboxObject.from_dict(fixture("sandbox_running.json")))
    done = await sandbox.wait_exec(EXEC_ID)
    killed = await sandbox.kill_exec(EXEC_ID)
    read = await sandbox.get_exec(EXEC_ID, stdout_offset=0, wait_seconds=5)
    assert (done.stdout, killed.status, read.stdout) == ("a", "killed", "a")
    sandbox_id = fixture("sandbox_running.json")["id"]
    paths = [(r.method, r.url.path) for r in recorder.requests]
    assert paths == [
        ("GET", f"/v1/sandboxes/{sandbox_id}/execs/{EXEC_ID}"),
        ("GET", f"/v1/sandboxes/{sandbox_id}/execs/{EXEC_ID}"),
        ("DELETE", f"/v1/sandboxes/{sandbox_id}/execs/{EXEC_ID}"),
        ("GET", f"/v1/sandboxes/{sandbox_id}/execs/{EXEC_ID}"),
    ]
    assert dict(recorder.requests[3].url.params)["wait_seconds"] == "5"
