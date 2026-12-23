"""The machine calls added with the cut over to ``/v1/machines``, the
``networks`` and ``egress_secrets`` groups, and the split key limits.

Each call runs on the sync and the async client, through ``client.machines``
and through the ``Machine`` handle, and checks the request the fake server
received: the method, the path, the query and the JSON body."""

from __future__ import annotations

import datetime
import inspect
import json
from collections.abc import Callable
from functools import cache
from pathlib import Path
from typing import Any

import pytest
import yaml

import meadow
from meadow import types
from tests.conftest import Recorder, async_client_for, client_for, fixture, reply

SPEC = Path(__file__).resolve().parent.parent / "openapi.yaml"
MACHINE = "mch_0000000000000000000000a1"
NETWORK = "net_0000000000000000000000n1"
PROJECT = "prj_0000000000000000000000p1"
T0 = "2026-01-01T00:00:00Z"
ABSENT = object()


@cache
def example(path: str, method: str, status: str) -> Any:
    """The JSON example the spec gives for one answer of one operation."""
    spec = yaml.safe_load(SPEC.read_text(encoding="utf-8"))
    content = spec["paths"][path][method]["responses"][status]["content"]["application/json"]
    if "example" in content:
        return content["example"]
    return next(iter(content["examples"].values()))["value"]


def listed(*items: Any, **extra: Any) -> dict[str, Any]:
    return {"object": "list", "data": list(items), **extra}


MACHINE_BODY = fixture("machine_running.json")
LOG_PAGE = {
    "object": "list",
    "machine_id": MACHINE,
    "provider": "daytona",
    "data": [{"timestamp": T0, "message": "booted", "stream": "system", "level": None, "truncated": False}],
    "has_more": False,
    "next_cursor": "",
}
METRICS = {
    "object": "machine_metrics",
    "machine_id": MACHINE,
    "provider": "daytona",
    "source": "provider",
    "sampled_at": T0,
    "cpu": {"count": 2, "used_percent": 5.0},
    "memory": {"used_bytes": 1, "total_bytes": 2},
    "disk": {"used_bytes": 1, "total_bytes": 2},
}
NETWORK_BODY = {
    "object": "machine_network",
    "id": NETWORK,
    "project_id": PROJECT,
    "name": "mesh",
    "provider": "daytona",
    "provider_key_id": "pk_0000000000000000000000k1",
    "mesh_scope": "network",
    "members": [],
    "created_at": T0,
}
FORK = {
    "object": "list",
    "source_machine_id": MACHINE,
    "data": [
        {"index": 1, "machine": {**MACHINE_BODY, "id": "mch_00000000000000000000000b"}},
        {"index": 0, "machine": MACHINE_BODY},
    ],
    "vendor_copies_may_remain": [],
}
FILES = f"/v1/machines/{MACHINE}/files"


