"""Safety rules: what models and errors print, which calls are sent once,
which ids may go into a URL, stream bounds, and the generated client."""

from __future__ import annotations

import json

import httpx2 as httpx
import pytest

import meadow
from meadow import _retry
from meadow._streaming import MAX_EVENT, MAX_LINE
from meadow.types import ExecResult, PortAccess, SandboxCreate, SshAccess
from tests.conftest import API_KEY, Recorder, client_for, fixture, reply

SANDBOX = "sbx_0000000000000000000000a1"
SSE = {"content-type": "text/event-stream"}
# A private key block with a made-up body, split so secret scanners skip it.
KEY_BLOCK = "-----BEGIN OPENSSH " + "PRIVATE KEY-----fakebody-----END OPENSSH " + "PRIVATE KEY-----"


def test_reprs_hide_ssh_port_env_and_output() -> None:
    ssh = SshAccess.from_dict({"host": "ssh.example", "port": 22, "username": "dtn-token-0000"})
    assert "dtn-token-0000" not in repr(ssh)
    assert ssh.username == "dtn-token-0000"
    port = PortAccess.from_dict(
        {"port": 8080, "url": "https://8080-tok0000.proxy.example", "headers": {"X-Token": "tok0000"}}
    )
    assert "tok0000" not in repr(port)
    create = SandboxCreate.from_dict({"image": "alpine", "env": {"DB_PASSWORD": "pw0000"}})
    assert "pw0000" not in repr(create)
    assert create.to_dict()["env"] == {"DB_PASSWORD": "pw0000"}
    result = ExecResult.from_dict({"exit_code": 0, "stdout": "out0000", "stderr": "err0000"})
    assert "out0000" not in repr(result) and "err0000" not in repr(result)


def test_exec_event_repr_shows_no_output() -> None:
    body = b'event: stdout\ndata: "secret-output\\n"\n\nevent: exit\ndata: {"exit_code":0}\n\n'
    events = list(client_for(Recorder(reply(200, body, SSE))).sandboxes.exec_stream(SANDBOX, "x"))
    assert "secret-output" not in repr(events[0])
    assert events[0].data == "secret-output\n"


def test_every_displayed_error_field_is_sanitized() -> None:
    body = {
        "error": {
            "type": "invalid\nrequest",
            "code": "c" * 1000,
            "message": f"key {API_KEY}\x1b[31m {KEY_BLOCK}",
            "param": 42,
        },
        "request_id": "req_" + "0" * 400,
    }
    with pytest.raises(meadow.BadRequestError) as caught:
        client_for(Recorder(reply(400, body))).sandboxes.get(SANDBOX)
    err = caught.value
    shown = str(err) + repr(err)
    assert API_KEY not in shown and "\x1b" not in shown and "fakebody" not in shown
    assert err.type == "invalid\\u000arequest"
    assert err.code is not None and len(err.code) <= 131
    assert err.request_id is not None and len(err.request_id) <= 131
    assert err.param is None
    assert err.body["error"]["param"] == 42
    assert "body" not in vars(err) and "response" not in vars(err)


def test_redaction_happens_before_the_cut() -> None:
    message = "x" * 495 + API_KEY
    with pytest.raises(meadow.BadRequestError) as caught:
        client_for(Recorder(reply(400, {"error": {"message": message}}))).sandboxes.get(SANDBOX)
    assert "mdw_" not in caught.value.message


def test_a_redirect_message_names_only_the_origin() -> None:
    location = "https://user:pass@elsewhere.example:8443/path?token=abc"
    with pytest.raises(meadow.APIStatusError) as caught:
        client_for(Recorder(reply(307, b"", {"location": location}))).keys.get_current()
    assert "https://elsewhere.example:8443" in caught.value.message
    for leak in ("user", "pass", "/path", "token"):
        assert leak not in caught.value.message


def test_a_stream_error_event_is_sanitized() -> None:
    body = b'event: error\ndata: {"error":{"code":"x","message":"leaked ' + API_KEY.encode() + b'"}}\n\n'
    with pytest.raises(meadow.ExecStreamError) as caught:
        list(client_for(Recorder(reply(200, body, SSE))).sandboxes.exec_stream(SANDBOX, "x"))
    assert API_KEY not in caught.value.message


@pytest.mark.parametrize(
    "call",
    [
        lambda c: c.images.create(dockerfile="FROM alpine"),
        lambda c: c.projects.update("prj_0000000000000000000000p1", rotate_webhook_secret=True),
    ],
    ids=["image create", "webhook rotation"],
)
def test_side_effects_are_not_resent_after_a_5xx(call, no_sleep: list[float]) -> None:
    recorder = Recorder(reply(502, {"error": {"type": "internal", "code": "x", "message": "x"}}))
    with pytest.raises(meadow.InternalServerError):
        call(client_for(recorder))
    assert len(recorder.requests) == 1


