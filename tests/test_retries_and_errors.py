from __future__ import annotations

import httpx2 as httpx
import pytest

import meadow
from meadow import _retry
from tests.conftest import Recorder, client_for, fixture, reply

MACHINE = "mch_0000000000000000000000a1"
ERRORS = fixture("errors.json")


def test_429_waits_for_retry_after_then_succeeds(no_sleep: list[float]) -> None:
    recorder = Recorder(
        reply(429, ERRORS["rate_limited"], {"retry-after": "2"}), reply(200, fixture("machine_running.json"))
    )
    client_for(recorder).machines.get(MACHINE)
    assert len(recorder.requests) == 2
    assert no_sleep == [2.0]


def test_429_is_retried_even_for_a_command(no_sleep: list[float]) -> None:
    ok = {"exit_code": 0, "stdout": "", "stderr": "", "timed_out": False}
    recorder = Recorder(reply(429, ERRORS["rate_limited"], {"retry-after": "1"}), reply(200, ok))
    client_for(recorder).machines.exec(MACHINE, "true")
    assert len(recorder.requests) == 2


def test_retry_after_above_the_ceiling_is_not_waited_for(no_sleep: list[float]) -> None:
    recorder = Recorder(reply(429, ERRORS["rate_limited"], {"retry-after": "120"}))
    with pytest.raises(meadow.RateLimitError) as caught:
        client_for(recorder).machines.get(MACHINE)
    assert len(recorder.requests) == 1 and no_sleep == []
    assert caught.value.code == "account_in_flight_limit_exceeded"


def test_a_safe_call_is_sent_at_most_three_times(no_sleep: list[float]) -> None:
    recorder = Recorder(*(reply(500, ERRORS["internal"]) for _ in range(3)))
    with pytest.raises(meadow.InternalServerError):
        client_for(recorder).machines.get(MACHINE)
    assert len(recorder.requests) == 3
    assert len(no_sleep) == 2


def test_max_retries_zero_sends_once(no_sleep: list[float]) -> None:
    recorder = Recorder(reply(500, ERRORS["internal"]))
    with pytest.raises(meadow.InternalServerError):
        client_for(recorder, max_retries=0).machines.get(MACHINE)
    assert len(recorder.requests) == 1


@pytest.mark.parametrize(
    "call",
    [
        lambda c: c.machines.exec(MACHINE, "make test"),
        lambda c: c.keys.create(project_id="prj_0000000000000000000000p1", name="ci", scopes=["machines"]),
        lambda c: c.projects.create(name="evals"),
        lambda c: c.machines.write_stdin(MACHINE, "exe_0000000000000000000000e1", "y\n"),
        lambda c: c.keys.rotate("key_0000000000000000000000k1"),
        lambda c: c.invites.create(email="grace@example.com", role="member"),
        lambda c: c.invites.accept("inv_0000000000000000000000v1"),
        lambda c: c.invites.resend("inv_0000000000000000000000v1"),
        lambda c: c.access_requests.create(
            email="ada@example.com", name="Ada", company="Engines", use_case="Agents that run tests", needs="both"
        ),
        lambda c: c.machines.run_code(MACHINE, "print(1)"),
        lambda c: c.machines.desktop_actions(MACHINE, [{"type": "click", "x": 1, "y": 1}]),
        lambda c: c.machines.move_file(MACHINE, "/tmp/a", "/tmp/b"),
        lambda c: c.machines.replace_in_files(MACHINE, ["/tmp/a"], "x", "y"),
        lambda c: c.networks.create(name="mesh", provider="daytona"),
    ],
    ids=[
        "exec",
        "create key",
        "create project",
        "stdin",
        "rotate key",
        "invite",
        "accept",
        "resend invite",
        "access request",
        "run code",
        "desktop actions",
        "move file",
        "replace in files",
        "create network",
    ],
)
def test_an_unsafe_call_is_not_resent_after_a_5xx(call, no_sleep: list[float]) -> None:
    recorder = Recorder(reply(502, ERRORS["internal"]))
    with pytest.raises(meadow.InternalServerError):
        call(client_for(recorder))
    assert len(recorder.requests) == 1


def test_server_says_retry_on_a_restart(no_sleep: list[float]) -> None:
    ok = {"exit_code": 0, "stdout": "", "stderr": "", "timed_out": False}
    restarting = reply(503, ERRORS["server_restarting"], {"x-should-retry": "true", "retry-after": "1"})
    recorder = Recorder(restarting, reply(200, ok))
    client_for(recorder).machines.exec(MACHINE, "true")
    assert len(recorder.requests) == 2


def test_x_should_retry_is_ignored_on_other_codes(no_sleep: list[float]) -> None:
    other = {"error": {"type": "unavailable", "code": "feature_not_configured", "message": "x"}}
    recorder = Recorder(reply(503, other, {"x-should-retry": "true"}))
    with pytest.raises(meadow.InternalServerError):
        client_for(recorder).machines.exec(MACHINE, "true")
    assert len(recorder.requests) == 1


