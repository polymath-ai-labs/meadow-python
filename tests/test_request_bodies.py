"""What reaches the wire for values the server reads differently when they
are left out, None, empty or zero. Each case runs on the sync and the async
client, and checks the bytes the fake server received."""

from __future__ import annotations

import inspect
import json
from collections.abc import Callable
from typing import Any

import pytest

import meadow
from tests.conftest import Recorder, async_client_for, client_for, fixture, reply

T0 = "2026-01-01T00:00:00Z"
SANDBOX = "sbx_0000000000000000000000a1"
EXEC = "exe_0000000000000000000000e1"
KEY = "key_0000000000000000000000k1"
PROJECT = "prj_0000000000000000000000p1"
PROVIDER_KEY = {"provider": "modal", "created_at": T0}
IMAGE = {"id": "img_0000000000000000000000i1", "builds": [], "created_at": T0}
KEY_BODY = {"id": KEY, "project_id": PROJECT, "created_at": T0}
PROJECT_BODY = {"id": PROJECT, "name": "p", "restricted": False, "created_at": T0}
EXEC_RESULT = {"exit_code": 0, "stdout": "", "stderr": "", "timed_out": False}
EXEC_BODY = {"id": EXEC, "status": "running"}
ABSENT = object()
SORTED_ROUTING = {
    "models": {
        "sort": "price",
        "max_price": {"prompt": 1, "completion": "0.5"},
        "per_model": {"claude-haiku-4-5": {"sort": {"by": "price", "partition": "none"}}},
    }
}

