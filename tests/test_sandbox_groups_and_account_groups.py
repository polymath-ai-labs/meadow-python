"""The calls added in the second round: the sandbox groups (code, desktop,
sidecars, mounts, logs, metrics), fork, recover, attach and the MCP token,
and the account groups (networks, egress and MCP secrets, E2B webhooks,
provider templates) with the new methods on older groups.

Each case runs on the sync and the async client against a fake server
that keeps what it received. Each answer is the spec's own example, or
one built from the operation's response schema, so a change in the API's
shape fails here."""

from __future__ import annotations

import asyncio
import datetime
import inspect
import io
import json
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any

import httpx2 as httpx
import pytest
import yaml

import meadow
from meadow import types
from meadow._generated.types import Unset
from tests.conftest import API_KEY, ROOT, Recorder, async_client_for, client_for, fixture, reply
from tests.test_coverage import WRAPPED

SANDBOX = "sbx_0000000000000000000000a1"
EXEC = "exec_0000000000000000000000e1"
BASE = f"/v1/sandboxes/{SANDBOX}"
T0 = "2026-01-01T00:00:00Z"
SPEC = yaml.safe_load((ROOT / "openapi.yaml").read_text(encoding="utf-8"))
SCHEMAS = SPEC["components"]["schemas"]
SSE = {"content-type": "text/event-stream"}


def operation(operation_id: str) -> dict[str, Any]:
    for item in SPEC["paths"].values():
        for op in item.values():
            if isinstance(op, dict) and op.get("operationId") == operation_id:
                return op
    raise KeyError(operation_id)


def resolve(node: dict[str, Any], kind: str = "schemas") -> dict[str, Any]:
    while "$ref" in node:
        node = SPEC["components"][kind][node["$ref"].split("/")[-1]]
    return node


def build(schema: dict[str, Any]) -> Any:
    """A value of ``schema``, with only its required fields: the first enum
    value, a made-up string or number, an empty list."""
    schema = resolve(schema)
    for key in ("oneOf", "anyOf"):
        if key in schema:
            options = [o for o in schema[key] if resolve(o).get("type") != "null"]
            return build(options[0])
    if "allOf" in schema:
        merged: dict[str, Any] = {}
        for part in schema["allOf"]:
            value = build(part)
            if isinstance(value, dict):
                merged.update(value)
        return merged
    kind = schema.get("type", "object")
    if isinstance(kind, list):
        kind = next(k for k in kind if k != "null")
    if "enum" in schema:
        return next(v for v in schema["enum"] if v is not None)
    if kind == "object":
        props = schema.get("properties", {})
        return {name: build(props[name]) for name in schema.get("required", [])}
    if kind == "array":
        return []
    if kind == "string":
        return T0 if schema.get("format") == "date-time" else "example"
    if kind == "integer":
        return max(1, schema.get("minimum", 1))
    if kind == "number":
        return 1.5
    if kind == "boolean":
        return False
    raise AssertionError(f"no value for {schema}")


def answer(operation_id: str) -> tuple[int, Any]:
    """The first success status of the operation and its answer: the spec's
    example when it has one, else one built from the schema."""
    for status, response in operation(operation_id)["responses"].items():
        if not status.startswith("2"):
            continue
        content = resolve(response, "responses").get("content") or {}
        media = content.get("application/json")
        if media is None:
            return int(status), (b"made-up bytes" if content else None)
        for example in (media.get("examples") or {}).values():
            return int(status), example["value"]
        return int(status), build(media["schema"])
    raise AssertionError(operation_id)


@dataclass
class Case:
    op: str
    call: Callable[[Any, Any], Any]
    method: str
    path: str
    params: dict[str, str] = field(default_factory=dict)
    body: Any = None
    content: bytes | None = None
    check: Callable[[Any], None] | None = None


def is_handle(result: Any) -> None:
    assert isinstance(result, meadow.Sandbox | meadow.AsyncSandbox)