def test_a_plain_project_update_is_still_retried(no_sleep: list[float]) -> None:
    project = {
        "id": "prj_0000000000000000000000p1",
        "name": "p",
        "restricted": False,
        "created_at": "2026-01-01T00:00:00Z",
    }
    recorder = Recorder(reply(502, {"error": {"message": "x"}}), reply(200, project))
    client_for(recorder).projects.update("prj_0000000000000000000000p1", name="p")
    assert len(recorder.requests) == 2


@pytest.mark.parametrize("bad", ["..", ".", "a/b", "", "a\x00b", "%2e%2e", "a b"])
def test_bad_ids_never_reach_the_network(bad: str) -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError):
        client_for(recorder).projects.get(bad)
    assert recorder.requests == []


@pytest.mark.parametrize("port", [0, 65536, -1, True])
def test_bad_ports_are_refused(port: int) -> None:
    with pytest.raises(meadow.MeadowError):
        client_for(Recorder()).sandboxes.get_port_access(SANDBOX, port)


@pytest.mark.parametrize("value", ["Wed, 99 Foo 2015 99:99:99 GMT", "nan", "inf", "-", "Wed, 21 Oct"])
def test_a_bad_retry_after_falls_back_to_backoff(value: str) -> None:
    assert _retry.retry_after({"retry-after": value}) is None
    delay = _retry.delay_before_retry(0, {"retry-after": value})
    assert delay is not None and 0.25 <= delay <= 0.5


def test_a_line_over_the_bound_ends_the_stream() -> None:
    body = b"data: " + b"x" * (MAX_LINE + 10)
    with pytest.raises(meadow.ExecStreamError, match="longer than"):
        list(client_for(Recorder(reply(200, body, SSE))).sandboxes.exec_stream(SANDBOX, "x"))


def test_an_event_over_the_bound_ends_the_stream() -> None:
    line = b"data: " + b"x" * (MAX_LINE - 100) + b"\n"
    body = b"event: stdout\n" + line * (MAX_EVENT // MAX_LINE + 2)
    with pytest.raises(meadow.ExecStreamError, match="larger than"):
        list(client_for(Recorder(reply(200, body, SSE))).sandboxes.exec_stream(SANDBOX, "x"))


def test_unknown_events_are_skipped() -> None:
    body = b"".join(b"event: ping\ndata: {}\n\n" for _ in range(5000)) + b'event: exit\ndata: {"exit_code":0}\n\n'
    events = list(client_for(Recorder(reply(200, body, SSE))).sandboxes.exec_stream(SANDBOX, "x"))
    assert [e.event for e in events] == ["exit"]


def test_leaving_a_stream_early_closes_the_response() -> None:
    closed: list[bool] = []

    class Body(httpx.SyncByteStream):
        def __iter__(self):
            yield b'event: stdout\ndata: "a"\n\n'
            yield b'event: stdout\ndata: "b"\n\n'

        def close(self) -> None:
            closed.append(True)

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, headers=SSE, stream=Body())

    stream = client_for(Recorder(handler)).sandboxes.exec_stream(SANDBOX, "x")
    for _ in stream:
        break
    stream.close()
    assert closed


def test_the_generated_package_has_no_network_client() -> None:
    from meadow._generated import client

    with pytest.raises(TypeError, match="no network client"):
        client.Client(base_url="http://example.test")
    with pytest.raises(TypeError):
        client.AuthenticatedClient(base_url="http://example.test", token=API_KEY)


def test_request_bodies_still_carry_the_secrets() -> None:
    recorder = Recorder(reply(200, {"provider": "modal", "created_at": "2026-01-01T00:00:00Z"}))
    client_for(recorder).provider_keys.set("modal", credentials={"token_id": "ak-0000", "token_secret": "as-0000"})
    assert json.loads(recorder.requests[0].content)["credentials"] == {"token_id": "ak-0000", "token_secret": "as-0000"}


def test_a_base_path_is_kept() -> None:
    for base in ("https://gateway.example/meadow", "https://gateway.example/meadow/"):
        recorder = Recorder(reply(200, fixture("sandbox_running.json")))
        http = httpx.Client(transport=httpx.MockTransport(recorder))
        meadow.Meadow(api_key=API_KEY, base_url=base, http_client=http).sandboxes.get(SANDBOX)
        assert recorder.requests[0].url.path == f"/meadow/v1/sandboxes/{SANDBOX}"


def test_fixture_loads() -> None:
    assert fixture("sandbox_running.json")["id"] == SANDBOX
