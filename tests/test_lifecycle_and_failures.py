"""Pause, resume, snapshots, volumes, the desktop, providers, agent sign-ins,
SandboxFailedError and error details, replayed from answers recorded from
the live API on 2026-12-03 (ids replaced with made-up ones)."""

from __future__ import annotations

import asyncio
import json
from typing import Any

import httpx2 as httpx
import pytest

import meadow
from meadow import types
from tests.conftest import API_KEY, Recorder, async_client_for, client_for, fixture, reply

REC = fixture("recorded.json")
SANDBOX = "sbx_0000000000000000000000a1"


def recorded(name: str) -> httpx.Response:
    """The recorded answer ``name``, with its status, body and request id."""
    rec = REC[name]
    return reply(rec["status"], rec["body"], {"x-request-id": rec["request_id"]})


def sent(request: httpx.Request) -> Any:
    return json.loads(request.content) if request.content else None


def failed_sandbox(**extra: Any) -> dict[str, Any]:
    return {
        **fixture("sandbox_running.json"),
        "status": "failed",
        "failure_reason": "image_pull_failed",
        "attempts": [
            {
                "provider": "daytona",
                "outcome": "error",
                "reason": "image_pull_failed",
                "detail": f"pull access denied for ghcr.io/x/does-not-exist, token {API_KEY}",
            }
        ],
        **extra,
    }


# The recorded flow


def test_the_recorded_pause_snapshot_flow(no_sleep: list[float]) -> None:
    recorder = Recorder(
        recorded("create_pause_capable"),
        recorded("exec_marker"),
        recorded("pause"),
        recorded("exec_while_paused"),
        recorded("resume"),
        recorded("exec_read"),
        recorded("snapshot_creating"),
        reply(200, REC["snapshot_creating"]["body"]),
        recorded("snapshot_ready"),
        recorded("create_from_snapshot"),
        recorded("snapshot_delete_204"),
        recorded("delete_202"),
    )
    client = client_for(recorder)
    sandbox = client.sandboxes.create(
        capabilities=["pause"],
        provider={"only": ["daytona"]},
        resources={"cpu": 1, "memory_mb": 1024},
        timeout_seconds=1200,
        labels={"sdk-probe": "raw"},
        wait=True,
    )
    body = sent(recorder.requests[0])
    assert body == REC["create_pause_capable"]["request"]
    assert "image" not in body
    assert sandbox.status == "running" and sandbox.image == "daytonaio/sandbox:0.11.0"
    assert "pause" in sandbox.capabilities and sandbox.billing == "direct"
    assert sandbox.exec("echo hi > /tmp/marker").exit_code == 0

    assert sandbox.pause() is sandbox
    assert sandbox.status == "paused" and sandbox.paused_at is not None
    assert sandbox._request_id == REC["pause"]["request_id"]
    with pytest.raises(meadow.ConflictError) as caught:
        sandbox.exec("true")
    assert caught.value.code == "conflict"
    assert "sandbox is paused; resume it first" in str(caught.value)
    assert sandbox.resume().status == "running"
    assert sandbox.exec("cat /tmp/marker").stdout == "hi\n"

    snapshot = sandbox.snapshot(name="sdk-probe-raw", ttl_seconds=3600)
    assert snapshot.status == "creating" and snapshot.sandbox_id == sandbox.id
    snap_request = recorder.requests[6]
    assert snap_request.url.path == f"/v1/sandboxes/{sandbox.id}/snapshot"
    assert sent(snap_request) == {"name": "sdk-probe-raw", "ttl_seconds": 3600}
    assert snap_request.headers["idempotency-key"]
    assert "wait_timeout_seconds" not in snap_request.url.params

    ready = client.snapshots.wait_ready(snapshot.id, interval=0.01)
    assert ready.status == "ready"
    copy = client.sandboxes.create(snapshot_id=snapshot.id, timeout_seconds=1200, labels={"sdk-probe": "raw"})
    assert sent(recorder.requests[9])["snapshot_id"] == snapshot.id
    assert copy.snapshot_id == snapshot.id or copy.snapshot_id in (None, types.UNSET)
    assert client.snapshots.delete(snapshot.id) is None
    sandbox.delete()
    assert sandbox.status == "terminating"
    assert [r.url.path for r in recorder.requests][-2:] == [
        f"/v1/snapshots/{snapshot.id}",
        f"/v1/sandboxes/{sandbox.id}",
    ]