# (id, the method of client.machines, its arguments after machine_id, its
# keyword arguments, the HTTP method, the path, the query, the body or None,
# the answer's status and body, the result's type or None)
Case = tuple[str, str, tuple[Any, ...], dict[str, Any], str, str, dict[str, str], Any, int, Any, Any]
MACHINE_CASES: list[Case] = [
    ("revoke ssh", "revoke_ssh_access", (), {}, "DELETE", f"/v1/machines/{MACHINE}/ssh", {}, None, 204, None, None),
    (
        "publish port",
        "publish_port",
        (8080,),
        {"ttl_seconds": 600},
        "POST",
        f"/v1/machines/{MACHINE}/ports/8080",
        {},
        {"public": True, "ttl_seconds": 600, "cors_origins": ABSENT},
        200,
        example("/v1/machines/{machine_id}/ports/{port}", "post", "200"),
        types.PortAccess,
    ),
    (
        "unpublish port",
        "unpublish_port",
        (8080,),
        {},
        "DELETE",
        f"/v1/machines/{MACHINE}/ports/8080",
        {},
        None,
        204,
        None,
        None,
    ),
    (
        "recover",
        "recover",
        (),
        {},
        "POST",
        f"/v1/machines/{MACHINE}/recover",
        {},
        None,
        200,
        MACHINE_BODY,
        "machine",
    ),
    (
        "attach agent sign-in",
        "attach_agent_sign_in",
        (),
        {"agent": "claude-code", "sign_in": "work"},
        "POST",
        f"/v1/machines/{MACHINE}/agent-sign-ins",
        {},
        {"agent": "claude-code", "sign_in": "work", "replace": ABSENT},
        200,
        {**MACHINE_BODY, "agents": [{"agent": "claude-code", "sign_in": "work"}]},
        "machine",
    ),
    (
        "attach machine secret",
        "attach_machine_secret",
        ("github",),
        {},
        "POST",
        f"/v1/machines/{MACHINE}/machine-secrets",
        {},
        {"name": "github"},
        200,
        {**MACHINE_BODY, "machine_secrets": ["github"]},
        "machine",
    ),
    (
        "logs",
        "logs",
        (),
        {"stream": "stderr", "tail": True},
        "GET",
        f"/v1/machines/{MACHINE}/logs",
        {"stream": "stderr", "tail": "true"},
        None,
        200,
        LOG_PAGE,
        "page",
    ),
    (
        "metrics",
        "metrics",
        (),
        {"start": datetime.datetime(2026, 1, 1, tzinfo=datetime.UTC)},
        "GET",
        f"/v1/machines/{MACHINE}/metrics",
        {"start": "2026-01-01T00:00:00+00:00"},
        None,
        200,
        METRICS,
        types.MachineMetrics,
    ),
    (
        "reload volumes",
        "reload_volumes",
        (),
        {},
        "POST",
        f"/v1/machines/{MACHINE}/volumes/reload",
        {},
        None,
        204,
        None,
        None,
    ),
    (
        "run code",
        "run_code",
        ("print(1)",),
        {"new_context": True},
        "POST",
        f"/v1/machines/{MACHINE}/code",
        {},
        {"language": "python", "code": "print(1)", "new_context": True, "context_id": ABSENT, "stream": ABSENT},
        200,
        example("/v1/machines/{machine_id}/code", "post", "200"),
        types.CodeRunResult,
    ),
    (
        "desktop actions",
        "desktop_actions",
        ([{"type": "click", "x": 1, "y": 2}],),
        {"screenshot_after": True},
        "POST",
        f"/v1/machines/{MACHINE}/desktop/actions",
        {},
        {"actions": [{"type": "click", "x": 1, "y": 2}], "screenshot_after": True, "wait_ms": ABSENT},
        200,
        example("/v1/machines/{machine_id}/desktop/actions", "post", "200"),
        types.DesktopActionsResult,
    ),
    (
        "delete file",
        "delete_file",
        ("/tmp/a",),
        {},
        "DELETE",
        FILES,
        {"path": "/tmp/a", "recursive": ABSENT},
        None,
        204,
        None,
        None,
    ),
    (
        "list files",
        "list_files",
        ("/tmp",),
        {"limit": 5},
        "GET",
        f"{FILES}/list",
        {"path": "/tmp", "limit": "5", "cursor": ABSENT},
        None,
        200,
        {**example("/v1/machines/{machine_id}/files/list", "get", "200"), "has_more": False},
        "page",
    ),
    (
        "stat file",
        "stat_file",
        ("/tmp/a",),
        {},
        "GET",
        f"{FILES}/stat",
        {"path": "/tmp/a"},
        None,
        200,
        example("/v1/machines/{machine_id}/files/stat", "get", "200"),
        types.FileEntry,
    ),
    (
        "move file",
        "move_file",
        ("/tmp/a", "/tmp/b"),
        {},
        "POST",
        f"{FILES}/move",
        {"path": "/tmp/a", "to": "/tmp/b", "overwrite": ABSENT},
        None,
        204,
        None,
        None,
    ),
    (
        "make directory",
        "make_directory",
        ("/tmp/d",),
        {},
        "POST",
        f"{FILES}/mkdir",
        {"path": "/tmp/d"},
        None,
        204,
        None,
        None,
    ),
    (
        "chmod file",
        "chmod_file",
        ("/tmp/a", "755"),
        {},
        "POST",
        f"{FILES}/chmod",
        {"path": "/tmp/a", "mode": "755"},
        None,
        204,
        None,
        None,
    ),
    (
        "set file permissions",
        "set_file_permissions",
        ("/tmp/a",),
        {"owner": "root"},
        "POST",
        f"{FILES}/permissions",
        {},
        {"path": "/tmp/a", "owner": "root", "mode": ABSENT},
        204,
        None,
        None,
    ),
    (
        "create symlink",
        "create_symlink",
        ("/tmp/l", "/tmp/a"),
        {"overwrite": False},
        "POST",
        f"{FILES}/symlink",
        {},
        {"path": "/tmp/l", "target": "/tmp/a", "overwrite": False},
        204,
        None,
        None,
    ),
    (
        "copy file",
        "copy_file",
        ("/tmp/a", "/tmp/b"),
        {},
        "POST",
        f"{FILES}/copy",
        {},
        {"path": "/tmp/a", "to": "/tmp/b", "overwrite": ABSENT},
        204,
        None,
        None,
    ),
    (
        "search file contents",
        "search_file_contents",
        ("/tmp", "TODO"),
        {},
        "GET",
        f"{FILES}/search",
        {"path": "/tmp", "query": "TODO", "limit": ABSENT},
        None,
        200,
        example("/v1/machines/{machine_id}/files/search", "get", "200"),
        types.FileContentSearchResult,
    ),
    (
        "search files",
        "search_files",
        ("/tmp",),
        {"pattern": "*.py", "exclude_dirs": ["node_modules"]},
        "POST",
        f"{FILES}/search",
        {},
        {"path": "/tmp", "pattern": "*.py", "exclude_dirs": ["node_modules"], "fuzzy": ABSENT},
        200,
        listed({"path": "/tmp/a.py", "type": "file"}, has_more=False),
        types.FileSearchResult,
    ),
    (
        "find in files",
        "find_in_files",
        ("/tmp", "TODO"),
        {"context_lines": 0},
        "POST",
        f"{FILES}/find",
        {},
        {"path": "/tmp", "query": "TODO", "context_lines": 0, "limit": ABSENT},
        200,
        listed({"path": "/tmp/a.py", "line": 1, "text": "# TODO"}, has_more=False),
        types.FileFindResult,
    ),
    (
        "replace in files",
        "replace_in_files",
        (["/tmp/a.py"], "old", "new"),
        {},
        "POST",
        f"{FILES}/replace",
        {},
        {"files": ["/tmp/a.py"], "pattern": "old", "new_value": "new"},
        200,
        listed({"path": "/tmp/a.py", "success": True}),
        types.FileReplaceResult,
    ),
    (
        "write files",
        "write_files",
        ([{"path": "/tmp/a", "content": "hi"}],),
        {},
        "POST",
        f"{FILES}/bulk-write",
        {},
        {"files": [{"path": "/tmp/a", "content": "hi"}]},
        200,
        listed({"path": "/tmp/a", "bytes": 2}),
        types.FileBulkWriteResponse,
    ),
    (
        "read files",
        "read_files",
        (("/tmp/a", "/tmp/b"),),
        {},
        "POST",
        f"{FILES}/bulk-read",
        {},
        {"paths": ["/tmp/a", "/tmp/b"]},
        200,
        listed({"path": "/tmp/a", "content": "hi"}, {"path": "/tmp/b", "error": "not found"}),
        types.FileBulkReadResponse,
    ),
    (
        "sign file link",
        "sign_file_link",
        ("/tmp/a",),
        {"ttl_seconds": 60},
        "POST",
        f"{FILES}/sign",
        {},
        {"path": "/tmp/a", "operation": "read", "ttl_seconds": 60, "direct": ABSENT},
        201,
        example("/v1/machines/{machine_id}/files/sign", "post", "201"),
        types.FileLink,
    ),
    (
        "revoke file links",
        "revoke_file_links",
        (),
        {},
        "DELETE",
        f"{FILES}/sign",
        {},
        None,
        200,
        {"object": "file_link_revocation", "machine_id": MACHINE, "revoked": 2, "direct_links_revoked": False},
        types.FileLinkRevocation,
    ),
    (
        "fork",
        "fork",
        (),
        {"count": 2, "wait": True},
        "POST",
        f"/v1/machines/{MACHINE}/fork",
        {"wait": "true"},
        {"count": 2, "name": ABSENT, "labels": ABSENT},
        202,
        FORK,
        "fork",
    ),
]