CASES = [
    Case("attachExec", lambda c, s: s.attach_exec(EXEC, mode="read"), "GET", f"{BASE}/execs/{EXEC}/attach",
         {"mode": "read"}),
    Case("recoverSandbox", lambda c, s: c.sandboxes.recover(SANDBOX), "POST", f"{BASE}/recover", check=is_handle),
    Case("forkSandbox", lambda c, s: c.sandboxes.fork(SANDBOX, count=2, name="copy", labels={"team": "a"}),
         "POST", f"{BASE}/fork", {"wait": "false"}, body={"count": 2, "name": "copy", "labels": {"team": "a"}}),
    Case("runSandboxCode", lambda c, s: s.code.run("x = 41; x + 1", timeout_seconds=5), "POST", f"{BASE}/code",
         body={"language": "python", "code": "x = 41; x + 1", "timeout_seconds": 5}),
    Case("listSandboxCodeContexts", lambda c, s: s.code.list_contexts(), "GET", f"{BASE}/code/contexts"),
    Case("deleteSandboxCodeContext", lambda c, s: s.code.delete_context("ctx_1"), "DELETE",
         f"{BASE}/code/contexts/ctx_1"),
    Case("restartSandboxCodeContext", lambda c, s: s.code.restart_context("ctx_1"), "POST",
         f"{BASE}/code/contexts/ctx_1/restart"),
    Case("getDesktopInfo", lambda c, s: s.desktop.get_info(), "GET", f"{BASE}/desktop/info"),
    Case("listDesktopWindows", lambda c, s: s.desktop.list_windows(application="firefox"), "GET",
         f"{BASE}/desktop/windows", {"application": "firefox"}),
    Case("getDesktopA11yTree", lambda c, s: s.desktop.accessibility.get_tree(scope="all", max_depth=2), "GET",
         f"{BASE}/desktop/a11y/tree", {"scope": "all", "max_depth": "2"}),
    Case("findDesktopA11yNodes", lambda c, s: s.desktop.accessibility.find(role="push button", states=["enabled"]),
         "POST", f"{BASE}/desktop/a11y/find", body={"role": "push button", "states": ["enabled"]}),
    Case("runDesktopA11yAction", lambda c, s: s.desktop.accessibility.run_action("n1", "set_value", value="hi"),
         "POST", f"{BASE}/desktop/a11y/action", body={"id": "n1", "type": "set_value", "value": "hi"}),
    Case("createMCPToken", lambda c, s: s.create_mcp_token(), "POST", f"{BASE}/mcp/token"),
    Case("listDesktopRecordings", lambda c, s: s.desktop.recordings.list(), "GET", f"{BASE}/desktop/recordings"),
    Case("startDesktopRecording", lambda c, s: s.desktop.recordings.start(label="demo"), "POST",
         f"{BASE}/desktop/recordings", body={"label": "demo"}),
    Case("deleteDesktopRecording", lambda c, s: s.desktop.recordings.delete("rec_1"), "DELETE",
         f"{BASE}/desktop/recordings/rec_1"),
    Case("stopDesktopRecording", lambda c, s: s.desktop.recordings.stop("rec_1"), "POST",
         f"{BASE}/desktop/recordings/rec_1/stop"),
    Case("downloadDesktopRecording", lambda c, s: s.desktop.recordings.download("rec_1"), "GET",
         f"{BASE}/desktop/recordings/rec_1/download", check=lambda r: _equal(r, b"made-up bytes")),
    Case("getSandboxMetrics", lambda c, s: s.metrics.get(start=datetime.datetime(2026, 1, 1, tzinfo=datetime.UTC)),
         "GET", f"{BASE}/metrics", {"start": "2026-01-01T00:00:00+00:00"}),
    Case("getSandboxLogs", lambda c, s: s.logs.list(limit=5, stream="stderr", tail=True), "GET", f"{BASE}/logs",
         {"limit": "5", "stream": "stderr", "tail": "true"}),
    Case("reloadSandboxVolumes", lambda c, s: s.reload_volumes(), "POST", f"{BASE}/volumes/reload"),
    Case("mountSandboxSnapshot", lambda c, s: s.mounts.add("/mnt/data", snapshot_id="snap_1"), "POST",
         f"{BASE}/mounts", body={"path": "/mnt/data", "snapshot_id": "snap_1"}),
    Case("unmountSandboxSnapshot", lambda c, s: s.mounts.remove("/mnt/data"), "DELETE", f"{BASE}/mounts",
         {"path": "/mnt/data"}),
    Case("listSandboxSidecars", lambda c, s: s.sidecars.list(), "GET", f"{BASE}/sidecars"),
    Case("startSandboxSidecar", lambda c, s: s.sidecars.start("relay", "nginx:1", command=["nginx"]), "POST",
         f"{BASE}/sidecars", body={"name": "relay", "image": "nginx:1", "command": ["nginx"]}),
    Case("getSandboxSidecar", lambda c, s: s.sidecars.get("relay"), "GET", f"{BASE}/sidecars/relay"),
    Case("terminateSandboxSidecar", lambda c, s: s.sidecars.terminate("relay"), "DELETE", f"{BASE}/sidecars/relay"),
    Case("execInSandboxSidecar", lambda c, s: s.sidecars.exec("relay", ["ls", "-l"], workdir="/srv"), "POST",
         f"{BASE}/sidecars/relay/exec", body={"command": ["ls", "-l"], "workdir": "/srv"}),
    Case("downloadSandboxSidecarFile", lambda c, s: s.sidecars.read_file("relay", "/etc/hosts"), "GET",
         f"{BASE}/sidecars/relay/files", {"path": "/etc/hosts"}, check=lambda r: _equal(r, b"made-up bytes")),
    Case("uploadSandboxSidecarFile", lambda c, s: s.sidecars.write_file("relay", "/tmp/a", "hello"), "PUT",
         f"{BASE}/sidecars/relay/files", {"path": "/tmp/a"}, content=b"hello"),
    Case("forkVolume", lambda c, s: c.volumes.fork("vol_1", name="copy"), "POST", "/v1/volumes/vol_1/fork",
         body={"name": "copy"}),
    Case("getProviderAccountFacts", lambda c, s: c.providers.get_account("blaxel", region="us-pdx-1", end=T0),
         "GET", "/v1/providers/blaxel/account", {"region": "us-pdx-1", "end": T0}),
    Case("listProviderTemplates", lambda c, s: c.provider_templates.list("e2b", meadow_only=True), "GET",
         "/v1/providers/e2b/templates", {"meadow_only": "true"}),
    Case("cleanupProviderTemplates", lambda c, s: c.provider_templates.cleanup("e2b", keep_template_ids=["t1"]),
         "POST", "/v1/providers/e2b/templates/cleanup", body={"keep_template_ids": ["t1"]}),
    Case("listProviderTemplateTags", lambda c, s: c.provider_templates.list_tags("e2b", "meadow-a"), "GET",
         "/v1/providers/e2b/templates/tags", {"template": "meadow-a"}),
    Case("assignProviderTemplateTags", lambda c, s: c.provider_templates.assign_tags("e2b", "meadow-a:v1", ["prod"]),
         "POST", "/v1/providers/e2b/templates/tags", body={"target": "meadow-a:v1", "tags": ["prod"]}),
    Case("deleteProviderTemplateTags", lambda c, s: c.provider_templates.delete_tags("e2b", "meadow-a", ["prod"]),
         "DELETE", "/v1/providers/e2b/templates/tags", body={"template": "meadow-a", "tags": ["prod"]}),
    Case("getImageBuildLogs", lambda c, s: c.images.get_build_logs("img_1", "modal", limit=10), "GET",
         "/v1/images/img_1/builds/modal/logs", {"limit": "10"}),
    Case("createSandboxNetwork", lambda c, s: c.networks.create(name="mesh", provider="daytona"), "POST",
         "/v1/networks", body={"name": "mesh", "provider": "daytona"}),
    Case("listSandboxNetworks", lambda c, s: c.networks.list(), "GET", "/v1/networks"),
    Case("getSandboxNetwork", lambda c, s: c.networks.get("snet_1"), "GET", "/v1/networks/snet_1"),
    Case("deleteSandboxNetwork", lambda c, s: c.networks.delete("snet_1"), "DELETE", "/v1/networks/snet_1"),
    Case("listEgressSecrets", lambda c, s: c.egress_secrets.list(), "GET", "/v1/egress-secrets"),
    Case("putEgressSecret",
         lambda c, s: c.egress_secrets.set("github", "Bearer made-up", header="Authorization",
                                           hosts=["api.github.com"]),
         "PUT", "/v1/egress-secrets/github",
         body={"value": "Bearer made-up", "header": "Authorization", "hosts": ["api.github.com"]}),
    Case("deleteEgressSecret", lambda c, s: c.egress_secrets.delete("github"), "DELETE", "/v1/egress-secrets/github"),
    Case("listMCPSecrets", lambda c, s: c.mcp_secrets.list(), "GET", "/v1/mcp-secrets"),
    Case("putMCPSecret",
         lambda c, s: c.mcp_secrets.set("exa", "made-up-key", provider_key="default", server="exa", field="apiKey"),
         "PUT", "/v1/mcp-secrets/exa",
         body={"value": "made-up-key", "provider_key": "default", "server": "exa", "field": "apiKey"}),
    Case("deleteMCPSecret", lambda c, s: c.mcp_secrets.delete("exa"), "DELETE", "/v1/mcp-secrets/exa"),
    Case("listE2BWebhooks", lambda c, s: c.e2b_webhooks.list(), "GET", "/v1/webhooks/providers/e2b"),
    Case("createE2BWebhook", lambda c, s: c.e2b_webhooks.create(), "POST", "/v1/webhooks/providers/e2b"),
    Case("deleteE2BWebhook", lambda c, s: c.e2b_webhooks.delete("whk_1"), "DELETE", "/v1/webhooks/providers/e2b/whk_1"),
    Case("putProviderKeyZDR",
         lambda c, s: c.provider_keys.set_zdr("openai", "main", basis="contract", covers=["all"],
                                              terms_version="2026-12-04"),
         "PUT", "/v1/provider-keys/openai/keys/main/zdr",
         body={"basis": "contract", "covers": ["all"], "terms_version": "2026-12-04"}),
    Case("deleteProviderKeyZDR", lambda c, s: c.provider_keys.delete_zdr("openai", "main"), "DELETE",
         "/v1/provider-keys/openai/keys/main/zdr"),
]  # fmt: skip