def test_the_async_client_pauses_resumes_and_snapshots() -> None:
    recorder = Recorder(recorded("pause"), recorded("resume"), recorded("snapshot_creating"), recorded("snapshot_list"))

    async def run() -> None:
        async with async_client_for(recorder) as client:
            paused = await client.sandboxes.pause(SANDBOX)
            assert paused.status == "paused"
            resumed = await client.sandboxes.resume(SANDBOX)
            assert resumed.status == "running"
            snap = await client.sandboxes.snapshot(SANDBOX, memory=False, end_sandbox=False)
            assert snap.status == "creating"
            page = await client.snapshots.list(sandbox_id=SANDBOX, limit=5)
            assert [s.status for s in page.data] == ["ready"]

    asyncio.run(run())
    paths = [(r.method, r.url.path) for r in recorder.requests]
    assert paths[:3] == [
        ("POST", f"/v1/sandboxes/{SANDBOX}/pause"),
        ("POST", f"/v1/sandboxes/{SANDBOX}/resume"),
        ("POST", f"/v1/sandboxes/{SANDBOX}/snapshot"),
    ]
    assert sent(recorder.requests[2]) == {"memory": False, "end_sandbox": False}
    assert dict(recorder.requests[3].url.params) == {"sandbox_id": SANDBOX, "limit": "5"}


def test_a_snapshot_with_wait_sends_the_wait_and_holds_longer() -> None:
    recorder = Recorder(reply(201, REC["snapshot_ready"]["body"]))
    client_for(recorder).sandboxes.snapshot(SANDBOX, wait=True, wait_timeout_seconds=120)
    request = recorder.requests[0]
    assert request.url.params["wait"] == "true" and request.url.params["wait_timeout_seconds"] == "120"
    assert request.extensions["timeout"]["read"] == pytest.approx(150, abs=1)


def test_a_snapshot_is_resent_after_a_5xx_only_with_an_idempotency_key(no_sleep: list[float]) -> None:
    keyed = Recorder(*[reply(500, {}) for _ in range(3)])
    with pytest.raises(meadow.InternalServerError):
        client_for(keyed).sandboxes.snapshot(SANDBOX)
    assert len(keyed.requests) == 3
    assert len({r.headers["idempotency-key"] for r in keyed.requests}) == 1
    unkeyed = Recorder(*[reply(500, {}) for _ in range(3)])
    session = meadow.Meadow(
        session_token="sess_00000000000000000000",
        base_url="https://meadow.test",
        http_client=httpx.Client(transport=httpx.MockTransport(unkeyed)),
    )
    with pytest.raises(meadow.InternalServerError):
        session.sandboxes.snapshot(SANDBOX)
    assert len(unkeyed.requests) == 1 and "idempotency-key" not in unkeyed.requests[0].headers


# Snapshot waits


def snapshot_body(status: str, **extra: Any) -> dict[str, Any]:
    return {**REC["snapshot_ready"]["body"], "status": status, **extra}


def test_wait_ready_raises_on_a_failed_snapshot(no_sleep: list[float]) -> None:
    recorder = Recorder(reply(200, snapshot_body("creating")), reply(200, snapshot_body("failed", error="disk full")))
    with pytest.raises(meadow.MeadowError) as caught:
        client_for(recorder).snapshots.wait_ready("snap_000000000000000000000001", interval=0.01)
    assert "failed: disk full" in str(caught.value)


@pytest.mark.parametrize("status", ["deleting", "deleted", "expired"])
def test_wait_ready_raises_on_a_snapshot_that_ended(status: str) -> None:
    with pytest.raises(meadow.MeadowError) as caught:
        client_for(Recorder(reply(200, snapshot_body(status)))).snapshots.wait_ready("snap_1", interval=0.01)
    assert status in str(caught.value)