async def _run(result: Any) -> Any:
    return await result if inspect.isawaitable(result) else result


def _check_values(sent: dict[str, Any], want: dict[str, Any], what: str) -> None:
    for name, value in want.items():
        if value is ABSENT:
            assert name not in sent, f"{what} {name} was sent: {sent}"
        else:
            assert sent.get(name) == value, f"{what} {name}: sent {sent.get(name)!r}, want {value!r}"


async def _list_all(page: Any) -> list[Any]:
    if hasattr(page, "__aiter__"):
        return [item async for item in page]
    return list(page)


@pytest.mark.parametrize("via", ["resource", "handle"])
@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
@pytest.mark.parametrize("case", MACHINE_CASES, ids=[case[0] for case in MACHINE_CASES])
async def test_a_machine_call_sends_what_the_spec_says(case: Case, make: Callable[..., Any], via: str) -> None:
    _, name, args, kwargs, method, path, query, body, status, answer, result_type = case
    replies = [reply(status, answer)]
    if via == "handle":
        replies.insert(0, reply(200, MACHINE_BODY))
    recorder = Recorder(*replies)
    client = make(recorder)
    if via == "handle":
        machine = await _run(client.machines.get(MACHINE))
        result = await _run(getattr(machine, name)(*args, **kwargs))
    else:
        result = await _run(getattr(client.machines, name)(MACHINE, *args, **kwargs))

    request = recorder.requests[-1]
    assert (request.method, request.url.path) == (method, path)
    _check_values(dict(request.url.params), query, "query")
    if body is None:
        assert request.content == b""
    else:
        _check_values(json.loads(request.content), body, "body")

    if result_type is None:
        assert result is None
    elif result_type == "machine":
        assert isinstance(result, meadow.Machine | meadow.AsyncMachine)
        assert result.id == MACHINE
        if via == "handle":
            assert result is machine
    elif result_type == "page":
        assert len(await _list_all(result)) == len(answer["data"])
    elif result_type == "fork":
        assert [m.id for m in result] == [MACHINE, "mch_00000000000000000000000b"]
        assert all(isinstance(m, meadow.Machine | meadow.AsyncMachine) for m in result)
    else:
        assert isinstance(result, result_type)
        assert result._request_id == "req_000000000000000000000001"


async def test_a_handle_that_attaches_an_agent_reads_the_new_agents() -> None:
    signed_in = {**MACHINE_BODY, "agents": [{"agent": "codex", "sign_in": "default"}]}
    recorder = Recorder(reply(200, MACHINE_BODY), reply(200, signed_in))
    machine = client_for(recorder).machines.get(MACHINE)
    assert machine.attach_agent_sign_in(agent="codex") is machine
    assert [a.agent for a in machine.agents] == ["codex"]


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_a_handle_that_attaches_a_machine_secret_reads_machine_secrets(make: Callable[..., Any]) -> None:
    attached = {**MACHINE_BODY, "machine_secrets": ["github"]}
    recorder = Recorder(reply(200, MACHINE_BODY), reply(200, attached))
    machine = await _run(make(recorder).machines.get(MACHINE))
    assert await _run(machine.attach_machine_secret("github")) is machine
    assert machine.machine_secrets == ["github"]


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_a_fork_with_a_failed_copy_raises_and_lists_the_started_one(make: Callable[..., Any]) -> None:
    failed = {**MACHINE_BODY, "id": "mch_00000000000000000000000c", "status": "failed", "failure_reason": "timeout"}
    batch = {**FORK, "data": [{"index": 0, "machine": MACHINE_BODY}, {"index": 1, "machine": failed}]}
    client = make(Recorder(reply(202, batch)))
    with pytest.raises(meadow.MachineFailedError) as caught:
        await _run(client.machines.fork(MACHINE, count=2))
    assert caught.value.started_machine_ids == [MACHINE]


