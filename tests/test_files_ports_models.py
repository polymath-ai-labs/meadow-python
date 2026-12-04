"""The ``files`` and ``ports`` groups of a sandbox, the ``models`` group,
and ``providers.list``. Each answer is the spec's own example where the
spec has one, so a change in the API's shape fails here."""

from __future__ import annotations

import asyncio
import base64
import io
import json
from typing import Any

import httpx2 as httpx
import pytest
import yaml

import meadow
from meadow import types
from tests.conftest import ROOT, Recorder, async_client_for, client_for, fixture, reply

SANDBOX = "sbx_0000000000000000000000a1"
SSE = {"content-type": "text/event-stream"}
SPEC = yaml.safe_load((ROOT / "openapi.yaml").read_text(encoding="utf-8"))


# Answers built from the schema, for operations whose spec has no example.
SCHEMA_BUILT = {
    "searchFiles": {"object": "list", "data": [{"path": "/tmp/project/a.py", "type": "file"}], "has_more": False},
    "bulkWriteFiles": {"object": "list", "data": [{"path": "/tmp/a.txt", "bytes": 5}]},
    "bulkReadFiles": {"object": "list", "data": [{"path": "/tmp/a.txt", "content": "hello"}]},
    "findInFiles": {"object": "list", "data": [], "has_more": False},
    "replaceInFiles": {"object": "list", "data": []},
    "revokeFileLinks": {
        "object": "file_link_revocation",
        "sandbox_id": SANDBOX,
        "revoked": 2,
        "direct_links_revoked": False,
    },
    "listExecPorts": {
        "object": "exec.ports",
        "exec_id": "exec_0000000000000000000000a1",
        "pid": 40,
        "ports": [{"port": 3000}],
    },
    "getModel": {"id": "claude-haiku-4-5-20251001", "object": "model", "providers": []},
    "listGeminiModels": {
        "models": [
            {
                "name": "models/gemini-2.5-flash",
                "baseModelId": "gemini-2.5-flash",
                "displayName": "Gemini 2.5 Flash",
                "supportedGenerationMethods": ["generateContent"],
            }
        ],
        "nextPageToken": "tok",
    },
}


def spec_example(operation_id: str) -> Any:
    """The first example of the operation's success answer in openapi.yaml,
    or the answer in ``SCHEMA_BUILT`` for an operation with none."""
    if operation_id in SCHEMA_BUILT:
        return SCHEMA_BUILT[operation_id]
    for item in SPEC["paths"].values():
        for operation in item.values():
            if not isinstance(operation, dict) or operation.get("operationId") != operation_id:
                continue
            for status, response in operation["responses"].items():
                if not status.startswith("2"):
                    continue
                for media in (response.get("content") or {}).values():
                    examples = media.get("examples") or {}
                    for example in examples.values():
                        return example["value"]
                    if "example" in media:
                        return media["example"]
    raise AssertionError(f"{operation_id} has no example")


def sandbox_for(recorder: Recorder) -> meadow.Sandbox:
    client = client_for(recorder)
    return meadow.Sandbox(client, types.Sandbox.from_dict({**fixture("sandbox_running.json"), "id": SANDBOX}))


def sent_json(request: httpx.Request) -> Any:
    return json.loads(request.content)


# providers.list


def test_providers_list_reads_the_spec_example() -> None:
    """The answer is ``{"providers": [...], "capabilities": [...]}``, as the
    spec's example shows."""
    example = spec_example("listProviders")
    listed = client_for(Recorder(reply(200, example))).providers.list()
    assert [p.id for p in listed.providers] == [p["id"] for p in example["providers"]]
    assert [c.name for c in listed.capabilities] == [c["name"] for c in example["capabilities"]]
    first = listed.providers[0]
    assert first.configurations[0].isolation == example["providers"][0]["configurations"][0]["isolation"]


def test_providers_list_reads_left_out_empty_lists_as_empty() -> None:
    """A provider that is ``not_allowed`` has no configurations; a server
    that leaves the empty list out, or leaves out ``capabilities``, still parses."""
    body = {"providers": [{"id": "modal", "access": "not_allowed"}]}
    listed = client_for(Recorder(reply(200, body))).providers.list()
    assert listed.providers[0].configurations == []
    assert listed.capabilities == []
    one = client_for(Recorder(reply(200, {"id": "modal", "access": "not_allowed"}))).providers.get("modal")
    assert one.configurations == []