def _equal(result: Any, expected: Any) -> None:
    assert result == expected


def _reply_for(case: Case) -> httpx.Response:
    status, body = answer(case.op)
    if case.op == "forkSandbox":
        sandbox = {**fixture("sandbox_running.json"), "id": "sbx_0000000000000000000000f1"}
        body = {**body, "data": [{"index": 0, "sandbox": sandbox}]}
    if case.op == "recoverSandbox":
        body = fixture("sandbox_running.json")
    return reply(status, body)


def _handle(client: Any) -> Any:
    handle_class = meadow.Sandbox if isinstance(client, meadow.Meadow) else meadow.AsyncSandbox
    return handle_class(client, types.Sandbox.from_dict({**fixture("sandbox_running.json"), "id": SANDBOX}))


def _run(case: Case, make: Callable[[Recorder], Any]) -> tuple[httpx.Request, Any]:
    recorder = Recorder(_reply_for(case))
    client = make(recorder)
    result = case.call(client, _handle(client))
    if inspect.isawaitable(result):

        async def wait() -> Any:
            return await result

        result = asyncio.run(wait())
    assert len(recorder.requests) == 1
    return recorder.requests[0], result


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
@pytest.mark.parametrize("case", CASES, ids=[case.op for case in CASES])
def test_each_call_sends_its_route_and_reads_its_answer(case: Case, make: Callable[[Recorder], Any]) -> None:
    request, result = _run(case, make)
    assert (request.method, request.url.path) == (case.method, case.path)
    assert dict(request.url.params) == case.params
    if case.body is not None:
        assert json.loads(request.content) == case.body
    elif case.content is not None:
        assert request.content == case.content
    elif case.method in ("GET", "DELETE"):
        assert request.content == b""
    assert request.headers["authorization"] == f"Bearer {API_KEY}"
    if case.check is not None:
        case.check(result)


