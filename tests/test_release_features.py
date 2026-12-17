"""The features of the API since spec 95e1227: account features on a key,
the live desktop link, always-on machines, network usage and egress caps,
macOS reservations, spend codes and FeatureDisabledError."""

from __future__ import annotations

import asyncio
import json
from typing import Any

import pytest

import meadow
from meadow import types
from tests.conftest import API_KEY, Recorder, async_client_for, client_for, fixture, reply

MACHINE = "mch_0000000000000000000000a1"
T0 = "2026-01-01T00:00:00Z"
KEY = {
    "id": "key_0000000000000000000000k1",
    "project_id": "prj_0000000000000000000000p1",
    "created_at": T0,
    "account_id": "acc_0000000000000000000000a1",
    "features": {"machines-create": True, "provider-blaxel": False},
}


def sent(request: Any) -> Any:
    return json.loads(request.content) if request.content else None


def test_a_key_has_its_account_and_features() -> None:
    key = client_for(Recorder(reply(200, KEY))).keys.get_current()
    assert key.account_id == "acc_0000000000000000000000a1"
    assert isinstance(key.features, types.KeyFeatures)
    assert key.features["machines-create"] is True and key.features["provider-blaxel"] is False


def test_me_has_its_account_and_features() -> None:
    me = {**client_me(), "account_id": None, "features": {"session-replay": False}, "setup_needed": True}
    got = client_for(Recorder(reply(200, me))).me.get()
    assert got.account_id is None and got.features["session-replay"] is False  # type: ignore[union-attr]
    assert got.setup_needed is True


def client_me() -> dict[str, Any]:
    from tests.fake_meadow import spec_example

    return dict(spec_example("getMe"))


STREAM = {
    "object": "desktop_stream",
    "machine_id": MACHINE,
    "provider": "daytona",
    "kind": "vnc_websocket",
    "bearer": True,
    "url": None,
    "websocket_url": "wss://stream.example/tok0000",
    "expires_at": T0,
    "view_only": True,
}


def test_the_desktop_stream_link_on_the_resource_and_the_handle() -> None:
    recorder = Recorder(reply(200, STREAM), reply(200, {**STREAM, "kind": "brand_new_kind"}))
    client = client_for(recorder)
    link = client.machines.get_desktop_stream(MACHINE, ttl_seconds=120, view_only=True)
    assert link.kind == "vnc_websocket" and link.url is None and link.websocket_url.startswith("wss://")
    assert link.view_only is True and link.bearer is True
    assert "tok0000" not in repr(link)
    assert dict(recorder.requests[0].url.params) == {"ttl_seconds": "120", "view_only": "true"}
    assert recorder.requests[0].url.path == f"/v1/machines/{MACHINE}/desktop/stream"
    handle = meadow.Machine(client, types.Machine.from_dict(fixture("machine_running.json")))
    assert handle.get_desktop_stream().kind == "brand_new_kind"
    assert dict(recorder.requests[1].url.params) == {}


def test_the_async_desktop_stream_link() -> None:
    async def run() -> str:
        async with async_client_for(Recorder(reply(200, {**STREAM, "kind": "novnc_page", "url": "https://x"}))) as c:
            return str((await c.machines.get_desktop_stream(MACHINE)).kind)

    assert asyncio.run(run()) == "novnc_page"


def test_meadow_proxy_desktop_stream_redacts_ticket_in_repr_and_str() -> None:
    ticket = "mdw_test_00000000000000000000000000000000"
    proxy_stream = {
        **STREAM,
        "kind": "meadow_proxy",
        "url": f"https://stream.example/view#{ticket}",
        "websocket_url": "wss://stream.example/ws",
        "ticket": ticket,
    }
    link = client_for(Recorder(reply(200, proxy_stream))).machines.get_desktop_stream(MACHINE)
    assert link.kind == "meadow_proxy" and link.ticket == ticket
    assert ticket not in repr(link)
    assert ticket not in str(link)
    assert link.to_dict()["ticket"] == ticket


FEATURE_DISABLED = {
    "error": {
        "type": "forbidden",
        "code": "feature_disabled",
        "message": "the feature provider-blaxel is not turned on for this account",
        "details": {"feature": "provider-blaxel"},
    },
    "request_id": "req_000000000000000000000403",
}


