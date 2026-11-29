from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

import meadow
from tests.conftest import FIXTURES, Recorder, async_client_for, client_for, fixture, reply

SANDBOX = "sbx_0000000000000000000000a1"
STREAM = (FIXTURES / "exec_stream.txt").read_bytes()
SSE = {"content-type": "text/event-stream"}


def test_exec_stream_yields_output_then_exit() -> None:
    recorder = Recorder(reply(200, STREAM, SSE))
    events = list(client_for(recorder).sandboxes.exec_stream(SANDBOX, "make"))
    assert [(e.event, e.data) for e in events[:3]] == [
        ("stdout", "line 1\n"),
        ("stderr", "warn\n"),
        ("stdout", "line 2\n"),
    ]
    assert events[-1].event == "exit" and events[-1].exit_code == 2
    body = json.loads(recorder.requests[0].content)
    assert body == {"command": "make", "stream": True}
    assert recorder.requests[0].headers["accept"] == "text/event-stream"


def test_exec_stream_raises_on_an_error_event() -> None:
    body = (
        b'event: stdout\ndata: "a\\n"\n\n'
        b'event: error\ndata: {"error":{"code":"server_restarting","message":"restarting"}}\n\n'
    )
    recorder = Recorder(reply(200, body, SSE))
    with pytest.raises(meadow.ExecStreamError) as caught:
        list(client_for(recorder).sandboxes.exec_stream(SANDBOX, "make"))
    assert caught.value.code == "server_restarting"


def test_exec_stream_without_exit_is_an_error() -> None:
    recorder = Recorder(reply(200, b'event: stdout\ndata: "a\\n"\n\n', SSE))
    with pytest.raises(meadow.ExecStreamError, match="without an exit"):
        list(client_for(recorder).sandboxes.exec_stream(SANDBOX, "make"))


async def test_async_client_runs_the_same_calls() -> None:
    ok = {"exit_code": 0, "stdout": "42\n", "stderr": "", "timed_out": False}
    recorder = Recorder(reply(202, fixture("sandbox_running.json")), reply(200, ok), reply(204))
    async with async_client_for(recorder) as client:
        async with await client.sandboxes.create(image="python:3.12-slim", wait=True) as sandbox:
            result = await sandbox.exec(["python", "-c", "print(42)"])
    assert result.stdout == "42\n"
    assert [r.method for r in recorder.requests] == ["POST", "POST", "DELETE"]


async def test_async_list_iterates_every_page() -> None:
    first = {
        "object": "list",
        "data": [{"id": "img_1", "name": "a", "builds": [], "created_at": "2026-01-01T00:00:00Z"}],
        "has_more": True,
        "next_cursor": "c2",
    }
    second = {
        "object": "list",
        "data": [{"id": "img_2", "name": "b", "builds": [], "created_at": "2026-01-01T00:00:00Z"}],
        "has_more": False,
        "next_cursor": None,
    }
    recorder = Recorder(reply(200, first), reply(200, second))
    client = async_client_for(recorder)
    ids = [image.id async for image in await client.images.list()]
    assert ids == ["img_1", "img_2"]


async def test_async_exec_stream() -> None:
    recorder = Recorder(reply(200, STREAM, SSE))
    client = async_client_for(recorder)
    events = [e async for e in client.sandboxes.exec_stream(SANDBOX, "make")]
    assert events[-1].exit_code == 2


def test_the_sync_client_is_current() -> None:
    script = Path(__file__).resolve().parent.parent / "scripts" / "make_sync.py"
    result = subprocess.run([sys.executable, str(script), "--check"], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
