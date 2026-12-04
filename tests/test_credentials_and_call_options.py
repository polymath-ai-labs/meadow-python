"""The session token option, the header rule, and the options every method
takes: ``timeout``, ``max_retries`` and ``extra_headers``."""

from __future__ import annotations

import inspect
import json
import pickle
from typing import Any

import httpx2 as httpx
import pytest

import meadow
from meadow import types
from tests.conftest import API_KEY, BASE_URL, Recorder, async_client_for, client_for, fixture, reply

SESSION = "eyJhbGciOiJFUzI1NiJ9.session0000000000"
SANDBOX = "sbx_0000000000000000000000a1"
INTERNAL = {"error": {"type": "api_error", "code": "internal_error", "message": "boom"}}


def session_client(recorder: Recorder, **options: Any) -> meadow.Meadow:
    http = httpx.Client(transport=httpx.MockTransport(recorder))
    return meadow.Meadow(session_token=SESSION, base_url=BASE_URL, http_client=http, **options)


# The session token


def test_a_session_token_is_sent_as_the_bearer_credential() -> None:
    recorder = Recorder(reply(200, {"object": "list", "data": []}))
    session_client(recorder).members.list()
    assert recorder.requests[0].headers["authorization"] == f"Bearer {SESSION}"


def test_a_session_token_in_code_means_the_key_variable_is_not_read(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MEADOW_API_KEY", API_KEY)
    client = meadow.Meadow(session_token=SESSION, base_url=BASE_URL)
    assert client.session_token == SESSION
    assert client.api_key is None


def test_a_key_and_a_session_token_together_are_refused() -> None:
    with pytest.raises(meadow.MeadowError, match="not both"):
        meadow.Meadow(api_key=API_KEY, session_token=SESSION)
    with pytest.raises(meadow.MeadowError, match="not both"):
        meadow.AsyncMeadow(api_key=API_KEY, session_token=SESSION)


def test_with_no_credential_the_error_names_both_options(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("MEADOW_API_KEY", raising=False)
    with pytest.raises(meadow.MeadowError, match="session_token"):
        meadow.Meadow()


def test_a_session_token_is_kept_out_of_repr_vars_and_pickling() -> None:
    client = meadow.Meadow(session_token=SESSION, base_url="https://meadow.example")
    assert repr(client) == "Meadow(base_url='https://meadow.example', session_token='[redacted]')"
    assert SESSION not in repr(vars(client))
    assert SESSION not in json.dumps(vars(client), default=repr)
    with pytest.raises(TypeError, match="cannot be pickled"):
        pickle.dumps(client)


def test_a_session_token_the_server_echoes_is_redacted() -> None:
    error = {"error": {"type": "permission_error", "code": "role_not_allowed", "message": f"token {SESSION} denied"}}
    with pytest.raises(meadow.PermissionDeniedError) as caught:
        session_client(Recorder(reply(403, error))).invites.list()
    assert SESSION not in str(caught.value)
    assert "[redacted]" in caught.value.message


def test_a_session_sends_no_automatic_idempotency_key_and_sends_a_create_once(no_sleep: list[float]) -> None:
    restarting = {"error": {"type": "api_error", "code": "internal_error", "message": "busy"}}
    recorder = Recorder(reply(503, restarting))
    with pytest.raises(meadow.InternalServerError):
        session_client(recorder).sandboxes.create(image="alpine")
    assert len(recorder.requests) == 1
    assert "idempotency-key" not in recorder.requests[0].headers


@pytest.mark.parametrize(
    "call",
    [
        lambda c: c.images.create(dockerfile="FROM alpine"),
        lambda c: c.projects.create(name="p"),
        lambda c: c.keys.create(project_id="prj_0000000000000000000000p1"),
        lambda c: c.keys.rotate("key_0000000000000000000000k1"),
        lambda c: c.sandboxes.exec_background(SANDBOX, "true"),
    ],
    ids=["image", "project", "key", "rotation", "background exec"],
)
def test_a_session_sends_no_automatic_idempotency_key_on_any_call(call: Any) -> None:
    recorder = Recorder(reply(400, {"error": {"type": "invalid_request_error", "code": "x", "message": "x"}}))
    with pytest.raises(meadow.BadRequestError):
        call(session_client(recorder))
    assert "idempotency-key" not in recorder.requests[0].headers


def test_a_session_still_sends_an_idempotency_key_the_caller_passed() -> None:
    recorder = Recorder(reply(202, fixture("sandbox_running.json")))
    session_client(recorder).sandboxes.create(image="alpine", idempotency_key="mine-1")
    assert recorder.requests[0].headers["idempotency-key"] == "mine-1"


# The header rule


def test_default_headers_cannot_set_authorization() -> None:
    for make in (meadow.Meadow, meadow.AsyncMeadow):
        with pytest.raises(meadow.MeadowError, match="default_headers cannot set Authorization"):
            make(api_key=API_KEY, default_headers={" authorization ": "Bearer other"})


async def test_extra_headers_cannot_set_authorization_and_nothing_is_sent() -> None:
    for make in (client_for, async_client_for):
        recorder = Recorder()
        with pytest.raises(meadow.MeadowError, match="extra_headers cannot set Authorization"):
            result = make(recorder).sandboxes.get(SANDBOX, extra_headers={"Authorization": "Bearer other"})
            await result if inspect.isawaitable(result) else result
        assert recorder.requests == []


def test_per_call_headers_beat_default_headers_which_beat_the_sdk_s_own() -> None:
    recorder = Recorder(reply(200, fixture("sandbox_running.json")))
    client = client_for(recorder, default_headers={"user-agent": "mine/1", "X-Team": "a", "X-Trace": "default"})
    client.sandboxes.get(SANDBOX, extra_headers={"x-trace": "call"})
    headers = recorder.requests[0].headers
    assert headers.get_list("user-agent") == ["mine/1"]
    assert headers["x-team"] == "a"
    assert headers.get_list("x-trace") == ["call"]


def test_the_idempotency_key_option_beats_a_raw_header() -> None:
    recorder = Recorder(reply(202, fixture("sandbox_running.json")))
    client_for(recorder).sandboxes.create(
        image="alpine", idempotency_key="typed-1", extra_headers={"Idempotency-Key": "raw-1"}
    )
    assert recorder.requests[0].headers.get_list("idempotency-key") == ["typed-1"]


# Per-call max_retries


def test_max_retries_on_a_call_replaces_the_client_s(no_sleep: list[float]) -> None:
    recorder = Recorder(reply(500, INTERNAL))
    with pytest.raises(meadow.InternalServerError):
        client_for(recorder).sandboxes.get(SANDBOX, max_retries=0)
    assert len(recorder.requests) == 1
    recorder = Recorder(reply(500, INTERNAL), reply(500, INTERNAL), reply(200, fixture("sandbox_running.json")))
    client_for(recorder, max_retries=0).sandboxes.get(SANDBOX, max_retries=2)
    assert len(recorder.requests) == 3


async def test_max_retries_and_extra_headers_reach_the_async_client(no_sleep: list[float]) -> None:
    recorder = Recorder(reply(500, INTERNAL), reply(200, fixture("sandbox_running.json")))
    client = async_client_for(recorder, max_retries=0)
    await client.sandboxes.get(SANDBOX, max_retries=1, extra_headers={"X-Trace": "t1"})
    assert [r.headers["x-trace"] for r in recorder.requests] == ["t1", "t1"]


@pytest.mark.parametrize("value", [-1, True, 1.5])
def test_a_bad_max_retries_is_refused_before_any_request(value: Any) -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError, match="max_retries"):
        client_for(recorder).sandboxes.get(SANDBOX, max_retries=value)
    assert recorder.requests == []


# The client's own options are checked like a call's


@pytest.mark.parametrize("owner", [meadow.Meadow, meadow.AsyncMeadow])
@pytest.mark.parametrize(
    ("option", "value"),
    [
        ("max_retries", -1),
        ("max_retries", True),
        ("max_retries", 1.5),
        ("timeout", 0),
        ("timeout", -1.0),
        ("timeout", float("nan")),
        ("timeout", float("inf")),
        ("timeout", True),
        ("timeout", "10"),
        ("max_response_bytes", 0),
        ("max_response_bytes", -1),
        ("max_response_bytes", 1.5),
        ("max_response_bytes", True),
        ("max_download_bytes", 0),
        ("max_download_bytes", -1),
        ("max_download_bytes", None),
    ],
)
def test_a_bad_client_option_is_refused(owner: Any, option: str, value: Any) -> None:
    with pytest.raises(meadow.MeadowError, match=option):
        owner(api_key=API_KEY, base_url=BASE_URL, **{option: value})


@pytest.mark.parametrize("owner", [meadow.Meadow, meadow.AsyncMeadow])
def test_the_client_takes_every_good_option_value(owner: Any) -> None:
    owner(api_key=API_KEY, base_url=BASE_URL, max_retries=0, timeout=None, max_response_bytes=1, max_download_bytes=1)
    owner(api_key=API_KEY, base_url=BASE_URL, max_retries=5, timeout=0.2, max_response_bytes=10**9)


def test_the_client_and_a_call_refuse_max_retries_with_one_message() -> None:
    with pytest.raises(meadow.MeadowError) as on_client:
        meadow.Meadow(api_key=API_KEY, base_url=BASE_URL, max_retries=-1)
    with pytest.raises(meadow.MeadowError) as on_call:
        client_for(Recorder()).sandboxes.get(SANDBOX, max_retries=-1)
    assert str(on_client.value) == str(on_call.value)


def test_the_sandbox_handle_passes_the_options_on() -> None:
    recorder = Recorder(reply(200, fixture("sandbox_running.json")), reply(204))
    sandbox = client_for(recorder).sandboxes.get(SANDBOX)
    sandbox.upload_file("/tmp/a", b"x", extra_headers={"X-Trace": "upload"}, max_retries=0)
    assert recorder.requests[1].headers["x-trace"] == "upload"


def test_every_page_of_a_list_keeps_the_call_s_options() -> None:
    first = {"object": "list", "data": [], "has_more": True, "next_cursor": "cur_0000000000000000000000c1"}
    last = {"object": "list", "data": [], "has_more": False, "next_cursor": None}
    recorder = Recorder(reply(200, first), reply(200, last))
    page = client_for(recorder).images.list(extra_headers={"X-Trace": "pages"})
    page.get_next_page()
    assert [r.headers["x-trace"] for r in recorder.requests] == ["pages", "pages"]


# wait_running


def test_wait_running_waits_300_seconds_and_polls_every_second() -> None:
    for owner in (meadow.Meadow, meadow.AsyncMeadow):
        client = owner(api_key=API_KEY, base_url=BASE_URL)
        for method in (client.sandboxes.wait_running, type(_handle(client)).wait_running):
            params = inspect.signature(method).parameters
            assert params["timeout"].default == 300.0
            assert params["interval"].default == 1.0


@pytest.mark.parametrize("interval", [0, -1.0, float("nan")])
async def test_wait_running_refuses_an_interval_that_is_not_above_zero(interval: float) -> None:
    creating = {**fixture("sandbox_running.json"), "status": "creating"}
    recorder = Recorder()
    sync_client = client_for(recorder)
    async_client = async_client_for(recorder)
    with pytest.raises(meadow.MeadowError, match="interval"):
        sync_client.sandboxes.wait_running(SANDBOX, interval=interval)
    with pytest.raises(meadow.MeadowError, match="interval"):
        meadow.Sandbox(sync_client, types.Sandbox.from_dict(creating)).wait_running(interval=interval)
    with pytest.raises(meadow.MeadowError, match="interval"):
        await async_client.sandboxes.wait_running(SANDBOX, interval=interval)
    with pytest.raises(meadow.MeadowError, match="interval"):
        await meadow.AsyncSandbox(async_client, types.Sandbox.from_dict(creating)).wait_running(interval=interval)
    assert recorder.requests == []


def _handle(client: Any) -> Any:
    data = types.Sandbox.from_dict(fixture("sandbox_running.json"))
    return meadow.Sandbox(client, data) if isinstance(client, meadow.Meadow) else meadow.AsyncSandbox(client, data)


# Every method takes the per-call options


def _public_methods() -> list[tuple[str, Any]]:
    found: list[tuple[str, Any]] = []
    for owner in (meadow.Meadow, meadow.AsyncMeadow):
        client = owner(api_key=API_KEY, base_url=BASE_URL)
        for group_name, group in vars(client).items():
            if group_name.startswith("_") or not hasattr(group, "_client"):
                continue
            for name, method in inspect.getmembers(group, inspect.ismethod):
                if not name.startswith("_"):
                    found.append((f"{owner.__name__}.{group_name}.{name}", method))
        handle = _handle(client)
        for owner_object in (handle, handle.files, handle.ports):
            for name, method in inspect.getmembers(owner_object, inspect.ismethod):
                if not name.startswith("_"):
                    found.append((f"{type(owner_object).__name__}.{name}", method))
    return found


# Methods that send no request, so they take no per-call options.
SENDS_NOTHING = {
    "files",
    "ports",
    "code",
    "desktop",
    "sidecars",
    "mounts",
    "logs",
    "metrics",
    "openai_base_url",
    "anthropic_base_url",
    "google_base_url",
}


def test_every_public_method_takes_max_retries_and_extra_headers() -> None:
    methods = _public_methods()
    assert len(methods) > 100
    missing = [
        name
        for name, method in methods
        if name.rsplit(".", 1)[1] not in SENDS_NOTHING
        and not {"max_retries", "extra_headers"} <= set(inspect.signature(method).parameters)
    ]
    assert missing == []


# Empty credentials, a raw Idempotency-Key, and an http_client's own Authorization


@pytest.mark.parametrize("option", ["session_token", "api_key"])
def test_an_empty_credential_passed_in_code_never_falls_back_to_the_key_variable(
    option: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("MEADOW_API_KEY", API_KEY)
    with pytest.raises(meadow.MeadowError, match="api_key client option must be set"):
        meadow.Meadow(**{option: ""})


def test_a_raw_idempotency_key_replaces_the_generated_one_and_makes_the_create_replayable(
    no_sleep: list[float],
) -> None:
    recorder = Recorder(reply(503, INTERNAL), reply(202, fixture("sandbox_running.json")))
    session_client(recorder).sandboxes.create(image="alpine", extra_headers={"Idempotency-Key": "raw-1"})
    assert [r.headers.get_list("idempotency-key") for r in recorder.requests] == [["raw-1"], ["raw-1"]]
    recorder = Recorder(reply(202, fixture("sandbox_running.json")))
    client_for(recorder).sandboxes.create(image="alpine", extra_headers={"idempotency-key": "raw-2"})
    assert recorder.requests[0].headers.get_list("idempotency-key") == ["raw-2"]


@pytest.mark.parametrize("http_options", [{"headers": {"Authorization": "Bearer inherited"}}, {"auth": ("u", "p")}])
def test_an_http_client_s_own_authorization_never_reaches_a_request(http_options: dict[str, Any]) -> None:
    recorder = Recorder(reply(202, {"status": "received"}), reply(200, fixture("sandbox_running.json")))
    http = httpx.Client(transport=httpx.MockTransport(recorder), **http_options)
    client = meadow.Meadow(api_key=API_KEY, base_url=BASE_URL, http_client=http)
    client.access_requests.create(email="a@example.com", name="A", company="C", use_case="Agents testing", needs="both")
    client.sandboxes.get(SANDBOX)
    public, keyed = recorder.requests
    assert "authorization" not in public.headers
    assert keyed.headers.get_list("authorization") == [f"Bearer {API_KEY}"]


# Whitespace and line breaks in a credential

PADDED = [f"{API_KEY}\n", f"{API_KEY}\r\n", f"  {API_KEY}\t", f"\n{API_KEY} \n"]


@pytest.mark.parametrize("value", PADDED)
def test_whitespace_at_the_ends_of_a_key_option_is_dropped(value: str) -> None:
    recorder = Recorder(reply(200, {"object": "list", "data": []}))
    client = meadow.Meadow(
        api_key=value, base_url=BASE_URL, http_client=httpx.Client(transport=httpx.MockTransport(recorder))
    )
    assert client.api_key == API_KEY
    client.members.list()
    assert recorder.requests[0].headers["authorization"] == f"Bearer {API_KEY}"


@pytest.mark.parametrize("value", PADDED)
def test_whitespace_at_the_ends_of_the_key_variable_is_dropped(value: str, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MEADOW_API_KEY", value)
    assert meadow.Meadow(base_url=BASE_URL).api_key == API_KEY
    assert meadow.AsyncMeadow(base_url=BASE_URL).api_key == API_KEY


def test_whitespace_at_the_ends_of_a_session_token_is_dropped() -> None:
    assert meadow.Meadow(session_token=f" {SESSION}\n", base_url=BASE_URL).session_token == SESSION


@pytest.mark.parametrize("option", ["session_token", "api_key"])
def test_a_credential_of_only_whitespace_in_code_is_empty(option: str, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MEADOW_API_KEY", API_KEY)
    with pytest.raises(meadow.MeadowError, match="api_key client option must be set"):
        meadow.Meadow(**{option: " \t\r\n"})


def test_a_key_variable_of_only_whitespace_is_missing(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MEADOW_API_KEY", "\n")
    with pytest.raises(meadow.MeadowError, match="api_key client option must be set"):
        meadow.Meadow()


def test_a_key_and_a_session_token_of_only_whitespace_are_not_both() -> None:
    assert meadow.Meadow(api_key=" ", session_token=SESSION, base_url=BASE_URL).session_token == SESSION


SECRET = "mdw_live_0000secret0000"


@pytest.mark.parametrize("inside", ["\r", "\n", "\0", "\r\n"])
@pytest.mark.parametrize(
    ("option", "source"),
    [
        ("api_key", "api_key option"),
        ("session_token", "session_token option"),
        (None, "MEADOW_API_KEY environment variable"),
    ],
)
def test_a_line_break_or_nul_inside_a_credential_is_refused_without_quoting_it(
    inside: str, option: str | None, source: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    if option is None and "\0" in inside:
        pytest.skip("an environment variable cannot hold NUL")
    value = f"{SECRET[:8]}{inside}{SECRET[8:]}"
    monkeypatch.delenv("MEADOW_API_KEY", raising=False)
    options: dict[str, Any] = {"base_url": BASE_URL}
    if option is None:
        monkeypatch.setenv("MEADOW_API_KEY", value)
    else:
        options[option] = value
    for make in (meadow.Meadow, meadow.AsyncMeadow):
        with pytest.raises(meadow.MeadowError) as caught:
            make(**options)
        text = f"{caught.value!s} {caught.value!r} {caught.value.args!r}"
        assert source in str(caught.value)
        assert SECRET[:8] not in text and SECRET[8:] not in text
        assert caught.value.__cause__ is None and caught.value.__context__ is None