def test_feature_disabled_is_a_typed_permission_error() -> None:
    with pytest.raises(meadow.FeatureDisabledError) as caught:
        client_for(Recorder(reply(403, FEATURE_DISABLED))).machines.create(provider={"only": ["blaxel"]})
    err = caught.value
    assert isinstance(err, meadow.PermissionDeniedError) and isinstance(err, meadow.APIStatusError)
    assert err.feature == "provider-blaxel" and err.code == "feature_disabled"
    assert err.request_id == "req_000000000000000000000403"
    assert "provider-blaxel" in str(err) and str(err).startswith("403 feature_disabled:")


def test_feature_disabled_without_details_has_no_feature() -> None:
    body = {"error": {"code": "feature_disabled", "message": "off"}}

    async def run() -> None:
        async with async_client_for(Recorder(reply(403, body))) as client:
            await client.machines.get_desktop_stream(MACHINE)

    with pytest.raises(meadow.FeatureDisabledError) as caught:
        asyncio.run(run())
    assert caught.value.feature is None


def test_another_403_stays_a_permission_error() -> None:
    body = {"error": {"code": "scope_missing", "message": "no"}}
    with pytest.raises(meadow.PermissionDeniedError) as caught:
        client_for(Recorder(reply(403, body))).keys.get_current()
    assert not isinstance(caught.value, meadow.FeatureDisabledError)


ALWAYS_ON = {
    **fixture("machine_running.json"),
    "status": "paused",
    "always_on": True,
    "status_reason": "idle",
    "always_on_window": {"charged_usd": 1.5, "held_usd": 2.0, "window_ends_at": T0, "renewals": 3},
    "idle_timeout_seconds": 3600,
    "network_usage": {
        "status": "measured",
        "egress_bytes": 2048,
        "ingress_bytes": 4096,
        "egress_cap": {"limit_gb": 1.0, "reached_at": T0, "action": "network_blocked"},
    },
    "cost": {"currency": "USD", "cost_status": "estimated", "egress_cost": 0.01},
}


def test_always_on_network_usage_and_timeouts_on_a_machine() -> None:
    recorder = Recorder(reply(202, ALWAYS_ON))
    machine = client_for(recorder).machines.create(capabilities=["always_on"], idle_timeout_seconds=0)
    assert sent(recorder.requests[0]) == {"capabilities": ["always_on"], "idle_timeout_seconds": 0}
    assert machine.always_on is True and machine.status_reason == "idle"
    assert machine.always_on_window.renewals == 3  # type: ignore[union-attr]
    assert machine.idle_timeout_seconds == 3600
    usage = machine.network_usage
    assert usage.egress_bytes == 2048 and usage.egress_cap.action == "network_blocked"  # type: ignore[union-attr]
    assert machine.cost.egress_cost == 0.01  # type: ignore[union-attr]
    running = client_for(Recorder(reply(200, {**fixture("machine_running.json"), "timeout_seconds": 900})))
    assert running.machines.get(MACHINE).timeout_seconds == 900


def test_new_machine_values_nobody_knows_parse() -> None:
    body = {
        **ALWAYS_ON,
        "status_reason": "solar_storm",
        "network_usage": {"status": "guessed", "egress_cap": {"limit_gb": 1, "reached_at": T0, "action": "teleported"}},
        "attempts": [{"provider": "newcloud", "outcome": "error", "spend_code": "new_spend_code"}],
    }
    machine = client_for(Recorder(reply(200, body))).machines.get(MACHINE)
    assert machine.status_reason == "solar_storm"
    assert machine.network_usage.status == "guessed"  # type: ignore[union-attr]
    assert machine.attempts[0].spend_code == "new_spend_code"  # type: ignore[index]


def test_a_macos_create_sends_the_reservation() -> None:
    recorder = Recorder(reply(202, fixture("machine_running.json")))
    client_for(recorder).machines.create(
        os="macos",
        reservation={"accept_minimum_charge": True},
        provider={"only": ["daytona"], "options": {"daytona": {"mac_model": "m4"}}},
    )
    assert sent(recorder.requests[0]) == {
        "os": "macos",
        "reservation": {"accept_minimum_charge": True},
        "provider": {"only": ["daytona"], "options": {"daytona": {"mac_model": "m4"}}},
    }