async def test_logs_page_through_next_cursor() -> None:
    first = {**LOG_PAGE, "has_more": True, "next_cursor": "c2"}
    recorder = Recorder(reply(200, first), reply(200, LOG_PAGE))
    lines = list(client_for(recorder).machines.logs(MACHINE, level="error"))
    assert [line.message for line in lines] == ["booted", "booted"]
    second = recorder.requests[1].url.params
    assert (second["cursor"], second["level"]) == ("c2", "error")


@pytest.mark.parametrize("port", [0, 65536, True, "80"])
def test_a_bad_port_is_refused_before_any_request(port: Any) -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError, match="port must be an integer"):
        client_for(recorder).machines.publish_port(MACHINE, port)
    assert recorder.requests == []


def test_run_code_waits_for_its_own_timeout() -> None:
    recorder = Recorder(reply(200, example("/v1/machines/{machine_id}/code", "post", "200")))
    client_for(recorder, timeout=5).machines.run_code(MACHINE, "1", timeout_seconds=120)
    assert recorder.requests[0].extensions["timeout"]["read"] == pytest.approx(150)


# Create and update


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_create_sends_agents_network_and_egress_secrets(make: Callable[..., Any]) -> None:
    recorder = Recorder(reply(202, {**MACHINE_BODY, "machine_secrets": ["github"]}))
    machine = await _run(
        make(recorder).machines.create(
            image="alpine",
            agents=[{"agent": "codex"}, {"agent": "claude-code", "sign_in": "work"}],
            private_network_id=NETWORK,
            egress_secrets=["github"],
            machine_secrets=["github"],
        )
    )
    body = json.loads(recorder.requests[0].content)
    assert body["agents"] == [{"agent": "codex"}, {"agent": "claude-code", "sign_in": "work"}]
    assert (body["private_network_id"], body["egress_secrets"], body["machine_secrets"]) == (
        NETWORK,
        ["github"],
        ["github"],
    )
    assert machine.machine_secrets == ["github"]
    assert "agent" not in body


@pytest.mark.parametrize(
    ("kwargs", "want"),
    [
        ({"timeout_seconds": 7200}, {"timeout_seconds": 7200, "network": ABSENT, "idle_timeout_seconds": ABSENT}),
        ({"idle_timeout_seconds": 900}, {"idle_timeout_seconds": 900, "network": ABSENT, "timeout_seconds": ABSENT}),
        ({"idle_timeout_seconds": 0}, {"idle_timeout_seconds": 0, "network": ABSENT}),
        ({"idle_timeout_seconds": None}, {"idle_timeout_seconds": None, "network": ABSENT}),
        ({"network": None}, {"network": {}, "idle_timeout_seconds": ABSENT}),
        ({"labels": {}, "resources": {"cpu": 4}}, {"labels": {}, "resources": {"cpu": 4}, "network": ABSENT}),
        ({"extra_body": {"env": {"set": {"A": "1"}}}}, {"env": {"set": {"A": "1"}}, "network": ABSENT}),
    ],
    ids=[
        "lifetime only",
        "idle timeout set",
        "idle timeout zero",
        "idle timeout cleared",
        "open network",
        "labels cleared and resize",
        "extra body",
    ],
)
@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_update_sends_only_what_was_passed(
    make: Callable[..., Any], kwargs: dict[str, Any], want: dict[str, Any]
) -> None:
    updated_body = {
        **MACHINE_BODY,
        "idle_timeout_seconds": kwargs["idle_timeout_seconds"] if "idle_timeout_seconds" in kwargs else 300,
    }
    recorder = Recorder(reply(200, updated_body))
    machine = await _run(make(recorder).machines.update(MACHINE, **kwargs))
    _check_values(json.loads(recorder.requests[0].content), want, "body")
    if "idle_timeout_seconds" in kwargs:
        assert machine.idle_timeout_seconds == kwargs["idle_timeout_seconds"]


# Networks and egress secrets