def test_every_round_two_operation_has_a_case() -> None:
    """Each operation this file covers is in the coverage table, and each
    sandbox-group operation of that table has a case here."""
    ops = {case.op for case in CASES}
    assert ops <= set(WRAPPED)
    groups = ("sandbox.code.", "sandbox.desktop.", "sandbox.sidecars.", "sandbox.mounts.", "sandbox.logs.")
    for op, path in WRAPPED.items():
        if path.startswith(groups) or path.split(".")[0] in ("networks", "egress_secrets", "mcp_secrets"):
            assert op in ops, op


# Sandbox handles


def test_fork_returns_a_handle_for_each_fork_and_sends_an_idempotency_key() -> None:
    sandbox = {**fixture("sandbox_running.json"), "id": "sbx_0000000000000000000000f1"}
    body = {"object": "sandbox.fork", "source_sandbox_id": SANDBOX, "data": [
        {"index": 1, "sandbox": {**sandbox, "id": "sbx_0000000000000000000000f2"}},
        {"index": 0, "sandbox": sandbox},
    ], "vendor_copies_may_remain": []}  # fmt: skip
    recorder = Recorder(reply(202, body))
    forks = _handle(client_for(recorder)).fork(count=2, wait=True, wait_timeout_seconds=60)
    assert [f.id for f in forks] == ["sbx_0000000000000000000000f1", "sbx_0000000000000000000000f2"]
    assert all(isinstance(f, meadow.Sandbox) for f in forks)
    request = recorder.requests[0]
    assert dict(request.url.params) == {"wait": "true", "wait_timeout_seconds": "60"}
    assert request.headers["idempotency-key"]