def test_create_retries_with_the_same_idempotency_key(no_sleep: list[float]) -> None:
    recorder = Recorder(reply(502, ERRORS["internal"]), reply(202, fixture("machine_running.json")))
    client_for(recorder).machines.create(image="alpine")
    first, second = (r.headers["idempotency-key"] for r in recorder.requests)
    assert first == second


def test_a_fork_retries_with_the_same_idempotency_key(no_sleep: list[float]) -> None:
    fork = {"object": "list", "source_machine_id": MACHINE, "data": [], "vendor_copies_may_remain": []}
    recorder = Recorder(reply(502, ERRORS["internal"]), reply(202, fork))
    assert client_for(recorder).machines.fork(MACHINE) == []
    first, second = (r.headers["idempotency-key"] for r in recorder.requests)
    assert first == second and len(first) == 36


def test_a_connection_that_never_opened_is_retried_for_any_call(no_sleep: list[float]) -> None:
    ok = {"exit_code": 0, "stdout": "", "stderr": "", "timed_out": False}
    recorder = Recorder(httpx.ConnectError("refused"), reply(200, ok))
    client_for(recorder).machines.exec(MACHINE, "true")
    assert len(recorder.requests) == 2


def test_a_lost_connection_is_not_retried_for_a_command(no_sleep: list[float]) -> None:
    recorder = Recorder(httpx.ReadError("reset"))
    with pytest.raises(meadow.APIConnectionError):
        client_for(recorder).machines.exec(MACHINE, "true")
    assert len(recorder.requests) == 1


def test_a_timeout_is_retried_for_a_safe_call(no_sleep: list[float]) -> None:
    recorder = Recorder(httpx.ReadTimeout("slow"), httpx.ReadTimeout("slow"), httpx.ReadTimeout("slow"))
    with pytest.raises(meadow.APITimeoutError):
        client_for(recorder).machines.get(MACHINE)
    assert len(recorder.requests) == 3


@pytest.mark.parametrize(
    ("status", "body", "cls"),
    [
        (400, ERRORS["bad_request"], meadow.BadRequestError),
        (402, ERRORS["spend_limit"], meadow.APIStatusError),
        (409, ERRORS["not_running"], meadow.ConflictError),
        (422, ERRORS["no_provider_key"], meadow.UnprocessableEntityError),
    ],
)
def test_errors_carry_the_envelope(status: int, body: dict, cls: type[meadow.APIStatusError]) -> None:
    recorder = Recorder(reply(status, body))
    with pytest.raises(cls) as caught:
        client_for(recorder).machines.create(image="alpine")
    err = caught.value
    assert type(err) is cls
    assert (err.status_code, err.type, err.code) == (status, body["error"]["type"], body["error"]["code"])
    assert err.message == body["error"]["message"]
    assert err.request_id == body["request_id"]
    assert err.param == body["error"].get("param")
    assert err.attempts == body["error"].get("attempts", [])


def test_an_error_body_that_is_not_json() -> None:
    recorder = Recorder(reply(504, "stream timeout", {"content-type": "text/plain"}))
    with pytest.raises(meadow.InternalServerError) as caught:
        client_for(recorder, max_retries=0).machines.get(MACHINE)
    assert caught.value.message == "stream timeout"
    assert caught.value.code is None


def test_backoff_stays_in_the_upper_half_and_under_the_ceiling() -> None:
    for attempt in range(20):
        delay = _retry.backoff(attempt)
        full = min(0.5 * 2**attempt, 60.0)
        assert full / 2 <= delay <= full


def test_retry_after_reads_an_http_date() -> None:
    assert _retry.retry_after({"retry-after": "Wed, 21 Oct 2015 07:28:00 GMT"}, now=1445412480.0 - 5) == 5.0


# The error text is the same in every Meadow SDK: these four cases are shared.
# ``message`` is the server's text alone; str() of the error is the full text.
ERROR_TEXT_CASES = [
    (
        404,
        {
            "error": {"type": "not_found", "code": "machine_not_found", "message": "no such machine"},
            "request_id": "req_123",
        },
        None,
        "no such machine",
        "404 machine_not_found: no such machine (request_id: req_123)",
    ),
    (
        409,
        {"error": {"type": "conflict", "message": "machine is not running"}},
        "req_9",
        "machine is not running",
        "409: machine is not running (request_id: req_9)",
    ),
    (
        500,
        {"error": {"type": "api_error", "code": "internal_error", "message": "boom"}},
        None,
        "boom",
        "500 internal_error: boom",
    ),
    (502, {"error": {"type": "api_error"}}, None, "", "502: (no message)"),
]


@pytest.mark.parametrize(("status", "body", "header", "message", "text"), ERROR_TEXT_CASES, ids=lambda v: str(v)[:12])
def test_the_error_text_is_status_code_message_and_request_id(
    status: int, body: dict, header: str | None, message: str, text: str
) -> None:
    headers = {"x-request-id": header} if header else {}
    response = httpx.Response(status, json=body, headers=headers)
    with pytest.raises(meadow.APIStatusError) as caught:
        client_for(Recorder(response), max_retries=0).machines.get(MACHINE)
    assert caught.value.message == message
    assert str(caught.value) == text