def test_wait_ready_keeps_polling_an_unknown_status_until_the_timeout() -> None:
    recorder = Recorder(*[reply(200, snapshot_body("replicating")) for _ in range(200)])
    with pytest.raises(meadow.MeadowError) as caught:
        client_for(recorder).snapshots.wait_ready("snap_1", timeout=0.2, interval=0.02)
    assert "still replicating after the wait ended" in str(caught.value)
    assert len(recorder.requests) >= 2


def test_async_wait_ready_returns_the_ready_snapshot(no_sleep: list[float]) -> None:
    recorder = Recorder(reply(200, snapshot_body("creating")), reply(200, snapshot_body("ready")))

    async def run() -> str:
        async with async_client_for(recorder) as client:
            return str((await client.snapshots.wait_ready("snap_1", interval=0.01)).status)

    assert asyncio.run(run()) == "ready"


# Unknown enum values


UNKNOWN_SANDBOX = {
    **fixture("sandbox_running.json"),
    "status": "hibernating",
    "provider": "newcloud",
    "failure_reason": "new_reason",
    "agent": "new-agent",
    "attempts": [{"provider": "newcloud", "outcome": "teleported", "reason": "solar_flare"}],
    "skipped_providers": [
        {
            "provider": "newcloud",
            "reason": "new_skip_reason",
            "health_state": "new_state",
            "consecutive_failures": 1,
            "skipped_at": "2026-01-01T00:00:00Z",
        }
    ],
}


def test_a_sandbox_with_values_nobody_knows_parses() -> None:
    client = client_for(
        Recorder(reply(200, UNKNOWN_SANDBOX), reply(200, {"object": "list", "data": [UNKNOWN_SANDBOX]}))
    )
    sandbox = client.sandboxes.get(SANDBOX)
    assert sandbox.status == "hibernating"
    assert sandbox.provider == "newcloud" and sandbox.failure_reason == "new_reason" and sandbox.agent == "new-agent"
    attempt = sandbox.attempts[0]  # type: ignore[index]
    assert (attempt.provider, attempt.outcome, attempt.reason) == ("newcloud", "teleported", "solar_flare")
    assert sandbox.skipped_providers[0].provider == "newcloud"  # type: ignore[index]
    assert sandbox.data.to_dict()["attempts"] == UNKNOWN_SANDBOX["attempts"]
    assert [s.status for s in client.sandboxes.list()] == ["hibernating"]


def test_an_async_read_with_values_nobody_knows_parses() -> None:
    async def run() -> str:
        async with async_client_for(Recorder(reply(200, UNKNOWN_SANDBOX))) as client:
            return (await client.sandboxes.get(SANDBOX)).status

    assert asyncio.run(run()) == "hibernating"


def test_wait_running_treats_an_unknown_status_as_not_running_yet() -> None:
    recorder = Recorder(*[reply(200, UNKNOWN_SANDBOX) for _ in range(200)])
    with pytest.raises(meadow.MeadowError) as caught:
        client_for(recorder).sandboxes.wait_running(SANDBOX, timeout=0.2, interval=0.02)
    assert not isinstance(caught.value, meadow.SandboxFailedError)
    assert "still hibernating" in str(caught.value)


ROUTE = {
    "object": "sandbox_route",
    "route_source": "request",
    "order_configured": False,
    "allow_fallbacks": True,
    "candidates": [],
    "excluded": [],
}