def test_providers_list_without_providers_is_an_invalid_response() -> None:
    with pytest.raises(meadow.InvalidResponseError):
        client_for(Recorder(reply(200, {"data": []}))).providers.list()


# files


def test_the_files_calls_send_the_spec_routes() -> None:
    recorder = Recorder(
        reply(204),
        reply(200, b"hello"),
        reply(200, spec_example("listFiles")),
        reply(200, spec_example("statFile")),
        reply(204),
        reply(204),
        reply(204),
        reply(204),
        reply(204),
        reply(204),
        reply(204),
    )
    files = sandbox_for(recorder).files
    files.write("/tmp/a.txt", "hello")
    assert files.read("/tmp/a.txt") == b"hello"
    page = files.list("/tmp/project", limit=2)
    assert [entry.name for entry in page.data] == [e["name"] for e in spec_example("listFiles")["data"]]
    assert files.stat("/tmp/a.txt").path == spec_example("statFile")["path"]
    files.mkdir("/tmp/new")
    files.move("/tmp/a.txt", "/tmp/b.txt", overwrite=True)
    files.copy("/tmp/b.txt", "/tmp/c.txt")
    files.delete("/tmp/new", recursive=True)
    files.chmod("/tmp/b.txt", "0755")
    files.set_permissions("/tmp/b.txt", owner="app")
    files.symlink("/tmp/link", "/tmp/b.txt")
    seen = [(r.method, r.url.path, dict(r.url.params)) for r in recorder.requests]
    base = f"/v1/sandboxes/{SANDBOX}/files"
    assert seen == [
        ("PUT", base, {"path": "/tmp/a.txt"}),
        ("GET", base, {"path": "/tmp/a.txt"}),
        ("GET", f"{base}/list", {"path": "/tmp/project", "limit": "2"}),
        ("GET", f"{base}/stat", {"path": "/tmp/a.txt"}),
        ("POST", f"{base}/mkdir", {"path": "/tmp/new"}),
        ("POST", f"{base}/move", {"path": "/tmp/a.txt", "to": "/tmp/b.txt", "overwrite": "true"}),
        ("POST", f"{base}/copy", {}),
        ("DELETE", base, {"path": "/tmp/new", "recursive": "true"}),
        ("POST", f"{base}/chmod", {"path": "/tmp/b.txt", "mode": "0755"}),
        ("POST", f"{base}/permissions", {}),
        ("POST", f"{base}/symlink", {}),
    ]
    assert recorder.requests[0].content == b"hello"
    assert sent_json(recorder.requests[6]) == {"path": "/tmp/b.txt", "to": "/tmp/c.txt"}
    assert sent_json(recorder.requests[9]) == {"path": "/tmp/b.txt", "owner": "app"}
    assert sent_json(recorder.requests[10]) == {"path": "/tmp/link", "target": "/tmp/b.txt"}


def test_a_left_out_option_is_not_sent() -> None:
    """The generated code would send the spec's defaults (``recursive=false``,
    ``limit=100``, ``overwrite=false``); the server applies its own."""
    recorder = Recorder(reply(204), reply(200, spec_example("listFiles")), reply(204))
    files = sandbox_for(recorder).files
    files.delete("/tmp/x")
    files.list("/tmp")
    files.move("/tmp/x", "/tmp/y")
    assert [dict(r.url.params) for r in recorder.requests] == [
        {"path": "/tmp/x"},
        {"path": "/tmp"},
        {"path": "/tmp/x", "to": "/tmp/y"},
    ]


def test_files_list_pages_by_cursor() -> None:
    first = {**spec_example("listFiles"), "has_more": True, "next_cursor": "cur_0000000000000001"}
    second = {**spec_example("listFiles"), "has_more": False, "next_cursor": None}
    recorder = Recorder(reply(200, first), reply(200, second))
    names = [entry.name for entry in sandbox_for(recorder).files.list("/tmp/project", limit=2)]
    assert len(names) == 2 * len(first["data"])
    assert recorder.requests[1].url.params["cursor"] == "cur_0000000000000001"
    assert recorder.requests[1].url.params["limit"] == "2"