GroupCase = tuple[str, Callable[[Any], Any], str, str, Any, int, Any, Any]
GROUP_CASES: list[GroupCase] = [
    (
        "create network",
        lambda c: c.networks.create(name="mesh", provider="modal", accept_provider_wide_mesh=True),
        "POST",
        "/v1/networks",
        {"name": "mesh", "provider": "modal", "accept_provider_wide_mesh": True, "provider_key_id": ABSENT},
        201,
        NETWORK_BODY,
        types.MachineNetwork,
    ),
    ("list networks", lambda c: c.networks.list(), "GET", "/v1/networks", None, 200, listed(NETWORK_BODY), "page"),
    (
        "get network",
        lambda c: c.networks.get(NETWORK),
        "GET",
        f"/v1/networks/{NETWORK}",
        None,
        200,
        NETWORK_BODY,
        types.MachineNetwork,
    ),
    (
        "delete network",
        lambda c: c.networks.delete(NETWORK),
        "DELETE",
        f"/v1/networks/{NETWORK}",
        None,
        204,
        None,
        None,
    ),
    (
        "list egress secrets",
        lambda c: c.egress_secrets.list(),
        "GET",
        "/v1/egress-secrets",
        None,
        200,
        example("/v1/egress-secrets", "get", "200"),
        "page",
    ),
    (
        "set egress secret",
        lambda c: c.egress_secrets.set(
            "github", value="ghp_000000000000", hosts=["api.github.com"], header="Authorization"
        ),
        "PUT",
        "/v1/egress-secrets/github",
        {"value": "ghp_000000000000", "hosts": ["api.github.com"], "header": "Authorization", "json_field": ABSENT},
        200,
        example("/v1/egress-secrets/{name}", "put", "200"),
        types.EgressSecret,
    ),
    (
        "delete egress secret",
        lambda c: c.egress_secrets.delete("github"),
        "DELETE",
        "/v1/egress-secrets/github",
        None,
        204,
        None,
        None,
    ),
    (
        "list machine secrets",
        lambda c: c.machine_secrets.list(),
        "GET",
        "/v1/machine-secrets",
        None,
        200,
        example("/v1/machine-secrets", "get", "200"),
        "page",
    ),
    (
        "set machine secret env",
        lambda c: c.machine_secrets.set(
            "github",
            value="mdw_test_00000000000000000000000000000000",
            kind="env",
            target="GH_TOKEN",
            keys_may_use=True,
        ),
        "PUT",
        "/v1/machine-secrets/github",
        {
            "value": "mdw_test_00000000000000000000000000000000",
            "kind": "env",
            "target": "GH_TOKEN",
            "keys_may_use": True,
        },
        200,
        example("/v1/machine-secrets/{name}", "put", "200"),
        types.MachineSecret,
    ),
    (
        "set machine secret file",
        lambda c: c.machine_secrets.set(
            "bk-config",
            value="mdw_test_00000000000000000000000000000000",
            kind="file",
            target=".config/bk.yaml",
        ),
        "PUT",
        "/v1/machine-secrets/bk-config",
        {
            "value": "mdw_test_00000000000000000000000000000000",
            "kind": "file",
            "target": ".config/bk.yaml",
            "keys_may_use": ABSENT,
        },
        200,
        example("/v1/machine-secrets/{name}", "put", "200"),
        types.MachineSecret,
    ),
    (
        "set machine secret keys_may_use false",
        lambda c: c.machine_secrets.set(
            "bk-config",
            value="mdw_test_00000000000000000000000000000000",
            kind="file",
            target=".config/bk.yaml",
            keys_may_use=False,
        ),
        "PUT",
        "/v1/machine-secrets/bk-config",
        {
            "value": "mdw_test_00000000000000000000000000000000",
            "kind": "file",
            "target": ".config/bk.yaml",
            "keys_may_use": False,
        },
        200,
        example("/v1/machine-secrets/{name}", "put", "200"),
        types.MachineSecret,
    ),
    (
        "delete machine secret",
        lambda c: c.machine_secrets.delete("github"),
        "DELETE",
        "/v1/machine-secrets/github",
        None,
        204,
        None,
        None,
    ),
    (
        "attach machine secret via group",
        lambda c: c.machine_secrets.attach(MACHINE, "github"),
        "POST",
        f"/v1/machines/{MACHINE}/machine-secrets",
        {"name": "github"},
        200,
        {**MACHINE_BODY, "machine_secrets": ["github"]},
        "machine",
    ),
]


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
@pytest.mark.parametrize("case", GROUP_CASES, ids=[case[0] for case in GROUP_CASES])
async def test_a_group_call_sends_what_the_spec_says(case: GroupCase, make: Callable[..., Any]) -> None:
    _, call, method, path, body, status, answer, result_type = case
    recorder = Recorder(reply(status, answer))
    result = await _run(call(make(recorder)))
    request = recorder.requests[0]
    assert (request.method, request.url.path) == (method, path)
    if body is None:
        assert request.content == b""
    else:
        _check_values(json.loads(request.content), body, "body")
    if result_type is None:
        assert result is None
    elif result_type == "page":
        assert len(await _list_all(result)) == len(answer["data"])
    elif result_type == "machine":
        assert isinstance(result, meadow.Machine | meadow.AsyncMachine)
        assert result.id == MACHINE
    else:
        assert isinstance(result, result_type)


def test_an_egress_secret_value_is_redacted_from_an_error() -> None:
    secret = "ghp_0000000000000000secret"
    echoed = {"error": {"type": "invalid_request", "code": "parameter_invalid", "message": f"bad value {secret}"}}
    recorder = Recorder(reply(400, echoed))
    with pytest.raises(meadow.BadRequestError) as caught:
        client_for(recorder).egress_secrets.set("github", value=secret, hosts=["api.github.com"], header="x")
    assert secret not in str(caught.value)


@pytest.mark.parametrize(
    "secret",
    ["mdw_test_00000000000000000000000000000000", "Zq81opaqueMachineSecret"],
    ids=["mdw pattern", "opaque value"],
)
def test_a_machine_secret_value_is_redacted_from_an_error(secret: str) -> None:
    echoed = {"error": {"type": "invalid_request", "code": "parameter_invalid", "message": f"bad value {secret}"}}
    recorder = Recorder(reply(400, echoed))
    with pytest.raises(meadow.BadRequestError) as caught:
        client_for(recorder).machine_secrets.set("github", value=secret, kind="env", target="GH_TOKEN")
    assert secret not in str(caught.value)


def test_attach_machine_secret_is_not_retried_after_a_5xx(no_sleep: list[float]) -> None:
    recorder = Recorder(reply(502, {"error": {"type": "internal", "code": "x", "message": "x"}}))
    with pytest.raises(meadow.InternalServerError):
        client_for(recorder).machine_secrets.attach(MACHINE, "github")
    assert len(recorder.requests) == 1