# (name, the call, a maker of the answer, the body fields it must send;
# ABSENT means the field must not be in the body)
CASES: list[tuple[str, Callable[[Any], Any], Callable[[], Any], dict[str, Any]]] = [
    (
        "project_ids left out is not sent",
        lambda c: c.provider_keys.set("modal", credentials={"token_id": "t"}),
        lambda: reply(200, PROVIDER_KEY),
        {"project_ids": ABSENT},
    ),
    (
        "project_ids None is not sent: the API refuses null",
        lambda c: c.provider_keys.set("modal", credentials={"token_id": "t"}, project_ids=None),
        lambda: reply(200, PROVIDER_KEY),
        {"project_ids": ABSENT},
    ),
    (
        "project_ids [] is sent, so the server can refuse it",
        lambda c: c.provider_keys.set("modal", credentials={"token_id": "t"}, project_ids=[]),
        lambda: reply(200, PROVIDER_KEY),
        {"project_ids": []},
    ),
    (
        "project_ids listed",
        lambda c: c.provider_keys.set("modal", credentials={"token_id": "t"}, project_ids=(PROJECT, "prj_00b2")),
        lambda: reply(200, PROVIDER_KEY),
        {"project_ids": [PROJECT, "prj_00b2"]},
    ),
    (
        "project_id left out is not sent",
        lambda c: c.provider_keys.set("modal", credentials={"token_id": "t"}),
        lambda: reply(200, PROVIDER_KEY),
        {"project_id": ABSENT},
    ),
    (
        "project_id sent as given",
        lambda c: c.provider_keys.set("modal", credentials={"token_id": "t"}, project_id=PROJECT),
        lambda: reply(200, PROVIDER_KEY),
        {"project_id": PROJECT, "project_ids": ABSENT},
    ),
    (
        "build_on []: build on no provider now",
        lambda c: c.images.create(dockerfile="FROM alpine", build_on=[]),
        lambda: reply(202, IMAGE),
        {"build_on": []},
    ),
    (
        "build_on left out: every provider",
        lambda c: c.images.create(dockerfile="FROM alpine"),
        lambda: reply(202, IMAGE),
        {"build_on": ABSENT},
    ),
    (
        "image registry_auth {} is read as left out, so it is not sent",
        lambda c: c.images.create(dockerfile="FROM alpine", registry_auth={}),
        lambda: reply(202, IMAGE),
        {"registry_auth": ABSENT},
    ),
    (
        "sandbox empty maps and lists are read as left out, so they are not sent",
        lambda c: c.sandboxes.create(
            image="alpine", env={}, labels={}, ports=[], network={}, resources={}, provider={}, registry_auth={}
        ),
        lambda: reply(202, fixture("sandbox_running.json")),
        {
            "env": ABSENT,
            "labels": ABSENT,
            "ports": ABSENT,
            "network": ABSENT,
            "resources": ABSENT,
            "provider": ABSENT,
            "registry_auth": ABSENT,
        },
    ),
    (
        "sandbox non-empty maps and lists are sent",
        lambda c: c.sandboxes.create(image="alpine", env={"A": "1"}, ports=[8080], network={"block_all": True}),
        lambda: reply(202, fixture("sandbox_running.json")),
        {"env": {"A": "1"}, "ports": [8080], "network": {"block_all": True}},
    ),
    (
        "sandbox network None on update sends the open rule set",
        lambda c: c.sandboxes.update(SANDBOX, network=None),
        lambda: reply(200, fixture("sandbox_running.json")),
        {"network": {}},
    ),
    (
        "exec env {} is read as no extra variables, so it is not sent",
        lambda c: c.sandboxes.exec(SANDBOX, "true", env={}),
        lambda: reply(200, EXEC_RESULT),
        {"env": ABSENT},
    ),
    (
        "background exec env {} is not sent",
        lambda c: c.sandboxes.exec_background(SANDBOX, "true", env={}),
        lambda: reply(202, EXEC_BODY),
        {"env": ABSENT, "background": True},
    ),
    (
        "exec timeout 0 is sent, so the server can refuse it",
        lambda c: c.sandboxes.exec(SANDBOX, "true", timeout_seconds=0),
        lambda: reply(200, EXEC_RESULT),
        {"timeout_seconds": 0, "env": ABSENT},
    ),
    (
        "project update routing {} is sent: it replaces the routing",
        lambda c: c.projects.update(PROJECT, routing={}),
        lambda: reply(200, PROJECT_BODY),
        {"routing": {}},
    ),
    (
        "project routing sort and max_price are sent as written",
        lambda c: c.projects.update(PROJECT, routing=SORTED_ROUTING),
        lambda: reply(200, {**PROJECT_BODY, "routing": SORTED_ROUTING}),
        {"routing": SORTED_ROUTING},
    ),
    (
        "key update sends only what was passed",
        lambda c: c.keys.update(KEY, name="ci"),
        lambda: reply(200, KEY_BODY),
        {"name": "ci", "max_requests": ABSENT, "max_tokens": ABSENT, "limit": ABSENT, "allowed_models": ABSENT},
    ),
    (
        "key update zero limits are sent as 0",
        lambda c: c.keys.update(KEY, max_requests=0, max_tokens=0, limit=0, max_sandboxes=0),
        lambda: reply(200, KEY_BODY),
        {"max_requests": 0, "max_tokens": 0, "limit": 0, "max_sandboxes": 0},
    ),
    (
        "key update None sends null, which removes the limit",
        lambda c: c.keys.update(KEY, max_tokens=None, allowed_models=None, name=None),
        lambda: reply(200, KEY_BODY),
        {"max_tokens": None, "allowed_models": None, "name": None, "max_requests": ABSENT},
    ),
    (
        "key update empty list is sent, so the server can refuse it",
        lambda c: c.keys.update(KEY, allowed_providers=[]),
        lambda: reply(200, KEY_BODY),
        {"allowed_providers": []},
    ),
    (
        "key create zero limits are sent as 0",
        lambda c: c.keys.create(project_id=PROJECT, max_requests=0, max_tokens=0, limit=0, max_sandboxes=0),
        lambda: reply(201, {**KEY_BODY, "secret": "mdw_00000000"}),
        {"max_requests": 0, "max_tokens": 0, "limit": 0, "max_sandboxes": 0, "scopes": ABSENT, "name": ABSENT},
    ),
    (
        "key create empty scopes are sent",
        lambda c: c.keys.create(project_id=PROJECT, scopes=[]),
        lambda: reply(201, {**KEY_BODY, "secret": "mdw_00000000"}),
        {"scopes": []},
    ),
    (
        "key create sends pause_sandboxes, spend_headers and tool_hold",
        lambda c: c.keys.create(
            project_id=PROJECT,
            limit=10,
            limit_action="pause_sandboxes",
            spend_headers=True,
            tool_hold="estimated",
        ),
        lambda: reply(201, {**KEY_BODY, "secret": "mdw_00000000"}),
        {"limit": 10, "limit_action": "pause_sandboxes", "spend_headers": True, "tool_hold": "estimated"},
    ),
    (
        "key update sends pause_sandboxes, spend_headers and tool_hold",
        lambda c: c.keys.update(KEY, limit_action="pause_sandboxes", spend_headers=False, tool_hold="strict"),
        lambda: reply(200, KEY_BODY),
        {"limit_action": "pause_sandboxes", "spend_headers": False, "tool_hold": "strict"},
    ),
    (
        "key update omits spend_headers and tool_hold when None, clears limit_action when None",
        lambda c: c.keys.update(KEY, limit_action=None, spend_headers=None, tool_hold=None),
        lambda: reply(200, KEY_BODY),
        {"limit_action": None, "spend_headers": ABSENT, "tool_hold": ABSENT},
    ),
    (
        "key rotate grace period 0 is sent",
        lambda c: c.keys.rotate(KEY, grace_period_seconds=0),
        lambda: reply(200, {**KEY_BODY, "secret": "mdw_00000000"}),
        {"grace_period_seconds": 0},
    ),
    (
        "project update zero cap is sent as 0",
        lambda c: c.projects.update(PROJECT, max_sandboxes=0),
        lambda: reply(200, PROJECT_BODY),
        {"max_sandboxes": 0, "webhook_url": ABSENT, "name": ABSENT},
    ),
    (
        "project update None sends null, which removes the webhook",
        lambda c: c.projects.update(PROJECT, webhook_url=None, max_sandboxes=None),
        lambda: reply(200, PROJECT_BODY),
        {"webhook_url": None, "max_sandboxes": None},
    ),
    (
        "project create zero cap is sent",
        lambda c: c.projects.create(name="p", max_sandboxes=0),
        lambda: reply(201, PROJECT_BODY),
        {"name": "p", "max_sandboxes": 0, "webhook_url": ABSENT},
    ),
]


