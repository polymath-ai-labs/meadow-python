"""``check=True`` on a command, the output callbacks of a streamed command,
and the ``hint`` and ``docs_url`` of an API error."""

from __future__ import annotations

import asyncio
from typing import Any

import pytest

import meadow
from tests.conftest import API_KEY, Recorder, async_client_for, client_for, fixture, reply

SANDBOX = "sbx_0000000000000000000000a1"
SSE = {"content-type": "text/event-stream"}
STREAM = (
    b'event: stdout\ndata: "line 1\\n"\n\n'
    b'event: stderr\ndata: "warn\\n"\n\n'
    b'event: stdout\ndata: "line 2\\n"\n\n'
    b'event: exit\ndata: {"exit_code":2,"timed_out":false}\n\n'
)
PASSED = b'event: stdout\ndata: "ok\\n"\n\nevent: exit\ndata: {"exit_code":0}\n\n'


def result(code: int, **more: Any) -> dict[str, Any]:
    return {"exit_code": code, "stdout": "out\n", "stderr": "err\n", "timed_out": False, **more}


# check


def test_exec_with_check_raises_on_a_non_zero_exit() -> None:
    with pytest.raises(meadow.CommandFailedError) as caught:
        client_for(Recorder(reply(200, result(3)))).sandboxes.exec(SANDBOX, "false", check=True)
    err = caught.value
    assert (err.exit_code, err.stdout, err.stderr, err.timed_out, err.exec_id) == (3, "out\n", "err\n", False, None)
    assert str(err) == "command exited with code 3"
    assert "out\n" not in repr(err) and "err\n" not in repr(err)
    assert isinstance(err, meadow.MeadowError)


def test_exec_with_check_returns_a_zero_exit() -> None:
    done = client_for(Recorder(reply(200, result(0)))).sandboxes.exec(SANDBOX, "true", check=True)
    assert done.exit_code == 0


def test_exec_without_check_returns_a_non_zero_exit() -> None:
    assert client_for(Recorder(reply(200, result(1)))).sandboxes.exec(SANDBOX, "false").exit_code == 1


def test_a_timed_out_command_says_so() -> None:
    with pytest.raises(meadow.CommandFailedError) as caught:
        client_for(Recorder(reply(200, result(137, timed_out=True)))).sandboxes.exec(SANDBOX, "sleep 9", check=True)
    assert caught.value.timed_out is True
    assert str(caught.value) == "command exited with code 137 (killed at its timeout_seconds)"


def test_the_command_is_never_in_the_message() -> None:
    secret_command = "curl -H 'Authorization: Bearer sk-live-0000000000000000' https://x"
    with pytest.raises(meadow.CommandFailedError) as caught:
        client_for(Recorder(reply(200, result(1)))).sandboxes.exec(SANDBOX, secret_command, check=True)
    assert "sk-live" not in str(caught.value) and "curl" not in str(caught.value)


def test_exec_stream_with_check_raises_after_the_exit_event() -> None:
    seen: list[str] = []
    with pytest.raises(meadow.CommandFailedError) as caught:
        for event in client_for(Recorder(reply(200, STREAM, SSE))).sandboxes.exec_stream(SANDBOX, "make", check=True):
            seen.append(event.event)
    assert seen == ["stdout", "stderr", "stdout", "exit"]
    assert (caught.value.exit_code, caught.value.stdout, caught.value.stderr) == (2, "line 1\nline 2\n", "warn\n")


def test_wait_exec_with_check() -> None:
    final = {"id": "exec_0000000000000000000000a1", "status": "exited", "exit_code": 4, "stdout": "o", "stderr": "e"}
    empty = {**final, "stdout": "", "stderr": ""}
    recorder = Recorder(reply(200, final), reply(200, empty))
    with pytest.raises(meadow.CommandFailedError) as caught:
        client_for(recorder).sandboxes.wait_exec(SANDBOX, final["id"], check=True)
    assert (caught.value.exit_code, caught.value.stdout, caught.value.exec_id) == (4, "o", final["id"])


def test_wait_exec_with_check_raises_for_a_killed_command() -> None:
    killed = {"id": "exec_0000000000000000000000a1", "status": "killed", "exit_code": None, "stdout": "", "stderr": ""}
    with pytest.raises(meadow.CommandFailedError) as caught:
        client_for(Recorder(reply(200, killed))).sandboxes.wait_exec(SANDBOX, killed["id"], check=True)
    assert caught.value.exit_code is None
    assert str(caught.value) == "command ended without an exit code"


# callbacks