def test_a_failed_fork_raises_and_names_the_forks_that_started() -> None:
    sandbox = {**fixture("sandbox_running.json"), "id": "sbx_0000000000000000000000f1"}
    body = {"object": "sandbox.fork", "source_sandbox_id": SANDBOX, "data": [
        {"index": 0, "sandbox": sandbox},
        {"index": 1, "error": {"code": "provider_error", "message": "no capacity"}},
    ], "vendor_copies_may_remain": []}  # fmt: skip
    with pytest.raises(meadow.SandboxFailedError) as caught:
        client_for(Recorder(reply(202, body))).sandboxes.fork(SANDBOX, count=2)
    assert caught.value.started_sandbox_ids == ["sbx_0000000000000000000000f1"]


def test_recover_on_the_handle_updates_its_data() -> None:
    recovered = {**fixture("sandbox_running.json"), "id": SANDBOX, "name": "recovered"}
    handle = _handle(client_for(Recorder(reply(200, recovered))))
    assert handle.recover() is handle
    assert handle.name == "recovered"


def test_ssh_access_sends_a_body_only_with_a_ttl() -> None:
    _, example = answer("createSshAccess")
    recorder = Recorder(reply(200, example), reply(200, example), reply(204))
    handle = _handle(client_for(recorder))
    handle.create_ssh_access()
    handle.create_ssh_access(ttl_seconds=600)
    handle.revoke_ssh_access()
    first, second, third = recorder.requests
    assert first.content == b""
    assert json.loads(second.content) == {"ttl_seconds": 600}
    assert (third.method, third.url.path) == ("DELETE", f"{BASE}/ssh")


def test_a_left_out_option_is_not_sent() -> None:
    """The generated code sends the spec's defaults for ``mode``, ``limit``,
    ``direction``, ``tail`` and ``meadow_only``; the server applies its own."""
    recorder = Recorder(
        reply(*answer("attachExec")),
        reply(*answer("getSandboxLogs")),
        reply(*answer("listProviderTemplates")),
        reply(*answer("getImageBuildLogs")),
    )
    client = client_for(recorder)
    handle = _handle(client)
    handle.attach_exec(EXEC)
    handle.logs.list()
    client.provider_templates.list("e2b")
    client.images.get_build_logs("img_1", "modal")
    assert [dict(r.url.params) for r in recorder.requests] == [{}, {}, {}, {}]


def test_sidecars_keep_what_the_sandbox_declared() -> None:
    declared = {"sidecars": [{"name": "relay", "image": "nginx:1"}], "proxy_traffic_via_sidecar": "relay"}
    data = types.Sandbox.from_dict({**fixture("sandbox_running.json"), "sidecars": declared})
    handle = meadow.Sandbox(client_for(Recorder()), data)
    assert handle.sidecars.declared.proxy_traffic_via_sidecar == "relay"
    assert repr(handle.sidecars) == f"Sidecars(sandbox_id={handle.id!r})"
    assert isinstance(client_for(Recorder()).sandboxes.sidecars(SANDBOX).declared, Unset)