async def _call(client: Any, call: Callable[[Any], Any]) -> Any:
    result = call(client)
    return await result if inspect.isawaitable(result) else result


def _check(body: dict[str, Any], want: dict[str, Any]) -> None:
    for field, value in want.items():
        if value is ABSENT:
            assert field not in body, f"{field} was sent: {body}"
        else:
            assert field in body, f"{field} was not sent: {body}"
            assert body[field] == value, f"{field}: sent {body[field]!r}, want {value!r}"


@pytest.mark.parametrize(("name", "call", "answer", "want"), CASES, ids=[case[0] for case in CASES])
def test_sync_body(name: str, call: Callable[[Any], Any], answer: Callable[[], Any], want: dict[str, Any]) -> None:
    recorder = Recorder(answer())
    call(client_for(recorder))
    _check(json.loads(recorder.requests[0].content), want)


@pytest.mark.parametrize(("name", "call", "answer", "want"), CASES, ids=[case[0] for case in CASES])
async def test_async_body(
    name: str, call: Callable[[Any], Any], answer: Callable[[], Any], want: dict[str, Any]
) -> None:
    recorder = Recorder(answer())
    async with async_client_for(recorder) as client:
        await _call(client, call)
    _check(json.loads(recorder.requests[0].content), want)


BUDGET = {
    "id": "bud_0000000000000000000000b1",
    "object": "budget",
    "scope": "account",
    "limit_usd": 50,
    "reset_interval": "monthly",
    "spend_usd": 0,
    "remaining_usd": 50,
    "resets_at": T0,
    "unknown_cost_records": 0,
    "created_at": T0,
    "updated_at": T0,
}


@pytest.mark.parametrize(("thresholds", "want"), [(None, ABSENT), ([], []), ([50], [50])])
async def test_budget_alert_thresholds(thresholds: Any, want: Any) -> None:
    for make in (client_for, async_client_for):
        recorder = Recorder(reply(200, BUDGET))
        client = make(recorder)
        await _call(
            client, lambda c: c.budgets.set(limit_usd=50, reset_interval="monthly", alert_thresholds=thresholds)
        )
        _check(json.loads(recorder.requests[0].content), {"alert_thresholds": want})


EMPTY_LIST = {"object": "list", "data": [], "has_more": False, "next_cursor": None}