@pytest.mark.parametrize(
    "call",
    [
        lambda c: c.machine_secrets.set(
            "../bad", value="mdw_test_00000000000000000000000000000000", kind="env", target="GH_TOKEN"
        ),
        lambda c: c.machine_secrets.delete("a/b"),
        lambda c: c.machine_secrets.attach("../bad", "github"),
    ],
    ids=["set bad name", "delete bad name", "attach bad machine id"],
)
def test_machine_secrets_refuses_bad_path_ids_before_network(call: Callable[[Any], Any]) -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError, match="invalid id"):
        call(client_for(recorder))
    assert recorder.requests == []


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_create_batch_and_preview_route_send_machine_secrets(make: Callable[..., Any]) -> None:
    batch_body = {"object": "list", "data": [{"index": 0, "machine": {**MACHINE_BODY, "machine_secrets": ["github"]}}]}
    recorder = Recorder(
        reply(202, batch_body),
        reply(200, example("/v1/machines/route", "post", "200")),
        reply(202, MACHINE_BODY),
    )
    client = make(recorder)
    copies = await _run(client.machines.create_batch(count=1, image="alpine", machine_secrets=["github"]))
    assert copies[0].machine_secrets == ["github"]
    await _run(client.machines.preview_route(image="alpine", machine_secrets=["github"]))
    await _run(client.machines.create(image="alpine", machine_secrets=[]))
    assert json.loads(recorder.requests[0].content)["machine_secrets"] == ["github"]
    assert json.loads(recorder.requests[1].content)["machine_secrets"] == ["github"]
    assert "machine_secrets" not in json.loads(recorder.requests[2].content)


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_keys_support_machine_secrets_scope(make: Callable[..., Any]) -> None:
    fake_secret = "mdw_test_00000000000000000000000000000000"
    created_body = {
        "id": "key_0000000000000000000000k1",
        "project_id": PROJECT,
        "created_at": T0,
        "scopes": ["machines", "machine_secrets"],
        "secret": fake_secret,
    }
    recorder = Recorder(reply(201, created_body))
    created = await _run(
        make(recorder).keys.create(project_id=PROJECT, name="worker", scopes=["machines", "machine_secrets"])
    )
    assert json.loads(recorder.requests[0].content)["scopes"] == ["machines", "machine_secrets"]
    assert types.KeyScope.MACHINE_SECRETS == "machine_secrets"
    assert types.KeyScope.MACHINE_SECRETS in created.scopes
    assert fake_secret not in repr(created) and fake_secret not in str(created)


# Split key limits


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_keys_send_model_and_machine_limits(make: Callable[..., Any]) -> None:
    key = {"id": "key_0000000000000000000000k1", "project_id": PROJECT, "created_at": T0}
    recorder = Recorder(
        reply(201, {**key, "secret": "mdw_00000000", "model_limit": 5, "machine_limit": 20}),
        reply(200, key),
    )
    client = make(recorder)
    created = await _run(client.keys.create(project_id=PROJECT, limit=25, model_limit=5, machine_limit=20))
    await _run(client.keys.update(key["id"], model_limit=None))
    first, second = (json.loads(r.content) for r in recorder.requests)
    assert (first["limit"], first["model_limit"], first["machine_limit"]) == (25, 5, 20)
    assert second == {"model_limit": None}
    assert (created.model_limit, created.machine_limit) == (5, 20)


def test_no_sandbox_name_is_left_in_the_package() -> None:
    names = set(dir(meadow)) | {name for name in dir(meadow.Meadow(api_key="mdw_x")) if not name.startswith("_")}
    assert sorted(name for name in names if "sandbox" in name.lower()) == []