def test_a_snapshot_a_volume_and_a_route_with_unknown_values_parse() -> None:
    route = {
        **ROUTE,
        "route_source": "new_source",
        "sort": "new_sort",
        "candidates": [
            {
                "provider": "newcloud",
                "skipped": False,
                "probe": False,
                "create_timeout_seconds": 300,
                "cost_status": "known",
                "health": {"state": "new_health", "consecutive_failures": 0},
                "billing": "direct",
            }
        ],
        "excluded": [{"provider": "newcloud", "reason": "new_exclusion"}],
    }
    volume = {"id": "vol_1", "name": "cache", "status": "evaporating", "created_at": "2026-01-01T00:00:00Z"}
    client = client_for(Recorder(reply(200, snapshot_body("replicating")), reply(200, volume), reply(200, route)))
    assert client.snapshots.get("snap_1").status == "replicating"
    assert client.volumes.get("vol_1").status == "evaporating"
    preview = client.sandboxes.preview_route()
    assert preview.candidates[0].provider == "newcloud"  # type: ignore[index]
    assert preview.excluded[0].reason == "new_exclusion"  # type: ignore[index]
    assert preview.candidates[0].health.state == "new_health"  # type: ignore[index]
    assert (preview.route_source, preview.sort) == ("new_source", "new_sort")


def test_an_error_body_with_unknown_enums_still_maps() -> None:
    body = {"error": {"type": "brand_new_type", "code": "x", "message": "m", "retry": "later", "outcome": "maybe"}}
    with pytest.raises(meadow.BadRequestError) as caught:
        client_for(Recorder(reply(400, body))).sandboxes.get(SANDBOX)
    assert caught.value.type == "brand_new_type"


def test_every_generated_enum_takes_a_value_it_does_not_list() -> None:
    enums = [
        value
        for name in types.__all__
        if isinstance(value := getattr(meadow.types, name), type)
        and issubclass(value, str)
        and hasattr(value, "__members__")
    ]
    assert len(enums) > 50
    for enum in enums:
        member = enum("value_nobody_knows")
        assert member == "value_nobody_knows" and member.value == "value_nobody_knows"
        assert str(member) == "value_nobody_knows"
        listed = next(iter(enum))
        assert enum(listed.value) is listed
        with pytest.raises(ValueError):
            enum(7)


# SandboxFailedError


def test_create_raises_on_a_failed_sandbox() -> None:
    recorder = Recorder(reply(202, failed_sandbox(), {"x-request-id": "req_000000000000000000000077"}))
    with pytest.raises(meadow.SandboxFailedError) as caught:
        client_for(recorder).sandboxes.create(image="ghcr.io/x/does-not-exist:none", wait=True)
    err = caught.value
    assert isinstance(err, meadow.MeadowError)
    assert err.sandbox_id == SANDBOX and err.code == "image_pull_failed"
    assert err.request_id == "req_000000000000000000000077"
    assert err.attempts[0]["provider"] == "daytona"
    assert str(err).startswith(
        f"sandbox {SANDBOX} failed: image_pull_failed (request id req_000000000000000000000077): "
        "daytona: pull access denied"
    )
    assert API_KEY not in str(err) + repr(err) + json.dumps(err.attempts)
    assert err.started_sandbox_ids == []


def test_create_without_wait_also_raises_on_a_failed_sandbox() -> None:
    async def run() -> None:
        async with async_client_for(Recorder(reply(202, failed_sandbox(failure_reason=None)))) as client:
            await client.sandboxes.create(image="alpine")

    with pytest.raises(meadow.SandboxFailedError) as caught:
        asyncio.run(run())
    assert caught.value.code is None and "no failure_reason" in str(caught.value)


def test_wait_running_raises_sandbox_failed_error(no_sleep: list[float]) -> None:
    creating = {**fixture("sandbox_running.json"), "status": "creating"}
    recorder = Recorder(
        reply(200, creating), reply(200, failed_sandbox(), {"x-request-id": "req_000000000000000000000088"})
    )
    with pytest.raises(meadow.SandboxFailedError) as caught:
        client_for(recorder).sandboxes.wait_running(SANDBOX, interval=0.01)
    assert caught.value.request_id == "req_000000000000000000000088"
    assert caught.value.code == "image_pull_failed"


def batch(*items: dict[str, Any]) -> dict[str, Any]:
    return {"object": "list", "data": list(items)}