def test_a_failed_create_carries_the_spend_code() -> None:
    failed = {
        **fixture("machine_running.json"),
        "status": "failed",
        "failure_reason": "all_providers_failed",
        "attempts": [
            {
                "provider": "daytona",
                "outcome": "no_capacity",
                "spend_code": "key_spend_limit_exceeded",
                "detail": f"no free slot, key {API_KEY}",
            }
        ],
    }
    with pytest.raises(meadow.MachineFailedError) as caught:
        client_for(Recorder(reply(202, failed))).machines.create(os="macos", wait=True)
    err = caught.value
    assert err.spend_code == "key_spend_limit_exceeded"
    assert "all_providers_failed (key_spend_limit_exceeded)" in str(err)
    assert API_KEY not in str(err) + json.dumps(err.attempts)


def test_no_spend_code_is_none() -> None:
    failed = {**fixture("machine_running.json"), "status": "failed", "failure_reason": "timeout"}
    with pytest.raises(meadow.MachineFailedError) as caught:
        client_for(Recorder(reply(202, failed))).machines.create()
    assert caught.value.spend_code is None


def test_egress_and_always_on_caps_on_keys_and_projects(no_sleep: list[float]) -> None:
    recorder = Recorder(*[reply(500, {}) for _ in range(4)])
    client = client_for(recorder, max_retries=0)
    for call in (
        lambda: client.keys.create(project_id="prj_1", max_egress_gb=2.5),
        lambda: client.keys.update("key_1", max_egress_gb=None),
        lambda: client.projects.create(name="p", max_egress_gb=10, max_always_on_machines=2),
        lambda: client.projects.update("prj_1", max_egress_gb=None, max_always_on_machines=0),
    ):
        with pytest.raises(meadow.InternalServerError):
            call()
    bodies = [sent(r) for r in recorder.requests]
    assert bodies[0]["max_egress_gb"] == 2.5
    assert bodies[1] == {"max_egress_gb": None}
    assert (bodies[2]["max_egress_gb"], bodies[2]["max_always_on_machines"]) == (10, 2)
    assert bodies[3] == {"max_egress_gb": None, "max_always_on_machines": 0}


def test_providers_show_their_egress_price_and_new_slugs() -> None:
    egress = {
        "status": "listed",
        "usd_per_gib": 0.04,
        "free_allowance": None,
        "source": "x",
        "checked_on": "2026-12-01",
    }
    listed = {
        "providers": [
            {"id": "modal", "access": "direct", "egress": egress, "configurations": []},
            {
                "id": "primeintellect",
                "access": "unavailable",
                "egress": {**egress, "status": "brand_new"},
                "configurations": [],
            },
        ],
        "capabilities": [],
    }
    providers = client_for(Recorder(reply(200, listed))).providers.list().providers
    assert providers[0].egress.usd_per_gib == 0.04  # type: ignore[union-attr]
    assert providers[1].egress.status == "brand_new"  # type: ignore[union-attr]


@pytest.mark.parametrize(
    "provider",
    [
        "blaxel",
        "vercel",
        "instabox",
        "primeintellect",
        "boat",
        "boxd",
        "byoc",
        "digitalocean",
        "aws",
        "gcp",
        "runpod",
        "lambda",
        "beam",
    ],
)
def test_every_machine_provider_slug_is_known(provider: str) -> None:
    assert len(types.ProviderSlug) == 54
    assert provider in {slug.value for slug in types.ProviderSlug}
    assert "modalmodelapis" in {slug.value for slug in types.ProviderSlug}
    key = {"provider": provider, "id": "pk_1", "name": "default", "position": 1, "created_at": T0}
    client_for(Recorder(reply(200, key))).provider_keys.verify(provider)