def test_exec_stream_calls_the_callbacks_before_each_event() -> None:
    order: list[str] = []
    events = client_for(Recorder(reply(200, STREAM, SSE))).sandboxes.exec_stream(
        SANDBOX,
        "make",
        on_stdout=lambda text: order.append("out:" + text),
        on_stderr=lambda text: order.append("err:" + text),
    )
    for event in events:
        order.append("event:" + event.event)
    assert order == [
        "out:line 1\n",
        "event:stdout",
        "err:warn\n",
        "event:stderr",
        "out:line 2\n",
        "event:stdout",
        "event:exit",
    ]


def test_exec_with_callbacks_streams_and_returns_the_whole_result() -> None:
    out: list[str] = []
    recorder = Recorder(reply(200, STREAM, SSE))
    sandbox = meadow.Sandbox(client_for(recorder), meadow.types.Sandbox.from_dict(fixture("sandbox_running.json")))
    done = sandbox.exec("make", on_stdout=out.append)
    assert out == ["line 1\n", "line 2\n"]
    assert (done.exit_code, done.stdout, done.stderr, done.timed_out) == (2, "line 1\nline 2\n", "warn\n", False)
    assert recorder.requests[0].headers["accept"] == "text/event-stream"


def test_exec_with_callbacks_and_check() -> None:
    with pytest.raises(meadow.CommandFailedError) as caught:
        client_for(Recorder(reply(200, STREAM, SSE))).sandboxes.exec(SANDBOX, "make", on_stderr=print, check=True)
    assert caught.value.stderr == "warn\n"


def test_the_async_callbacks_may_be_coroutines() -> None:
    seen: list[str] = []

    async def collect(text: str) -> None:
        seen.append(text)

    async def run() -> meadow.types.ExecResult:
        async with async_client_for(Recorder(reply(200, PASSED, SSE))) as client:
            return await client.sandboxes.exec(SANDBOX, "echo ok", on_stdout=collect, check=True)

    done = asyncio.run(run())
    assert seen == ["ok\n"] and done.exit_code == 0


def test_the_async_check_raises() -> None:
    async def run() -> None:
        async with async_client_for(Recorder(reply(200, result(5)))) as client:
            await client.sandboxes.exec(SANDBOX, "false", check=True)

    with pytest.raises(meadow.CommandFailedError):
        asyncio.run(run())


# hint and docs_url


def error(**fields: Any) -> dict[str, Any]:
    return {
        "error": {"type": "invalid_request", "code": "sandbox_paused", "message": "sandbox is paused", **fields},
        "request_id": "req_7",
    }


def test_an_error_with_hint_and_docs_url_shows_both() -> None:
    body = error(hint="resume it first", docs_url="https://docs.usemeadow.ai/errors/sandbox_paused")
    with pytest.raises(meadow.ConflictError) as caught:
        client_for(Recorder(reply(409, body)), max_retries=0).sandboxes.get(SANDBOX)
    err = caught.value
    assert err.hint == "resume it first"
    assert err.docs_url == "https://docs.usemeadow.ai/errors/sandbox_paused"
    assert str(err) == (
        "409 sandbox_paused: sandbox is paused (request_id: req_7) hint: resume it first "
        "docs: https://docs.usemeadow.ai/errors/sandbox_paused"
    )


def test_an_error_without_them_reads_as_before() -> None:
    with pytest.raises(meadow.ConflictError) as caught:
        client_for(Recorder(reply(409, error())), max_retries=0).sandboxes.get(SANDBOX)
    assert caught.value.hint is None and caught.value.docs_url is None
    assert str(caught.value) == "409 sandbox_paused: sandbox is paused (request_id: req_7)"


@pytest.mark.parametrize(
    "docs_url",
    [
        "http://docs.usemeadow.ai/x",
        "javascript:alert(1)",
        "https://user:pass@docs.usemeadow.ai/x",
        f"https://docs.usemeadow.ai/x?key={API_KEY}",
        "https://docs.usemeadow.ai/" + "x" * 600,
        42,
        "",
    ],
)
def test_a_docs_url_that_is_not_a_plain_https_link_is_dropped(docs_url: Any) -> None:
    with pytest.raises(meadow.ConflictError) as caught:
        client_for(Recorder(reply(409, error(docs_url=docs_url))), max_retries=0).sandboxes.get(SANDBOX)
    assert caught.value.docs_url is None
    assert API_KEY not in str(caught.value)


def test_a_hint_is_sanitized_and_never_repeats_what_was_sent() -> None:
    sent_secret = "registry-password-0000"
    body = error(hint=f"check {API_KEY} and {sent_secret}\x1b[31m")
    recorder = Recorder(reply(409, body))
    with pytest.raises(meadow.ConflictError) as caught:
        client_for(recorder, max_retries=0).images.register(
            name="app", builds=[{"provider": "daytona", "provider_image_ref": sent_secret}]
        )
    hint = caught.value.hint or ""
    assert API_KEY not in hint and sent_secret not in hint and "\x1b" not in hint
    assert API_KEY not in str(caught.value) and sent_secret not in str(caught.value)