def test_a_signed_file_link_and_an_egress_secret_value_stay_out_of_repr() -> None:
    link = types.FileLink.from_dict(
        {**example("/v1/machines/{machine_id}/files/sign", "post", "201"), "ticket": "tkt_0000secret"}
    )
    assert link.url not in repr(link) and "tkt_0000secret" not in repr(link)
    put = types.EgressSecretPut.from_dict({"value": "ghp_0000secret", "hosts": ["api.github.com"]})
    assert "ghp_0000secret" not in repr(put) and put.to_dict()["value"] == "ghp_0000secret"


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_relative_extension_is_sent_once(make: Callable[..., Any]) -> None:
    recorder = Recorder(reply(503), reply(200, MACHINE_BODY))
    with pytest.raises(meadow.InternalServerError):
        await _run(make(recorder).machines.update(MACHINE, extend_by_seconds=600))
    assert len(recorder.requests) == 1
    assert json.loads(recorder.requests[0].content) == {"extend_by_seconds": 600}


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_inbox_delivery_and_ack(make: Callable[..., Any]) -> None:
    metadata = dict(
        object="machine_inbox_message",
        id="msg_0001",
        machine_id=MACHINE,
        project_id=PROJECT,
        sender="worker",
        status="pending",
        created_at=T0,
        expires_at=T0,
    )
    message = dict(metadata, body={"task": "compile"})
    recorder = Recorder(reply(201, message), reply(200, listed(message)), reply(200, dict(metadata, status="acked")))
    machines = make(recorder).machines
    sent = await _run(machines.send_inbox_message(MACHINE, body=message["body"], idempotency_key="first"))
    page = await _run(machines.list_inbox_messages(MACHINE, include_acked=True))
    assert page.data == [sent]
    assert "compile" not in repr(sent)
    ack = await _run(machines.ack_inbox_message(MACHINE, sent.id))
    assert ack.status == "acked"
    send, read, confirm = recorder.requests
    assert send.headers["Idempotency-Key"] == "first"
    assert json.loads(send.content) == {"body": message["body"]}
    assert read.url.params["include_acked"] == "true"
    assert confirm.url.path == f"/v1/machines/{MACHINE}/inbox/msg_0001/ack"


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_project_channel_messages(make: Callable[..., Any]) -> None:
    channel = dict(object="bus_channel", id="ch_0001", project_id=PROJECT, name="build", created_at=T0)
    message = dict(
        object="bus_message",
        id="msg_0001",
        project_id=PROJECT,
        channel="build",
        channel_id="ch_0001",
        sender="worker",
        mentions=[],
        body="done",
        delivered_machine_ids=[],
        created_at=T0,
        expires_at=T0,
    )
    recorder = Recorder(
        reply(201, channel), reply(200, listed(channel)), reply(201, message), reply(200, listed(message))
    )
    bus = make(recorder).bus
    created = await _run(bus.create_channel(name="build"))
    assert (await _run(bus.list_channels())).data == [created]
    posted = await _run(bus.post_message(created.name, body="done", ttl_seconds=300))
    assert (await _run(bus.list_messages(created.name))).data == [posted]
    post = recorder.requests[2]
    assert post.url.path == "/v1/bus/channels/build/messages"
    assert json.loads(post.content) == {"body": "done", "ttl_seconds": 300}
    assert post.headers["Idempotency-Key"]
    assert "done" not in repr(posted)


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_machine_sign_in_pool(make: Callable[..., Any]) -> None:
    agent = "claude-code"
    verification = dict(
        id="cred_0001", agent=agent, name="work", status="valid", checked_at=T0, rate_limited_until=None, detail=""
    )
    rotation = dict(
        object="agent_sign_in_rotation",
        machine_id=MACHINE,
        agent=agent,
        outcome="switched",
        sign_in="work",
        generation=2,
        next_report_seq=1,
        review_hold=False,
        restart_required=False,
    )
    recorder = Recorder(
        reply(200, verification), reply(200, MACHINE_BODY), reply(200, rotation), reply(200, MACHINE_BODY)
    )
    client = make(recorder)
    checked = await _run(client.agent_credentials.verify("cred_0001", model="test"))
    assert checked.status == "valid"
    await _run(client.machines.attach_agent_sign_in(MACHINE, agent=agent, pool={"all_owned": True}))
    switched = await _run(
        client.machines.rotate_agent_sign_in(MACHINE, agent=agent, expected_generation=1, reason="manual")
    )
    assert switched.generation == 2
    await _run(client.machines.detach_agent_sign_in(MACHINE, agent))
    verify, attach, rotate, detach = recorder.requests
    assert verify.url.path == "/v1/agent-credentials/cred_0001/verify"
    assert json.loads(verify.content) == {"model": "test"}
    assert json.loads(attach.content)["pool"] == {"all_owned": True}
    assert json.loads(rotate.content)["expected_generation"] == 1
    assert detach.method == "DELETE"
    assert detach.url.path == f"/v1/machines/{MACHINE}/agent-sign-ins/{agent}"


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_delete_bus_channel(make: Callable[..., Any]) -> None:
    recorder = Recorder(reply(204, b""))
    client = make(recorder)
    assert await _run(client.bus.delete_channel("build")) is None
    req = recorder.requests[0]
    assert req.method == "DELETE"
    assert req.url.path == "/v1/bus/channels/build"


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_rename_agent_credential(make: Callable[..., Any]) -> None:
    renamed = dict(
        id="cred_0001",
        agent="claude-code",
        name="work-claude",
        last4="1234",
        last_used_at=None,
        created_by_user_id="usr_0001",
        created_at=T0,
        updated_at=T0,
    )
    recorder = Recorder(reply(200, renamed))
    client = make(recorder)
    out = await _run(
        client.agent_credentials.rename(
            "claude-code",
            "old-claude",
            new_name="work-claude",
            expected_updated_at=T0,
        )
    )
    assert out.name == "work-claude"
    req = recorder.requests[0]
    assert req.method == "PATCH"
    assert req.url.path == "/v1/agent-credentials/claude-code/old-claude"
    body = json.loads(req.content)
    assert body["name"] == "work-claude"
    assert body["expected_updated_at"].startswith("2026-01-01T00:00:00")


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_agent_profiles_crud(make: Callable[..., Any]) -> None:
    profile = dict(
        id="apf_0001",
        name="dev",
        is_default=True,
        harnesses={
            "claude-code": {"auth_mode": "subscription", "sign_in": "work"},
            "codex": {"auth_mode": "project_relay", "default_model": "gpt-5.4"},
        },
        created_by_user_id="usr_0001",
        created_at=T0,
        updated_at=T0,
    )
    updated = {**profile, "name": "dev-main", "is_default": False}
    recorder = Recorder(
        reply(201, profile),
        reply(200, listed(profile, has_more=False)),
        reply(200, profile),
        reply(200, updated),
        reply(204, b""),
    )
    profiles = make(recorder).agent_profiles
    created = await _run(
        profiles.create(
            name="dev",
            is_default=True,
            harnesses={
                "claude-code": {"auth_mode": "subscription", "sign_in": "work"},
                "codex": {"auth_mode": "project_relay", "default_model": "gpt-5.4"},
            },
        )
    )
    assert created.id == "apf_0001"
    assert (await _run(profiles.list())).data == [created]
    assert (await _run(profiles.get("dev"))).name == "dev"
    patched = await _run(profiles.update("dev", name="dev-main", is_default=False, expected_updated_at=T0))
    assert patched.name == "dev-main"
    assert await _run(profiles.delete("dev-main")) is None

    r_create, r_list, r_get, r_patch, r_delete = recorder.requests
    assert (r_create.method, r_create.url.path) == ("POST", "/v1/agent-profiles")
    assert json.loads(r_create.content)["is_default"] is True
    assert (r_list.method, r_list.url.path) == ("GET", "/v1/agent-profiles")
    assert (r_get.method, r_get.url.path) == ("GET", "/v1/agent-profiles/dev")
    assert (r_patch.method, r_patch.url.path) == ("PATCH", "/v1/agent-profiles/dev")
    assert json.loads(r_patch.content)["name"] == "dev-main"
    assert (r_delete.method, r_delete.url.path) == ("DELETE", "/v1/agent-profiles/dev-main")