def test_files_exists_reads_a_404_as_false() -> None:
    missing = {"error": {"type": "not_found", "code": "file_not_found", "message": "no such file"}}
    recorder = Recorder(reply(200, spec_example("statFile")), reply(404, missing))
    files = sandbox_for(recorder).files
    assert files.exists("/tmp/a.txt") is True
    assert files.exists("/tmp/none") is False


def test_the_search_calls_send_their_bodies() -> None:
    recorder = Recorder(
        reply(200, spec_example("searchFiles")),
        reply(200, spec_example("searchFileContents")),
        reply(200, spec_example("findInFiles")),
        reply(200, spec_example("replaceInFiles")),
    )
    files = sandbox_for(recorder).files
    files.search("/tmp/project", pattern="*.py", exclude_dirs=["node_modules"], limit=5)
    files.search_contents("/tmp/project", "TODO")
    files.find("/tmp/project", "TODO", case_sensitive=False)
    files.replace(["/tmp/project/a.py"], "foo", "bar")
    base = f"/v1/sandboxes/{SANDBOX}/files"
    assert [(r.method, r.url.path) for r in recorder.requests] == [
        ("POST", f"{base}/search"),
        ("GET", f"{base}/search"),
        ("POST", f"{base}/find"),
        ("POST", f"{base}/replace"),
    ]
    assert sent_json(recorder.requests[0]) == {
        "path": "/tmp/project",
        "pattern": "*.py",
        "exclude_dirs": ["node_modules"],
        "limit": 5,
    }
    assert dict(recorder.requests[1].url.params) == {"path": "/tmp/project", "query": "TODO"}
    assert sent_json(recorder.requests[2]) == {"path": "/tmp/project", "query": "TODO", "case_sensitive": False}
    assert sent_json(recorder.requests[3]) == {"files": ["/tmp/project/a.py"], "pattern": "foo", "new_value": "bar"}


def test_bulk_write_sends_text_as_is_and_bytes_as_base64() -> None:
    recorder = Recorder(reply(200, spec_example("bulkWriteFiles")), reply(200, spec_example("bulkReadFiles")))
    files = sandbox_for(recorder).files
    files.write_many({"/tmp/a.txt": "hello", "/tmp/b.bin": b"\x00\x01", "/tmp/c.bin": io.BytesIO(b"xyz")})
    read = files.read_many(["/tmp/a.txt"])
    assert sent_json(recorder.requests[0]) == {
        "files": [
            {"path": "/tmp/a.txt", "content": "hello"},
            {"path": "/tmp/b.bin", "content_base64": base64.b64encode(b"\x00\x01").decode()},
            {"path": "/tmp/c.bin", "content_base64": base64.b64encode(b"xyz").decode()},
        ]
    }
    assert sent_json(recorder.requests[1]) == {"paths": ["/tmp/a.txt"]}
    assert [entry.path for entry in read.data] == [e["path"] for e in spec_example("bulkReadFiles")["data"]]
    assert "hello" not in repr(read.data[0])


def test_a_signed_link_keeps_its_url_and_ticket_out_of_repr() -> None:
    example = spec_example("signFileLink")
    recorder = Recorder(reply(201, example), reply(200, spec_example("revokeFileLinks")))
    files = sandbox_for(recorder).files
    link = files.sign_link("/tmp/a.txt", "read", ttl_seconds=60)
    assert link.url == example["url"]
    assert example["url"] not in repr(link)
    assert sent_json(recorder.requests[0]) == {"path": "/tmp/a.txt", "operation": "read", "ttl_seconds": 60}
    assert files.revoke_links().revoked == spec_example("revokeFileLinks")["revoked"]
    assert (recorder.requests[1].method, recorder.requests[1].url.path) == (
        "DELETE",
        f"/v1/sandboxes/{SANDBOX}/files/sign",
    )


def test_watch_yields_the_spec_example_events() -> None:
    body = spec_example("watchFiles").encode()
    recorder = Recorder(reply(200, body, SSE))
    events = list(sandbox_for(recorder).files.watch("/tmp/project", idle_timeout_seconds=30))
    assert [e.event for e in events] == ["ready", "created", "deleted", "end"]
    assert events[1].entry.path == "/tmp/project/out.txt"
    assert events[0].entry is None and events[-1].reason == "idle_timeout"
    assert repr(events[1]) == "FileWatchEvent(event='created')"
    assert dict(recorder.requests[0].url.params) == {"path": "/tmp/project", "idle_timeout_seconds": "30"}
    assert recorder.requests[0].headers["accept"] == "text/event-stream"