@pytest.mark.parametrize(
    ("call", "answer", "params"),
    [
        (
            lambda c: c.sandboxes.get_exec(SANDBOX, EXEC, stdout_offset=0, stderr_offset=0, wait_seconds=0),
            EXEC_BODY,
            {"stdout_offset": "0", "stderr_offset": "0", "wait_seconds": "0"},
        ),
        (lambda c: c.sandboxes.list(limit=1, label=["team=a"]), EMPTY_LIST, {"limit": "1", "label": "team=a"}),
        (
            lambda c: c.usage.list_requests(status="served", fell_back=False),
            EMPTY_LIST,
            {"status": "served", "fell_back": "false"},
        ),
        (
            lambda c: c.usage.list_requests(outcome="cut_by_limit"),
            EMPTY_LIST,
            {"outcome": "cut_by_limit"},
        ),
        (
            lambda c: c.keys.list(source="api"),
            EMPTY_LIST,
            {"source": "api"},
        ),
        (lambda c: c.audit_logs.list(type="key.created"), EMPTY_LIST, {"type": "key.created"}),
    ],
    ids=["zero offsets", "sandbox filters", "usage filters", "usage outcome", "key source", "audit type"],
)
async def test_query_values(call: Callable[[Any], Any], answer: Any, params: dict[str, str]) -> None:
    for make in (client_for, async_client_for):
        recorder = Recorder(reply(200, answer))
        await _call(make(recorder), call)
        sent = recorder.requests[0].url.params
        for name, value in params.items():
            assert sent.get(name) == value, f"{name}: sent {sent.get(name)!r}"


@pytest.mark.parametrize(
    "call",
    [
        lambda c: c.sandboxes.create(image="alpine", idempotency_key=""),
        lambda c: c.images.create(dockerfile="FROM alpine", idempotency_key=""),
        lambda c: c.projects.create(name="p", idempotency_key=""),
        lambda c: c.keys.create(project_id=PROJECT, idempotency_key=""),
        lambda c: c.sandboxes.exec_background(SANDBOX, "true", idempotency_key=""),
        lambda c: c.keys.rotate(KEY, idempotency_key=""),
    ],
    ids=["sandbox", "image", "project", "key", "background exec", "key rotation"],
)
async def test_an_empty_idempotency_key_is_refused(call: Callable[[Any], Any]) -> None:
    for make in (client_for, async_client_for):
        recorder = Recorder()
        with pytest.raises(meadow.MeadowError, match="idempotency_key must not be empty"):
            await _call(make(recorder), call)
        assert recorder.requests == []


def test_a_chosen_idempotency_key_is_sent() -> None:
    recorder = Recorder(reply(202, fixture("sandbox_running.json")))
    client_for(recorder).sandboxes.create(image="alpine", idempotency_key="mine-1")
    assert recorder.requests[0].headers["idempotency-key"] == "mine-1"


async def test_a_rotation_sends_an_idempotency_key() -> None:
    rotated = {**KEY_BODY, "secret": "mdw_new_0000000000000000"}
    for make in (client_for, async_client_for):
        recorder = Recorder(reply(200, rotated), reply(200, rotated))
        client = make(recorder)
        await _call(client, lambda c: c.keys.rotate(KEY))
        await _call(client, lambda c: c.keys.rotate(KEY, idempotency_key="rotate-1"))
        first, chosen = recorder.requests
        assert len(first.headers["idempotency-key"]) == 36
        assert chosen.headers["idempotency-key"] == "rotate-1"


async def test_keys_list_and_usage_list_keep_new_filters_across_pages() -> None:
    page1 = {"object": "list", "data": [], "has_more": True, "next_cursor": "cur_2"}
    page2 = {"object": "list", "data": [], "has_more": False, "next_cursor": None}
    for make in (client_for, async_client_for):
        recorder = Recorder(reply(200, page1), reply(200, page2))
        page = await _call(make(recorder), lambda c: c.keys.list(source="playground"))
        await _call(page, lambda p: p.get_next_page())
        assert [r.url.params.get("source") for r in recorder.requests] == ["playground", "playground"]
        assert recorder.requests[1].url.params.get("cursor") == "cur_2"

        recorder = Recorder(reply(200, page1), reply(200, page2))
        page = await _call(make(recorder), lambda c: c.usage.list_requests(outcome="cut_by_limit"))
        await _call(page, lambda p: p.get_next_page())
        assert [r.url.params.get("outcome") for r in recorder.requests] == ["cut_by_limit", "cut_by_limit"]
        assert recorder.requests[1].url.params.get("cursor") == "cur_2"