def test_create_batch_sends_count_and_returns_every_copy() -> None:
    one = {**fixture("sandbox_running.json"), "id": "sbx_000000000000000000000001"}
    two = {**fixture("sandbox_running.json"), "id": "sbx_000000000000000000000002"}
    recorder = Recorder(reply(202, batch({"index": 1, "sandbox": two, "error": None}, {"index": 0, "sandbox": one})))
    copies = client_for(recorder).sandboxes.create_batch(count=2, snapshot_id="snap_1", wait=True)
    assert [c.id for c in copies] == ["sbx_000000000000000000000001", "sbx_000000000000000000000002"]
    assert {c._request_id for c in copies} == {"req_000000000000000000000001"}
    assert sent(recorder.requests[0]) == {"count": 2, "snapshot_id": "snap_1"}
    assert recorder.requests[0].headers["idempotency-key"]


def test_create_batch_reads_a_single_sandbox_answer_as_a_batch_of_one() -> None:
    copies = client_for(Recorder(reply(202, fixture("sandbox_running.json")))).sandboxes.create_batch(count=1)
    assert [c.id for c in copies] == [SANDBOX]


def test_create_batch_raises_with_the_copies_that_started() -> None:
    ok = {**fixture("sandbox_running.json"), "id": "sbx_000000000000000000000001"}
    bad = failed_sandbox(id="sbx_000000000000000000000002")
    answer = batch(
        {"index": 0, "sandbox": ok, "error": None},
        {"index": 1, "sandbox": bad, "error": None},
        {"index": 2, "sandbox": None, "error": {"type": "invalid_request", "code": "max_sandboxes", "message": "cap"}},
    )

    async def run() -> None:
        async with async_client_for(Recorder(reply(202, answer))) as client:
            await client.sandboxes.create_batch(count=3, image="alpine")

    with pytest.raises(meadow.SandboxFailedError) as caught:
        asyncio.run(run())
    err = caught.value
    assert err.started_sandbox_ids == ["sbx_000000000000000000000001"]
    assert err.sandbox_id == "sbx_000000000000000000000002" and err.code == "image_pull_failed"
    assert "(2 copies failed)" in str(err)


def test_create_batch_raises_on_a_copy_with_an_error_and_no_sandbox() -> None:
    ok = fixture("sandbox_running.json")
    answer = batch(
        {"index": 0, "sandbox": ok},
        {"index": 1, "sandbox": None, "error": {"type": "t", "code": "quota", "message": "no room"}},
    )
    with pytest.raises(meadow.SandboxFailedError) as caught:
        client_for(Recorder(reply(202, answer))).sandboxes.create_batch(count=2)
    err = caught.value
    assert err.sandbox_id is None and err.code == "quota" and err.started_sandbox_ids == [SANDBOX]
    assert "no room" in str(err) and "req_000000000000000000000001" in str(err)


# Error codes, details and request ids


def test_no_eligible_provider_carries_code_details_and_request_id() -> None:
    rec = REC["no_eligible_provider"]
    recorder = Recorder(recorded("no_eligible_provider"))
    with pytest.raises(meadow.BadRequestError) as caught:
        client_for(recorder).sandboxes.create(
            isolation="vm", provider={"only": ["daytona"]}, labels={"sdk-probe": "raw"}
        )
    assert sent(recorder.requests[0]) == rec["request"]
    err = caught.value
    assert err.code == "no_eligible_provider"
    assert err.request_id == rec["request_id"]
    assert err.details == rec["body"]["error"]["details"]
    text = str(err)
    assert text.startswith("400 no_eligible_provider: no provider in the route can serve this request")
    assert f"(request_id: {rec['request_id']})" in text and '"reason":"isolation"' in text


def test_no_provider_key_carries_code_and_request_id() -> None:
    async def run() -> None:
        async with async_client_for(Recorder(recorded("no_provider_key"))) as client:
            await client.sandboxes.create(provider={"only": ["e2b"]}, wait=True)

    with pytest.raises(meadow.UnprocessableEntityError) as caught:
        asyncio.run(run())
    err = caught.value
    assert err.code == "no_provider_key" and err.request_id == REC["no_provider_key"]["request_id"]
    assert err.details == {} and "details" not in str(err)
    assert str(err).startswith("422 no_provider_key: no usable sandbox provider key")