def test_agent_profile_create_is_not_retried_after_5xx(no_sleep: list[float]) -> None:
    recorder = Recorder(reply(502, {"error": {"type": "internal", "code": "x", "message": "x"}}))
    with pytest.raises(meadow.InternalServerError):
        client_for(recorder).agent_profiles.create(
            name="dev",
            harnesses={"claude-code": {"auth_mode": "project_relay"}},
        )
    assert len(recorder.requests) == 1


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_user_api_keys_lifecycle(make: Callable[..., Any]) -> None:
    default_key = dict(
        id="uak_0001",
        provider="anthropic",
        name="default",
        last4="9999",
        created_by_user_id="usr_0001",
        created_at=T0,
        updated_at=T0,
    )
    named_key = {**default_key, "id": "uak_0002", "provider": "vertex", "name": "prod", "last4": ""}
    recorder = Recorder(
        reply(200, default_key),
        reply(200, named_key),
        reply(200, listed(default_key, named_key, has_more=False)),
        reply(204, b""),
        reply(204, b""),
    )
    keys = make(recorder).user_api_keys
    saved = await _run(keys.put("anthropic", "mdw_test_00000000000000000000000000000000", create_only=True))
    assert saved.name == "default"
    named = await _run(
        keys.put(
            "vertex",
            {"project_id": "demo", "region": "us-central1"},
            name="prod",
            expected_updated_at=T0,
        )
    )
    assert named.name == "prod"
    assert len((await _run(keys.list())).data) == 2
    assert await _run(keys.delete("anthropic")) is None
    assert await _run(keys.delete("vertex", name="prod")) is None

    r_put, r_put_named, r_list, r_del, r_del_named = recorder.requests
    assert (r_put.method, r_put.url.path) == ("PUT", "/v1/user-api-keys/anthropic")
    assert json.loads(r_put.content)["create_only"] is True
    assert (r_put_named.method, r_put_named.url.path) == ("PUT", "/v1/user-api-keys/vertex/prod")
    assert json.loads(r_put_named.content)["credentials"] == {"project_id": "demo", "region": "us-central1"}
    assert (r_list.method, r_list.url.path) == ("GET", "/v1/user-api-keys")
    assert (r_del.method, r_del.url.path) == ("DELETE", "/v1/user-api-keys/anthropic")
    assert (r_del_named.method, r_del_named.url.path) == ("DELETE", "/v1/user-api-keys/vertex/prod")


def test_user_api_keys_rejects_unknown_provider_before_network() -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError):
        client_for(recorder).user_api_keys.put("not-a-provider", "mdw_test_0000000000000000")
    assert recorder.requests == []


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_machines_list_active_only_and_profile_create_and_keys_project_id(make: Callable[..., Any]) -> None:
    page1 = {"object": "list", "has_more": True, "next_cursor": "cur_1", "data": [MACHINE_BODY]}
    page2 = {"object": "list", "has_more": False, "data": []}
    key_item = {
        "id": "key_0000000000000000000000k1",
        "project_id": PROJECT,
        "name": "ci",
        "prefix": "mdw_test",
        "scopes": ["machines"],
        "created_at": T0,
    }
    key_page1 = {"object": "list", "has_more": True, "next_cursor": "kcur_1", "data": [key_item]}
    key_page2 = {"object": "list", "has_more": False, "data": []}
    batch_body = {"object": "list", "data": [{"index": 0, "machine": MACHINE_BODY}]}
    route_body = example("/v1/machines/route", "post", "200")
    recorder = Recorder(
        reply(200, page1),
        reply(200, page2),
        reply(200, key_page1),
        reply(200, key_page2),
        reply(202, MACHINE_BODY),
        reply(202, batch_body),
        reply(200, route_body),
    )
    client = make(recorder)
    m_page = await _run(client.machines.list(active_only=True))
    await _run(m_page.get_next_page())
    k_page = await _run(client.keys.list(project_id=PROJECT))
    await _run(k_page.get_next_page())
    await _run(client.machines.create(image="alpine", profile="dev"))
    await _run(client.machines.create_batch(count=1, image="alpine", profile="dev"))
    await _run(client.machines.preview_route(image="alpine", profile="dev"))

    m1, m2, k1, k2, r_create, r_batch, r_route = recorder.requests
    assert m1.url.params["active_only"] == "true"
    assert m2.url.params["active_only"] == "true" and m2.url.params["cursor"] == "cur_1"
    assert k1.url.params["project_id"] == PROJECT
    assert k2.url.params["project_id"] == PROJECT and k2.url.params["cursor"] == "kcur_1"
    assert json.loads(r_create.content)["profile"] == "dev"
    assert json.loads(r_batch.content)["profile"] == "dev"
    assert json.loads(r_route.content)["profile"] == "dev"