def test_a_sidecar_command_as_a_string_is_refused_before_any_request() -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError, match="list of strings"):
        _handle(client_for(recorder)).sidecars.exec("relay", "ls -l")  # type: ignore[arg-type]
    assert recorder.requests == []


def test_the_groups_are_the_same_from_the_client_and_the_handle() -> None:
    client = client_for(Recorder())
    handle = _handle(client)
    for name in ("code", "desktop", "sidecars", "mounts", "logs", "metrics"):
        from_client = getattr(client.sandboxes, name)(SANDBOX)
        from_handle = getattr(handle, name)
        assert type(from_client) is type(from_handle)
        assert from_client.sandbox_id == from_handle.sandbox_id == SANDBOX


# Logs pages


def test_logs_pages_keep_their_filters_and_drop_tail() -> None:
    _, page = answer("getSandboxLogs")
    line = {"timestamp": T0, "message": "made-up line", "stream": "stdout", "level": None, "truncated": False}
    first = {**page, "data": [line], "has_more": True, "next_cursor": "cur_0000000000000001"}
    second = {**page, "data": [line], "has_more": False, "next_cursor": "cur_0000000000000002"}
    recorder = Recorder(reply(200, first), reply(200, second))
    lines = list(_handle(client_for(recorder)).logs.list(stream="stdout", tail=True, limit=1))
    assert len(lines) == 2
    assert dict(recorder.requests[1].url.params) == {"limit": "1", "stream": "stdout", "cursor": "cur_0000000000000001"}
    assert "made-up line" not in repr(lines[0])


# Code runs, streamed


CODE_STREAM = (
    b'event: stdout\ndata: {"text": "hi\\n"}\n\n'
    b'event: result\ndata: {"main": true, "text": "42"}\n\n'
    b'event: error\ndata: {"name": "ValueError", "value": "bad", "traceback": "tb"}\n\n'
    b": keepalive\n\n"
    b'event: done\ndata: {"duration_ms": 5}\n\n'
)


def test_run_stream_yields_the_code_events() -> None:
    recorder = Recorder(reply(200, CODE_STREAM, SSE))
    events = list(_handle(client_for(recorder)).code.run_stream("print('hi')", new_context=True))
    assert [e.event for e in events] == ["stdout", "result", "error", "done"]
    assert events[0].text == "hi\n"
    assert events[1].result.text == "42"
    assert events[2].error.name == "ValueError"
    assert events[3].result is None and events[3].error is None and events[3].text is None
    request = recorder.requests[0]
    assert request.headers["accept"] == "text/event-stream"
    assert json.loads(request.content) == {
        "language": "python",
        "code": "print('hi')",
        "new_context": True,
        "stream": True,
    }
    assert repr(events[0]) == "CodeRunEvent(event='stdout')"


def test_run_stream_works_on_the_async_client() -> None:
    recorder = Recorder(reply(200, CODE_STREAM, SSE))

    async def read() -> list[str]:
        handle = _handle(async_client_for(recorder))
        return [event.event async for event in handle.code.run_stream("print('hi')")]

    assert asyncio.run(read()) == ["stdout", "result", "error", "done"]


# Downloads


def test_a_recording_downloads_to_a_file_object() -> None:
    recorder = Recorder(reply(200, b"\x00\x01video"))
    out = io.BytesIO()
    written = _handle(client_for(recorder)).desktop.recordings.download_to("rec_1", out)
    assert (written, out.getvalue()) == (7, b"\x00\x01video")
    assert recorder.requests[0].headers["accept"] == "video/mp4"


def test_a_recording_larger_than_the_limit_is_refused() -> None:
    recorder = Recorder(reply(200, b"x" * 64))
    handle = meadow.Sandbox(client_for(recorder, max_download_bytes=8), _handle(client_for(Recorder())).data)
    with pytest.raises(meadow.ResponseTooLargeError):
        handle.desktop.recordings.download("rec_1")


# Secrets stay out of errors and reprs


def test_an_egress_secret_value_never_reaches_an_error() -> None:
    value = "Bearer made-up-secret-value"
    echoed = {"error": {"type": "invalid_request", "code": "invalid_parameter", "message": f"bad value {value}"}}
    with pytest.raises(meadow.BadRequestError) as caught:
        client_for(Recorder(reply(400, echoed))).egress_secrets.set("github", value, header="Authorization",
                                                                    hosts=["api.github.com"])  # fmt: skip
    assert value not in str(caught.value) and value not in repr(caught.value)