def test_details_are_sanitized() -> None:
    body = {
        "error": {"code": "x", "message": "m", "details": {"key\n": f"say {API_KEY}", "deep": [[[[[[[[[["x"]]]]]]]]]]}}
    }
    with pytest.raises(meadow.BadRequestError) as caught:
        client_for(Recorder(reply(400, body))).sandboxes.get(SANDBOX)
    shown = json.dumps(caught.value.details) + str(caught.value)
    assert API_KEY not in shown and "\n" not in shown


def test_a_parameter_unknown_error_names_the_param() -> None:
    with pytest.raises(meadow.BadRequestError) as caught:
        client_for(Recorder(recorded("parameter_unknown"))).sandboxes.create(extra_body={"status_bogus": 1})
    assert caught.value.code == "parameter_unknown" and caught.value.param == "status_bogus"


# Request bodies of the new fields and calls


def test_create_and_preview_send_every_new_field() -> None:
    recorder = Recorder(reply(202, fixture("sandbox_running.json")), reply(200, ROUTE))
    client = client_for(recorder)
    fields: dict[str, Any] = {
        "gpu": {"type": ["H100"], "count": 2},
        "capabilities": ["docker"],
        "isolation": "vm",
        "os": "linux",
        "provider": {"order": ["modal"], "ignore": ["e2b"], "options": {"modal": {"region": "us"}}},
        "volumes": [{"id": "vol_1", "path": "/data", "read_only": True}],
        "agent": "claude-code",
        "agent_sign_in": "alice",
    }
    client.sandboxes.create(**fields)
    client.sandboxes.preview_route(gpu="H100", snapshot_id="snap_1")
    assert sent(recorder.requests[0]) == fields
    assert sent(recorder.requests[1]) == {"gpu": "H100", "snapshot_id": "snap_1"}


def test_volumes_create_list_get_and_delete() -> None:
    volume = {"id": "vol_1", "name": "cache", "status": "unbound", "created_at": "2026-01-01T00:00:00Z"}
    recorder = Recorder(
        reply(201, volume),
        reply(200, {"object": "list", "data": [volume], "has_more": False}),
        reply(200, volume),
        reply(204),
        reply(202, {**volume, "status": "deleting"}),
        reply(409, {"error": {"code": "conflict", "message": "a sandbox mounts it"}}),
    )
    client = client_for(recorder)
    assert client.volumes.create(name="cache").id == "vol_1"
    assert recorder.requests[0].headers["idempotency-key"] and sent(recorder.requests[0]) == {"name": "cache"}
    assert [v.name for v in client.volumes.list(limit=10)] == ["cache"]
    assert client.volumes.get("vol_1").status == "unbound"
    assert client.volumes.delete("vol_1") is None
    deleting = client.volumes.delete("vol_1")
    assert deleting is not None and deleting.status == "deleting"
    with pytest.raises(meadow.ConflictError):
        client.volumes.delete("vol_1")
    assert [(r.method, r.url.path) for r in recorder.requests][:4] == [
        ("POST", "/v1/volumes"),
        ("GET", "/v1/volumes"),
        ("GET", "/v1/volumes/vol_1"),
        ("DELETE", "/v1/volumes/vol_1"),
    ]


def test_desktop_screen_and_input() -> None:
    png = b"\x89PNG\r\n\x1a\nrest"
    recorder = Recorder(reply(200, png, {"content-type": "image/png"}), reply(204), reply(500, {}))
    client = client_for(recorder)
    assert client.sandboxes.get_desktop_screen(SANDBOX) == png
    assert recorder.requests[0].headers["accept"] == "image/png"
    client.sandboxes.send_desktop_input(SANDBOX, "click", x=10, y=20)
    assert sent(recorder.requests[1]) == {"type": "click", "x": 10, "y": 20}
    with pytest.raises(meadow.InternalServerError):
        client.sandboxes.send_desktop_input(SANDBOX, "key", keys=["ctrl", "c"])
    assert len(recorder.requests) == 3  # a desktop input is not resent after a 5xx