def test_v040_machine_create_kwargs_and_handle_properties() -> None:
    queued = {
        **fixture("machine_running.json"),
        "status": "queued",
        "model_access_key_id": "key_0000000000000000000000m1",
        "environment_id": "env_0000000000000000000000e1",
        "no_env": False,
        "auto_extend_on_prompt": True,
        "private_owner_only": True,
        "owner_user_id": "usr_0000000000000000000000u1",
        "queue_expires_at": T0,
        "queue_reason": "capacity",
        "poll_after_seconds": 5,
    }
    running = fixture("machine_running.json")
    recorder = Recorder(reply(202, queued), reply(200, running))
    client = client_for(recorder)
    machine = client.machines.create(
        resources={"size": "s"},
        provider={"only": ["digitalocean"], "all_enabled": True},
        model_access={},
        ttl_seconds=1800,
        environment="default",
        no_env=False,
        auto_extend_on_prompt=True,
        queue_timeout_seconds=120,
        private_owner_only=True,
        allow_reserved_lease=False,
    )
    body = sent(recorder.requests[0])
    assert body["model_access"] == {}
    assert body["resources"] == {"size": "s"}
    assert body["provider"] == {"only": ["digitalocean"], "all_enabled": True}
    assert body["queue_timeout_seconds"] == 120
    assert body["ttl_seconds"] == 1800
    assert body["environment"] == "default"
    assert body["no_env"] is False
    assert body["auto_extend_on_prompt"] is True
    assert body["private_owner_only"] is True
    assert body["allow_reserved_lease"] is False

    assert machine.status == "queued"
    assert machine.model_access_key_id == "key_0000000000000000000000m1"
    assert machine.environment_id == "env_0000000000000000000000e1"
    assert machine.no_env is False
    assert machine.auto_extend_on_prompt is True
    assert machine.private_owner_only is True
    assert machine.owner_user_id == "usr_0000000000000000000000u1"
    assert machine.queue_reason == "capacity"
    assert machine.poll_after_seconds == 5

    ready = machine.wait_running(timeout=5.0, interval=0.01)
    assert ready.status == "running"


def test_v040_new_credential_models_redact_secrets_in_repr() -> None:
    secret = "mdw_test_00000000000000000000000000000000"
    ssh = types.MachineConnectionNativeSSH.from_dict(
        {"host": "ssh.example", "port": 22, "username": secret, "private_key": secret, "expires_at": T0}
    )
    relay = types.MachineConnectionRelay.from_dict(
        {
            "websocket_url": f"wss://relay.example/{secret}",
            "client_grant": secret,
            "guest_grant": secret,
            "grant_expires_at": T0,
        }
    )
    login = types.MachineAgentLogin.from_dict(
        {
            "object": "machine_agent_login",
            "id": "mal_1",
            "machine_id": MACHINE,
            "owner_user_id": "usr_1",
            "agent": "codex",
            "alias": "default",
            "mode": "device_code",
            "generation": 1,
            "state": "pending",
            "next_action": "open_browser",
            "channel_ticket": secret,
            "device_user_code": secret,
            "expires_at": T0,
            "created_at": T0,
            "updated_at": T0,
        }
    )
    pairing = types.BYOCPairingCreated.from_dict(
        {
            "object": "byoc_pairing",
            "id": "pair_1",
            "project_id": "prj_1",
            "node_name": "gpu-1",
            "device_code": secret,
            "user_code": secret,
            "key_fingerprint": "fp",
            "status": "pending",
            "expires_at": T0,
            "created_at": T0,
        }
    )
    for model in (ssh, relay, login, pairing):
        assert secret not in repr(model)
        assert secret not in str(model)


def test_usage_has_network_fields() -> None:
    fields = attrs_names(types.UsageMachineProvider)
    assert {"egress_bytes", "ingress_bytes", "egress_cost", "unknown_network_records"} <= fields


def test_passive_machine_status_on_resource_and_handle() -> None:
    snapshot = {
        "object": "machine_status",
        "id": MACHINE,
        "status": "running",
        "provider": "runpod",
        "created_at": T0,
        "updated_at": T0,
        "expires_at": T0,
        "stale_reconcile_notice": "stored control-plane state without live provider reconciliation",
    }
    recorder = Recorder(reply(200, snapshot), reply(200, snapshot))
    client = client_for(recorder)
    got = client.machines.status(MACHINE)
    assert isinstance(got, types.MachineStatusSnapshot)
    assert got.id == MACHINE and got.status == types.MachineStatus.RUNNING
    assert got.provider == "runpod" and "stored control-plane state" in got.stale_reconcile_notice
    assert recorder.requests[0].url.path == f"/v1/machines/{MACHINE}/status"

    handle = meadow.Machine(client, types.Machine.from_dict(fixture("machine_running.json")))
    via_handle = handle.get_status()
    assert via_handle.id == MACHINE and via_handle.provider == "runpod"
    assert recorder.requests[1].url.path == f"/v1/machines/{MACHINE}/status"