def test_an_mcp_secret_value_never_reaches_an_error() -> None:
    value = "made-up-mcp-secret"
    echoed = {"error": {"type": "invalid_request", "code": "invalid_parameter", "message": value}}
    with pytest.raises(meadow.BadRequestError) as caught:
        client_for(Recorder(reply(400, echoed))).mcp_secrets.set("exa", value, provider_key="default",
                                                                 server="exa", field="apiKey")  # fmt: skip
    assert value not in str(caught.value)


def test_reprs_hide_tickets_tokens_secrets_and_output() -> None:
    attach = types.ExecAttach.from_dict(answer("attachExec")[1])
    assert attach.ticket not in repr(attach)
    token = types.MCPGatewayToken.from_dict(answer("createMCPToken")[1])
    assert token.token not in repr(token) and token.url not in repr(token)
    created = types.ProviderWebhookCreated.from_dict(answer("createE2BWebhook")[1])
    assert created.secret not in repr(created)
    run = types.CodeRunResult.from_dict({
        "context_id": None, "stdout": "out-made-up", "stderr": "err-made-up", "truncated": False, "duration_ms": 1,
        "results": [{"main": True, "text": "result-made-up"}],
        "error": {"name": "E", "value": "value-made-up", "traceback": "tb-made-up"},
    })  # fmt: skip
    shown = repr(run)
    assert not any(s in shown for s in ("out-made-up", "err-made-up", "result-made-up", "value-made-up", "tb-made-up"))
    build_line = types.ImageBuildLogEntry.from_dict(
        {"timestamp": None, "message": "secret-made-up", "stream": None, "level": None, "step": None,
         "truncated": False}
    )  # fmt: skip
    assert "secret-made-up" not in repr(build_line)
    node = types.DesktopA11YNode.from_dict({
        "id": "n1", "name": "Password", "role": "text", "states": [],
        "bounds": {"x": 0, "y": 0, "width": 1, "height": 1}, "value": "hunter2-made-up",
    })  # fmt: skip
    assert "hunter2-made-up" not in repr(node)


def test_a_zdr_call_with_an_unknown_provider_sends_nothing() -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError):
        client_for(recorder).provider_keys.delete_zdr("not-a-provider", "main")
    assert recorder.requests == []


# Request fields for the new groups


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
def test_create_sends_the_network_secret_sidecar_and_mount_fields(make: Callable[[Recorder], Any]) -> None:
    recorder = Recorder(reply(202, fixture("sandbox_running.json")))
    client = make(recorder)
    result = client.sandboxes.create(
        image="python:3.12-slim",
        private_network_id="snet_1",
        egress_secrets=["github"],
        sidecars=[{"name": "relay", "image": "nginx:1"}],
        proxy_traffic_via_sidecar={"sidecar": "relay", "consent": "route_outbound_tcp_443_via:relay"},
        snapshot_mounts=[{"snapshot_id": "snap_1", "path": "/mnt/data"}],
    )
    if inspect.isawaitable(result):

        async def wait() -> Any:
            return await result

        result = asyncio.run(wait())
    body = json.loads(recorder.requests[0].content)
    assert body == {
        "image": "python:3.12-slim",
        "private_network_id": "snet_1",
        "egress_secrets": ["github"],
        "sidecars": [{"name": "relay", "image": "nginx:1"}],
        "proxy_traffic_via_sidecar": {"sidecar": "relay", "consent": "route_outbound_tcp_443_via:relay"},
        "snapshot_mounts": [{"snapshot_id": "snap_1", "path": "/mnt/data"}],
    }


def test_a_background_command_can_run_in_a_terminal_to_attach_to() -> None:
    started = {"id": EXEC, "sandbox_id": SANDBOX, "status": "running", "created_at": T0}
    recorder = Recorder(reply(202, started))
    _handle(client_for(recorder)).exec_background("bash", tty=True, cols=120, rows=40)
    body = json.loads(recorder.requests[0].content)
    assert (body["tty"], body["cols"], body["rows"], body["background"]) == (True, 120, 40, True)