def test_providers_list_and_get() -> None:
    provider = {"id": "daytona", "access": "key", "configurations": []}
    listed = {"providers": [provider], "capabilities": [{"name": "pause", "meaning": "can pause"}]}
    recorder = Recorder(reply(200, listed), reply(200, provider))
    client = client_for(recorder)
    assert client.providers.list().providers[0].id == "daytona"
    assert client.providers.get("daytona").access == "key"
    assert [r.url.path for r in recorder.requests] == ["/v1/providers", "/v1/providers/daytona"]


def test_agent_credentials_use_the_named_route_only_with_a_name() -> None:
    cred = {
        "agent": "claude-code",
        "name": "default",
        "project_id": "prj_1",
        "last4": "abcd",
        "last_used_at": None,
        "created_by_user_id": None,
        "created_at": "2026-01-01T00:00:00Z",
        "updated_at": "2026-01-01T00:00:00Z",
    }
    recorder = Recorder(
        reply(200, {"object": "list", "has_more": False, "data": [cred]}),
        reply(200, cred),
        reply(200, {**cred, "name": "alice"}),
        reply(204),
        reply(204),
    )
    client = client_for(recorder)
    assert [c.name for c in client.agent_credentials.list()] == ["default"]
    token = "sk-ant-oat01-" + "0" * 20
    stored = client.agent_credentials.put("claude-code", token)
    assert token not in repr(stored)
    client.agent_credentials.put("claude-code", token, name="alice")
    client.agent_credentials.delete("codex")
    client.agent_credentials.delete("claude-code", name="alice")
    assert [(r.method, r.url.path) for r in recorder.requests] == [
        ("GET", "/v1/agent-credentials"),
        ("PUT", "/v1/agent-credentials/claude-code"),
        ("PUT", "/v1/agent-credentials/claude-code/alice"),
        ("DELETE", "/v1/agent-credentials/codex"),
        ("DELETE", "/v1/agent-credentials/claude-code/alice"),
    ]
    assert sent(recorder.requests[1]) == {"credential": token}


def test_an_agent_credential_name_cannot_reach_another_route() -> None:
    with pytest.raises(meadow.MeadowError):
        client_for(Recorder()).agent_credentials.delete("codex", name="../keys")


def test_list_modal_environments_sends_the_token_and_hides_it() -> None:
    answer = {"object": "list", "has_more": False, "data": [{"name": "main", "default": True, "role": "contributor"}]}
    recorder = Recorder(reply(200, answer))
    page = client_for(recorder).provider_keys.list_modal_environments(
        token_id="ak-0000000000", token_secret="as-0000000000"
    )
    assert [e.name for e in page] == ["main"]
    assert recorder.requests[0].url.path == "/v1/provider-keys/modal/environments"
    assert sent(recorder.requests[0]) == {"token_id": "ak-0000000000", "token_secret": "as-0000000000"}
    assert "as-0000000000" not in repr(types.ModalEnvironmentsRequest(token_id="a", token_secret="as-0000000000"))


def test_images_register_sends_builds() -> None:
    image = {
        "id": "img_000000000000000000000001",
        "status": "ready",
        "created_at": "2026-01-01T00:00:00Z",
        "builds": [],
    }
    recorder = Recorder(reply(200, image))
    client_for(recorder).images.register(builds=[{"provider": "daytona", "provider_image_ref": "my-snap"}], name="base")
    assert sent(recorder.requests[0]) == {
        "builds": [{"provider": "daytona", "provider_image_ref": "my-snap"}],
        "name": "base",
    }


def test_default_output_cap_on_keys_and_projects() -> None:
    recorder = Recorder(*[reply(500, {}) for _ in range(4)])
    client = client_for(recorder, max_retries=0)
    for call in (
        lambda: client.keys.create(project_id="prj_1", default_output_cap=16000),
        lambda: client.keys.update("key_1", default_output_cap=None),
        lambda: client.projects.create(name="p", default_output_cap=8000),
        lambda: client.projects.update("prj_1", default_output_cap=None),
    ):
        with pytest.raises(meadow.InternalServerError):
            call()
    bodies = [sent(r) for r in recorder.requests]
    assert bodies[0]["default_output_cap"] == 16000
    assert bodies[1] == {"default_output_cap": None}
    assert bodies[2]["default_output_cap"] == 8000
    assert bodies[3] == {"default_output_cap": None}