def test_async_passive_machine_status() -> None:
    snapshot = {
        "object": "machine_status",
        "id": MACHINE,
        "status": "queued",
        "provider": None,
        "created_at": T0,
        "updated_at": T0,
        "expires_at": None,
        "stale_reconcile_notice": "stored control-plane state without live provider reconciliation",
    }

    async def run() -> types.MachineStatusSnapshot:
        async with async_client_for(Recorder(reply(200, snapshot))) as client:
            return await client.machines.status(MACHINE)

    got = asyncio.run(run())
    assert got.status == types.MachineStatus.QUEUED and got.provider is None


def test_machine_metrics_includes_resource_pressure() -> None:
    body = {
        "object": "machine_metrics",
        "machine_id": MACHINE,
        "provider": "aws",
        "source": "guest",
        "sampled_at": T0,
        "cpu": {"count": 2.0, "used_percent": 42.0},
        "memory": {"used_bytes": 1825361100, "total_bytes": 2147483648},
        "disk": {"used_bytes": 6442450944, "total_bytes": 10737418240},
        "resource_pressure": {
            "level": "warning",
            "memory_pressure_pct": 85.0,
            "disk_pressure_pct": 60.0,
            "reasons": ["memory_high"],
            "advisory_only": True,
        },
    }
    metrics = client_for(Recorder(reply(200, body))).machines.metrics(MACHINE)
    assert metrics.resource_pressure is not None
    assert metrics.resource_pressure.level == types.MachineResourcePressureLevel.WARNING  # type: ignore[union-attr]
    assert metrics.resource_pressure.advisory_only is True  # type: ignore[union-attr]


def test_key_create_and_update_accept_tool_hold_spend_headers_and_zdr() -> None:
    recorder = Recorder(
        reply(201, {**KEY, "secret": "mdw_test_00000000000000000000000000000000"}),
        reply(200, KEY),
    )
    client = client_for(recorder)
    client.keys.create(
        project_id="prj_1",
        model_limit=10.0,
        machine_limit=20.0,
        limit_action="pause_machines",
        tool_hold="estimated",
        machine_scope="own",
        zdr=True,
        spend_headers=True,
        allowed_machine_providers=["aws", "gcp", "runpod"],
    )
    client.keys.update("key_1", tool_hold="strict", zdr=False, spend_headers=False)
    create_body = sent(recorder.requests[0])
    assert create_body["tool_hold"] == "estimated"
    assert create_body["machine_scope"] == "own"
    assert create_body["zdr"] is True
    assert create_body["spend_headers"] is True
    assert create_body["allowed_machine_providers"] == ["aws", "gcp", "runpod"]
    assert sent(recorder.requests[1]) == {"tool_hold": "strict", "zdr": False, "spend_headers": False}


def test_project_alert_preferences_and_cached_only_metrics() -> None:
    prefs_body = {
        "object": "project_alert_preferences",
        "project_id": "prj_1",
        "revision": "r1.c1",
        "updated_at": T0,
        "can_edit": True,
        "channels": {"email": True, "webhook": True},
        "destinations": {"email_ready": True, "webhook_configured": True, "budget_email_configured": False},
        "events": [
            {
                "event_type": "budget.threshold_crossed",
                "category": "budgets",
                "stage": "live",
                "label": "Budget threshold reached",
                "description": "Triggers when project spend crosses a configured alert threshold.",
                "defaults": {"email": True, "webhook": True},
                "email": True,
                "webhook": False,
                "email_state": "active",
                "webhook_state": "off",
            }
        ],
    }
    metrics_body = {
        "object": "machine_metrics",
        "machine_id": MACHINE,
        "provider": "e2b",
        "source": "control_plane",
        "sampled_at": T0,
        "cpu": {"count": 2.0, "used_percent": 15.0},
        "memory": {"used_bytes": 512000000, "total_bytes": 2147483648},
        "disk": {"used_bytes": 1073741824, "total_bytes": 10737418240},
    }
    recorder = Recorder(
        reply(200, prefs_body),
        reply(200, prefs_body),
        reply(200, metrics_body),
        reply(200, fixture("machine_running.json")),
        reply(200, metrics_body),
    )
    client = client_for(recorder)
    got = client.projects.get_alert_preferences("prj_1")
    assert got.revision == "r1.c1"
    assert got.events[0].webhook_state == types.AlertDeliveryState.ALERT_DELIVERY_STATE_OFF

    saved = client.projects.set_alert_preferences(
        "prj_1",
        revision="r1.c1",
        channels={"email": True, "webhook": True},
        overrides=[{"event_type": "budget.threshold_crossed", "email": True, "webhook": False}],
    )
    assert saved.project_id == "prj_1"
    assert recorder.requests[0].method == "GET"
    assert recorder.requests[0].url.path == "/v1/projects/prj_1/alert-preferences"
    assert recorder.requests[1].method == "PUT"
    assert sent(recorder.requests[1]) == {
        "revision": "r1.c1",
        "channels": {"email": True, "webhook": True},
        "overrides": [{"event_type": "budget.threshold_crossed", "email": True, "webhook": False}],
    }

    client.machines.metrics(MACHINE, cached_only=True)
    assert recorder.requests[2].url.params["cached_only"] == "true"

    machine = client.machines.get(MACHINE)
    machine.metrics(cached_only=True)
    assert recorder.requests[4].url.params["cached_only"] == "true"

    login_code = types.SubmitMachineAgentLoginCodeRequest(code="secret-auth-code")
    assert "secret-auth-code" not in repr(login_code)
    assert repr(login_code) == "SubmitMachineAgentLoginCodeRequest()"