def test_watch_raises_on_an_error_event() -> None:
    body = b'event: ready\ndata: {"path":"/tmp/p","entries":0}\n\nevent: error\ndata: {"error":{"code":"gone"}}\n\n'
    recorder = Recorder(reply(200, body, SSE))
    with pytest.raises(meadow.ExecStreamError):
        list(sandbox_for(recorder).files.watch("/tmp/p"))


def test_a_feature_that_is_off_raises_feature_disabled() -> None:
    off = {
        "error": {
            "type": "permission_error",
            "code": "feature_disabled",
            "message": "this feature is off",
            "details": {"feature": "sandbox-file-ops"},
        }
    }
    with pytest.raises(meadow.FeatureDisabledError) as caught:
        sandbox_for(Recorder(reply(403, off))).files.stat("/tmp")
    assert caught.value.feature == "sandbox-file-ops"


def test_the_old_flat_file_methods_still_work() -> None:
    recorder = Recorder(reply(204), reply(200, b"data"), reply(204), reply(200, b"tar"), reply(200, b"abc"))
    client = client_for(recorder)
    sandbox = meadow.Sandbox(client, types.Sandbox.from_dict({**fixture("sandbox_running.json"), "id": SANDBOX}))
    sandbox.upload_file("/tmp/a", "x")
    assert sandbox.download_file("/tmp/a") == b"data"
    client.sandboxes.upload_file(SANDBOX, "/tmp/d", b"tar", archive="tar")
    assert client.sandboxes.download_file(SANDBOX, "/tmp/d", archive="tar") == b"tar"
    out = io.BytesIO()
    assert client.sandboxes.download_file_to(SANDBOX, "/tmp/a", out) == 3
    assert out.getvalue() == b"abc"
    assert [dict(r.url.params) for r in recorder.requests] == [
        {"path": "/tmp/a"},
        {"path": "/tmp/a"},
        {"path": "/tmp/d", "archive": "tar"},
        {"path": "/tmp/d", "archive": "tar"},
        {"path": "/tmp/a"},
    ]


def test_the_files_group_works_from_an_id() -> None:
    recorder = Recorder(reply(204))
    client_for(recorder).sandboxes.files(SANDBOX).mkdir("/tmp/x")
    assert recorder.requests[0].url.path == f"/v1/sandboxes/{SANDBOX}/files/mkdir"


def test_the_async_files_group_sends_the_same_requests() -> None:
    async def run() -> list[httpx.Request]:
        recorder = Recorder(reply(204), reply(200, b"hi"), reply(200, spec_example("watchFiles").encode(), SSE))
        async with async_client_for(recorder) as client:
            data = types.Sandbox.from_dict({**fixture("sandbox_running.json"), "id": SANDBOX})
            files = meadow.AsyncSandbox(client, data).files
            await files.write("/tmp/a", "hi")
            assert await files.read_text("/tmp/a") == "hi"
            assert [e.event async for e in files.watch("/tmp/project")][-1] == "end"
        return recorder.requests

    requests = asyncio.run(run())
    assert [(r.method, r.url.path) for r in requests] == [
        ("PUT", f"/v1/sandboxes/{SANDBOX}/files"),
        ("GET", f"/v1/sandboxes/{SANDBOX}/files"),
        ("GET", f"/v1/sandboxes/{SANDBOX}/files/watch"),
    ]


# ports


def test_ports_is_still_the_list_of_opened_ports() -> None:
    data = types.Sandbox.from_dict({**fixture("sandbox_running.json"), "id": SANDBOX, "ports": [3000, 8000]})
    sandbox = meadow.Sandbox(client_for(Recorder()), data)
    assert sandbox.ports == [3000, 8000]
    assert list(sandbox.ports) == [3000, 8000] and len(sandbox.ports) == 2
    assert 8000 in sandbox.ports and sandbox.ports[0] == 3000
    assert sandbox.ports.opened == [3000, 8000]
    body = {k: v for k, v in fixture("sandbox_running.json").items() if k != "ports"}
    left_out = meadow.Sandbox(client_for(Recorder()), types.Sandbox.from_dict(body))
    assert left_out.ports == [] and len(left_out.ports) == 0
    assert not isinstance(left_out.ports.opened, list)