SENT_SECRET = "env-value-0000secret"
REGISTRY_PASSWORD = "registry-pw-0000secret"


def echoing_failure(**extra: Any) -> dict[str, Any]:
    """A failed sandbox whose provider echoed what the create sent."""
    return failed_sandbox(
        failure_reason=f"reason {SENT_SECRET}",
        attempts=[
            {
                "provider": "daytona",
                "outcome": "error",
                "detail": f"env DB={SENT_SECRET} pw={REGISTRY_PASSWORD} key={API_KEY}",
            }
        ],
        **extra,
    )


def shown(err: meadow.SandboxFailedError) -> str:
    return " ".join(
        [str(err), repr(err), json.dumps(err.attempts), str(err.code), str(err.sandbox_id), str(err.request_id)]
    )


def assert_redacted(err: meadow.SandboxFailedError) -> None:
    text = shown(err)
    for secret in (SENT_SECRET, REGISTRY_PASSWORD, API_KEY):
        assert secret not in text
    assert "[redacted]" in text


SECRET_FIELDS: dict[str, Any] = {
    "image": "ghcr.io/x/private:1",
    "env": {"DB": SENT_SECRET},
    "registry_auth": {"username": "me", "password": REGISTRY_PASSWORD},
}


def test_a_failed_create_redacts_what_the_create_sent() -> None:
    with pytest.raises(meadow.SandboxFailedError) as caught:
        client_for(Recorder(reply(202, echoing_failure()))).sandboxes.create(**SECRET_FIELDS, wait=True)
    assert_redacted(caught.value)


def test_a_failed_batch_redacts_what_the_create_sent() -> None:
    answer = batch(
        {"index": 0, "sandbox": echoing_failure()},
        {"index": 1, "sandbox": None, "error": {"type": "t", "code": "c", "message": f"saw {SENT_SECRET}"}},
    )
    with pytest.raises(meadow.SandboxFailedError) as caught:
        client_for(Recorder(reply(202, answer))).sandboxes.create_batch(count=2, **SECRET_FIELDS)
    assert_redacted(caught.value)
    only_error = batch(
        {"index": 0, "sandbox": None, "error": {"type": "t", "code": "c", "message": f"saw {SENT_SECRET}"}}
    )
    with pytest.raises(meadow.SandboxFailedError) as caught:
        client_for(Recorder(reply(202, only_error))).sandboxes.create_batch(count=1, **SECRET_FIELDS)
    assert SENT_SECRET not in shown(caught.value)


def test_wait_running_on_a_created_handle_redacts_what_the_create_sent(no_sleep: list[float]) -> None:
    creating = {**fixture("sandbox_running.json"), "status": "creating"}

    async def run() -> None:
        async with async_client_for(Recorder(reply(202, creating), reply(200, echoing_failure()))) as client:
            sandbox = await client.sandboxes.create(**SECRET_FIELDS)
            assert SENT_SECRET not in repr(vars(sandbox))
            await sandbox.wait_running(interval=0.01)

    with pytest.raises(meadow.SandboxFailedError) as caught:
        asyncio.run(run())
    assert_redacted(caught.value)


@pytest.mark.parametrize("provider", ["blaxel", "vercel", "e2b"])
def test_provider_keys_take_the_new_sandbox_provider_slugs(provider: str) -> None:
    key = {"provider": provider, "id": "pk_1", "name": "default", "position": 1, "created_at": "2026-01-01T00:00:00Z"}
    recorder = Recorder(reply(200, key))
    client_for(recorder).provider_keys.verify(provider)
    assert recorder.requests[0].url.path == f"/v1/provider-keys/{provider}/verify"