def test_v0_4_3_budget_notification_channel_alert_unavailable_and_ci_redaction() -> None:
    budget_body = {
        "id": "bud_1",
        "object": "budget",
        "scope": "project",
        "project_id": "prj_1",
        "limit_usd": 100.0,
        "reset_interval": "monthly",
        "hard_limit": False,
        "alert_thresholds": [50, 75, 100],
        "notification_channel": {"type": "email", "recipients": ["ops@example.com"]},
        "spend_usd": 12.5,
        "remaining_usd": 87.5,
        "resets_at": T0,
        "unknown_cost_records": 0,
        "created_at": T0,
        "updated_at": T0,
    }
    cleared_budget = {**budget_body, "notification_channel": None}
    prefs_body = {
        "object": "project_alert_preferences",
        "project_id": "prj_1",
        "revision": "r1.c1",
        "updated_at": T0,
        "can_edit": True,
        "channels": {"email": True, "webhook": True},
        "destinations": {"email_ready": True, "webhook_configured": False, "budget_email_configured": True},
        "events": [
            {
                "event_type": "budget.threshold_crossed",
                "category": "budgets",
                "stage": "live",
                "label": "Budget threshold reached",
                "description": "Triggers when spend crosses a threshold.",
                "defaults": {"email": True, "webhook": True},
                "email": True,
                "webhook": True,
                "email_state": "unavailable",
                "webhook_state": "missing_destination",
                "unavailable_reason": "Email delivery is not configured on this deployment.",
            }
        ],
    }
    recorder = Recorder(
        reply(200, budget_body),
        reply(200, cleared_budget),
        reply(200, prefs_body),
    )
    client = client_for(recorder)

    updated = client.budgets.update_project_notification_channel(
        "prj_1",
        expected_updated_at=T0,
        notification_channel={"type": "email", "recipients": ["ops@example.com"]},
    )
    assert updated.id == "bud_1"
    assert recorder.requests[0].method == "PATCH"
    assert recorder.requests[0].url.path == "/v1/projects/prj_1/budget/notification-channel"
    assert sent(recorder.requests[0]) == {
        "expected_updated_at": "2026-01-01T00:00:00+00:00",
        "notification_channel": {"type": "email", "recipients": ["ops@example.com"]},
    }

    cleared = client.budgets.update_project_notification_channel(
        "prj_1",
        expected_updated_at=updated.updated_at,
        notification_channel=None,
    )
    assert cleared.notification_channel is None
    assert sent(recorder.requests[1]) == {
        "expected_updated_at": "2026-01-01T00:00:00+00:00",
        "notification_channel": None,
    }

    prefs = client.projects.get_alert_preferences("prj_1")
    assert prefs.events[0].email_state == types.AlertDeliveryState.ALERT_DELIVERY_STATE_UNAVAILABLE
    assert prefs.events[0].unavailable_reason == "Email delivery is not configured on this deployment."

    ci_req = types.CreateCIInstallationRequest(
        github_installation_id=100,
        github_repo_id=200,
        repo_full_name="acme/backend",
        github_user_token="ghu_secret_token",
        github_oauth_code="gho_secret_code",
    )
    assert "ghu_secret_token" not in repr(ci_req)
    assert "gho_secret_code" not in repr(ci_req)


def attrs_names(cls: type) -> set[str]:
    import attrs

    return {f.name for f in attrs.fields(cls)}