def test_the_ports_calls_send_the_spec_routes() -> None:
    recorder = Recorder(
        reply(200, spec_example("getPort")),
        reply(200, spec_example("publishPort")),
        reply(204),
        reply(200, spec_example("listExecPorts")),
    )
    ports = sandbox_for(recorder).ports
    access = ports.get(8000)
    assert access.url not in repr(access)
    assert ports.publish(3000, ttl_seconds=600, cors_origins=["https://app.example"]).port == 3000
    ports.unpublish(3000)
    assert ports.list_for_exec("exec_0000000000000000000000a1").pid == spec_example("listExecPorts")["pid"]
    base = f"/v1/sandboxes/{SANDBOX}"
    assert [(r.method, r.url.path) for r in recorder.requests] == [
        ("GET", f"{base}/ports/8000"),
        ("POST", f"{base}/ports/3000"),
        ("DELETE", f"{base}/ports/3000"),
        ("GET", f"{base}/execs/exec_0000000000000000000000a1/ports"),
    ]
    assert sent_json(recorder.requests[1]) == {
        "public": True,
        "ttl_seconds": 600,
        "cors_origins": ["https://app.example"],
    }


@pytest.mark.parametrize("port", [0, 65536, True, "80"])
def test_a_bad_port_is_refused_before_any_request(port: Any) -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError):
        sandbox_for(recorder).ports.publish(port)
    assert recorder.requests == []


# models


def test_models_list_and_get_read_the_spec_examples() -> None:
    listed = spec_example("listModels")
    one = spec_example("getModel")
    recorder = Recorder(reply(200, listed), reply(200, one))
    client = client_for(recorder)
    assert [m.id for m in client.models.list().data] == [m["id"] for m in listed["data"]]
    assert client.models.get(one["id"]).id == one["id"]
    assert [r.url.path for r in recorder.requests] == ["/v1/models", f"/v1/models/{one['id']}"]


def test_a_model_id_with_a_slash_is_sent_escaped() -> None:
    recorder = Recorder(reply(200, {"id": "openrouter/meta/llama-3", "providers": []}))
    client_for(recorder).models.get("openrouter/meta/llama-3")
    assert recorder.requests[0].url.raw_path == b"/v1/models/openrouter%2Fmeta%2Fllama-3"


@pytest.mark.parametrize("model", ["", "../keys", "a/../b", "a b", "a%2Fb", "x" * 300])
def test_a_bad_model_id_is_refused_before_any_request(model: str) -> None:
    recorder = Recorder()
    with pytest.raises(meadow.MeadowError):
        client_for(recorder).models.get(model)
    assert recorder.requests == []


def test_the_gemini_model_lists() -> None:
    listed = spec_example("listGeminiModels")
    recorder = Recorder(reply(200, listed), reply(200, listed["models"][0]))
    client = client_for(recorder)
    page = client.models.list_gemini(page_size=10, page_token="tok")
    assert [m.name for m in page.models] == [m["name"] for m in listed["models"]]
    client.models.get_gemini("gemini-2.5-flash")
    assert recorder.requests[0].url.path == "/v1beta/models"
    assert dict(recorder.requests[0].url.params) == {"pageSize": "10", "pageToken": "tok"}
    assert recorder.requests[1].url.path == "/v1beta/models/gemini-2.5-flash"


@pytest.mark.parametrize("base_url", ["https://meadow.test", "https://meadow.test/"])
def test_the_base_url_helpers(base_url: str) -> None:
    for client in (
        meadow.Meadow(api_key="mdw_test_0000000000000000", base_url=base_url),
        meadow.AsyncMeadow(api_key="mdw_test_0000000000000000", base_url=base_url),
    ):
        assert client.models.openai_base_url() == "https://meadow.test/v1"
        assert client.models.anthropic_base_url() == "https://meadow.test"
        assert client.models.google_base_url() == "https://meadow.test"


def test_revoke_ssh_access_sends_delete() -> None:
    recorder = Recorder(reply(204))
    assert client_for(recorder).sandboxes.revoke_ssh_access(SANDBOX) is None
    assert (recorder.requests[0].method, recorder.requests[0].url.path) == ("DELETE", f"/v1/sandboxes/{SANDBOX}/ssh")
