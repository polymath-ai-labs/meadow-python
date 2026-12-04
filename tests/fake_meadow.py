"""An in-process fake of the Meadow API, for running the README's snippets
and the files in ``examples/`` without a network.

It answers by route, keeps the sandboxes and files it was given, and
raises on a route it does not know, so a snippet that calls something new
fails until the fake learns it. ``patched_clients`` makes ``meadow.Meadow``
and ``meadow.AsyncMeadow`` talk to it whatever the code under test passes.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import httpx2 as httpx
import pytest
import yaml

import meadow
from tests.conftest import BASE_URL, fixture

SPEC = yaml.safe_load((Path(__file__).resolve().parent.parent / "openapi.yaml").read_text(encoding="utf-8"))
T0 = "2026-01-01T00:00:00Z"
FIRST_SANDBOX = "sbx_0000000000000000000000a1"
SECOND_SANDBOX = "sbx_0000000000000000000000a2"
EXEC_ID = "exec_0000000000000000000000e1"
NEXT_CURSOR = "cur_0000000000000000000000c1"
SNAPSHOT = "snap_0000000000000000000000s1"
VOLUME = "vol_0000000000000000000000v1"
KEY = {"id": "key_0000000000000000000000k1", "project_id": "prj_0000000000000000000000p1", "created_at": T0}


def spec_example(operation_id: str, status: str = "200") -> Any:
    """The first example the spec gives for an operation's answer."""
    for item in SPEC["paths"].values():
        for operation in item.values():
            if isinstance(operation, dict) and operation.get("operationId") == operation_id:
                content = operation["responses"][status]["content"]["application/json"]
                return next(iter(content["examples"].values()))["value"]
    raise KeyError(operation_id)


def sse(*events: tuple[str, Any]) -> bytes:
    return b"".join(f"event: {name}\ndata: {json.dumps(data)}\n\n".encode() for name, data in events)


class FakeMeadow:
    """The fake server. Call it with a request to get the answer."""

    def __init__(self) -> None:
        self.sandboxes: dict[str, dict[str, Any]] = {FIRST_SANDBOX: fixture("sandbox_running.json")}
        self.files: dict[tuple[str, str], bytes] = {}
        self.volume: dict[str, Any] = {}
        self.agent_credentials: list[dict[str, Any]] = []
        self.requests: list[httpx.Request] = []
        Route = tuple[str, re.Pattern[str], Callable[..., httpx.Response]]
        self.routes: list[Route] = [
            ("POST", re.compile(r"/v1/sandboxes"), self.create_sandbox),
            ("GET", re.compile(r"/v1/sandboxes"), self.list_sandboxes),
            ("GET", re.compile(r"/v1/sandboxes/([^/]+)"), self.get_sandbox),
            ("DELETE", re.compile(r"/v1/sandboxes/([^/]+)"), self.delete_sandbox),
            ("POST", re.compile(r"/v1/sandboxes/([^/]+)/exec"), self.exec),
            ("POST", re.compile(r"/v1/sandboxes/([^/]+)/(pause|resume)"), self.pause_or_resume),
            ("POST", re.compile(r"/v1/sandboxes/([^/]+)/snapshot"), self.create_snapshot),
            ("GET", re.compile(r"/v1/snapshots/([^/]+)"), self.get_snapshot),
            ("DELETE", re.compile(r"/v1/snapshots/([^/]+)"), lambda request, snapshot_id: httpx.Response(204)),
            ("POST", re.compile(r"/v1/volumes"), self.create_volume),
            ("GET", re.compile(r"/v1/volumes/([^/]+)"), self.get_volume),
            ("GET", re.compile(r"/v1/agent-credentials"), self.list_agent_credentials),
            ("PUT", re.compile(r"/v1/agent-credentials/([^/]+)/([^/]+)"), self.put_agent_credential),
            ("GET", re.compile(r"/v1/sandboxes/([^/]+)/execs/([^/]+)"), self.get_exec),
            ("PUT", re.compile(r"/v1/sandboxes/([^/]+)/files"), self.upload_file),
            ("GET", re.compile(r"/v1/sandboxes/([^/]+)/files"), self.download_file),
            ("GET", re.compile(r"/v1/sandboxes/([^/]+)/files/list"), self.list_files),
            ("POST", re.compile(r"/v1/sandboxes/([^/]+)/files/mkdir"), lambda request, sandbox_id: httpx.Response(204)),
            ("GET", re.compile(r"/v1/sandboxes/([^/]+)/ports/(\d+)"), self.get_port),
            ("POST", re.compile(r"/v1/sandboxes/([^/]+)/code"), self.run_code),
            ("GET", re.compile(r"/v1/sandboxes/([^/]+)/logs"), self.read_logs),
            ("GET", re.compile(r"/v1/sandboxes/([^/]+)/metrics"), self.read_metrics),
            ("GET", re.compile(r"/v1/models"), lambda request: self.json(200, spec_example("listModels"))),
            ("GET", re.compile(r"/v1/key"), lambda request: self.json(200, KEY)),
            ("GET", re.compile(r"/v1/me"), lambda request: self.json(200, spec_example("getMe"))),
            ("GET", re.compile(r"/v1/members"), lambda request: self.json(200, spec_example("listMembers"))),
            ("GET", re.compile(r"/v1/provider-keys"), self.list_provider_keys),
            ("PUT", re.compile(r"/v1/provider-keys/([^/]+)/keys/([^/]+)"), self.set_provider_key),
            ("PATCH", re.compile(r"/v1/provider-keys/([^/]+)/keys/([^/]+)"), self.update_provider_key),
            ("PUT", re.compile(r"/v1/provider-keys/([^/]+)/order"), self.order_provider_keys),
        ]
        self.provider_keys: list[dict[str, Any]] = [
            {
                "provider": "anthropic",
                "id": "pk_0000000000000000000000000000000a",
                "name": "default",
                "position": 1,
                "created_at": T0,
            }
        ]

    def list_provider_keys(self, request: httpx.Request) -> httpx.Response:
        keys = sorted(self.provider_keys, key=lambda k: (k["provider"], k["position"]))
        return self.json(200, {"object": "list", "has_more": False, "data": keys})

    def set_provider_key(self, request: httpx.Request, provider: str, name: str) -> httpx.Response:
        body = json.loads(request.content)
        mine = [k for k in self.provider_keys if k["provider"] == provider]
        key = next((k for k in mine if k["name"] == name), None)
        if key is None:
            key = {"provider": provider, "id": f"pk_{len(self.provider_keys):032x}", "name": name, "created_at": T0}
            key["position"] = len(mine) + 1
            self.provider_keys.append(key)
        fields = ("allowed_models", "disabled", "position", "project_id", "project_ids")
        key.update({f: body[f] for f in fields if f in body})
        return self.json(200, {**key, "last4": "0000"})

    def update_provider_key(self, request: httpx.Request, provider: str, name: str) -> httpx.Response:
        key = next(k for k in self.provider_keys if k["provider"] == provider and k["name"] == name)
        key.update(json.loads(request.content))
        return self.json(200, key)

    def order_provider_keys(self, request: httpx.Request, provider: str) -> httpx.Response:
        names = json.loads(request.content)["order"]
        for key in self.provider_keys:
            if key["provider"] == provider:
                key["position"] = names.index(key["name"]) + 1
        mine = sorted((k for k in self.provider_keys if k["provider"] == provider), key=lambda k: k["position"])
        return self.json(200, {"object": "list", "has_more": False, "data": mine})

    def run_code(self, request: httpx.Request, sandbox_id: str) -> httpx.Response:
        """Answers ``2 + 2`` with 4 and anything else with the spec's example."""
        code = json.loads(request.content)["code"]
        result = spec_example("runSandboxCode")
        if code.strip() == "2 + 2":
            result = {**result, "results": [{"main": True, "text": "4"}]}
        return self.json(200, result)

    def read_logs(self, request: httpx.Request, sandbox_id: str) -> httpx.Response:
        """One page with one line, then nothing more."""
        line = {"timestamp": T0, "message": "sandbox started", "stream": "system", "level": None, "truncated": False}
        page = {"object": "list", "sandbox_id": sandbox_id, "provider": "e2b", "has_more": False}
        return self.json(200, {**page, "data": [line], "next_cursor": NEXT_CURSOR})

    def read_metrics(self, request: httpx.Request, sandbox_id: str) -> httpx.Response:
        return self.json(
            200,
            {
                "object": "sandbox_metrics",
                "sandbox_id": sandbox_id,
                "provider": "e2b",
                "source": "provider",
                "sampled_at": T0,
                "cpu": {"count": 2, "used_percent": 12.5},
                "memory": {"used_bytes": 268435456, "total_bytes": 1073741824},
                "disk": {"used_bytes": 1073741824, "total_bytes": 10737418240},
            },
        )

    def __call__(self, request: httpx.Request) -> httpx.Response:
        request.read()
        self.requests.append(request)
        for method, pattern, answer in self.routes:
            match = pattern.fullmatch(request.url.path)
            if request.method == method and match:
                return answer(request, *match.groups())
        raise AssertionError(f"the fake Meadow has no route for {request.method} {request.url.path}")

    @staticmethod
    def json(status: int, body: Any) -> httpx.Response:
        return httpx.Response(status, json=body, headers={"x-request-id": "req_000000000000000000000001"})

    def not_found(self, code: str) -> httpx.Response:
        body = {"error": {"type": "not_found", "code": code, "message": f"no such {code.split('_')[0]}"}}
        return self.json(404, {**body, "request_id": "req_000000000000000000000404"})

    def create_sandbox(self, request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content)
        copies = []
        for index in range(body.get("count", 1)):
            sandbox = {
                **fixture("sandbox_running.json"),
                "id": f"sbx_{len(self.sandboxes) + 0xA1:024x}" if index else FIRST_SANDBOX,
                "name": body.get("name"),
                "snapshot_id": body.get("snapshot_id"),
                "volumes": body.get("volumes", []),
                "agent": body.get("agent"),
                "agent_sign_in": body.get("agent_sign_in"),
            }
            self.sandboxes[sandbox["id"]] = sandbox
            copies.append({"index": index, "sandbox": sandbox, "error": None})
        if "count" in body:
            return self.json(202, {"object": "list", "data": copies})
        return self.json(202, copies[0]["sandbox"])

    def pause_or_resume(self, request: httpx.Request, sandbox_id: str, action: str) -> httpx.Response:
        sandbox = self.sandboxes[sandbox_id]
        sandbox["status"] = "paused" if action == "pause" else "running"
        sandbox["paused_at"] = T0 if action == "pause" else None
        return self.json(200, sandbox)

    def snapshot(self, sandbox_id: str, status: str) -> dict[str, Any]:
        return {
            "id": SNAPSHOT,
            "sandbox_id": sandbox_id,
            "provider": "daytona",
            "memory": False,
            "status": status,
            "created_at": T0,
        }

    def create_snapshot(self, request: httpx.Request, sandbox_id: str) -> httpx.Response:
        return self.json(202, self.snapshot(sandbox_id, "creating"))

    def get_snapshot(self, request: httpx.Request, snapshot_id: str) -> httpx.Response:
        return self.json(200, self.snapshot(FIRST_SANDBOX, "ready"))

    def create_volume(self, request: httpx.Request) -> httpx.Response:
        self.volume = {"id": VOLUME, "name": json.loads(request.content)["name"], "status": "unbound", "created_at": T0}
        return self.json(201, self.volume)

    def get_volume(self, request: httpx.Request, volume_id: str) -> httpx.Response:
        return self.json(200, {**self.volume, "status": "ready", "provider": "daytona"})

    def agent_credential(self, agent: str, name: str) -> dict[str, Any]:
        return {
            "agent": agent,
            "name": name,
            "project_id": KEY["project_id"],
            "last4": "0000",
            "last_used_at": None,
            "created_by_user_id": None,
            "created_at": T0,
            "updated_at": T0,
        }

    def put_agent_credential(self, request: httpx.Request, agent: str, name: str) -> httpx.Response:
        self.agent_credentials.append(self.agent_credential(agent, name))
        return self.json(200, self.agent_credentials[-1])

    def list_agent_credentials(self, request: httpx.Request) -> httpx.Response:
        return self.json(200, {"object": "list", "has_more": False, "data": self.agent_credentials})

    def list_sandboxes(self, request: httpx.Request) -> httpx.Response:
        first = {**fixture("sandbox_running.json")}
        second = {**fixture("sandbox_running.json"), "id": SECOND_SANDBOX}
        if request.url.params.get("cursor") == NEXT_CURSOR:
            return self.json(200, {"object": "list", "data": [second], "has_more": False, "next_cursor": None})
        return self.json(200, {"object": "list", "data": [first], "has_more": True, "next_cursor": NEXT_CURSOR})

    def get_sandbox(self, request: httpx.Request, sandbox_id: str) -> httpx.Response:
        if sandbox_id not in self.sandboxes:
            return self.not_found("sandbox_not_found")
        return self.json(200, self.sandboxes[sandbox_id])

    def delete_sandbox(self, request: httpx.Request, sandbox_id: str) -> httpx.Response:
        if self.sandboxes.pop(sandbox_id, None) is None:
            return self.not_found("sandbox_not_found")
        return httpx.Response(204)

    def exec(self, request: httpx.Request, sandbox_id: str) -> httpx.Response:
        body = json.loads(request.content)
        if body.get("stream"):
            lines = [("stdout", f"line {i}\n") for i in (1, 2, 3)]
            content = sse(*lines, ("exit", {"exit_code": 0, "timed_out": False}))
            return httpx.Response(200, content=content, headers={"content-type": "text/event-stream"})
        if body.get("background"):
            return self.json(202, {"id": EXEC_ID, "object": "exec", "status": "running", "stdout": "", "stderr": ""})
        result = {"exit_code": 0, "stdout": "hello from the sandbox\n", "stderr": "", "timed_out": False}
        return self.json(200, result)

    def get_exec(self, request: httpx.Request, sandbox_id: str, exec_id: str) -> httpx.Response:
        output = "step 1\nstep 2\n"
        offset = int(request.url.params.get("stdout_offset", "0"))
        state = {"id": exec_id, "object": "exec", "status": "exited", "exit_code": 0, "stderr": ""}
        return self.json(200, state | {"stdout": output[offset:], "stdout_offset": len(output), "stderr_offset": 0})

    def upload_file(self, request: httpx.Request, sandbox_id: str) -> httpx.Response:
        self.files[(sandbox_id, request.url.params["path"])] = request.content
        return httpx.Response(204)

    def list_files(self, request: httpx.Request, sandbox_id: str) -> httpx.Response:
        directory = request.url.params["path"].rstrip("/") + "/"
        entries = [
            {
                "object": "file_entry",
                "name": path[len(directory) :],
                "path": path,
                "type": "file",
                "size": len(content),
                "mode": "0644",
                "modified_at": T0,
                "link_target": None,
            }
            for (owner, path), content in sorted(self.files.items())
            if owner == sandbox_id and path.startswith(directory) and "/" not in path[len(directory) :]
        ]
        return self.json(200, {"object": "list", "data": entries, "has_more": False, "next_cursor": None})

    def get_port(self, request: httpx.Request, sandbox_id: str, port: str) -> httpx.Response:
        return self.json(200, {"port": int(port), "url": f"https://{port}-example.preview.test", "headers": {}})

    def download_file(self, request: httpx.Request, sandbox_id: str) -> httpx.Response:
        content = self.files.get((sandbox_id, request.url.params["path"]))
        if content is None:
            return self.not_found("file_not_found")
        return httpx.Response(200, content=content, headers={"content-type": "application/octet-stream"})


@contextmanager
def patched_clients(monkeypatch: pytest.MonkeyPatch) -> Iterator[FakeMeadow]:
    """Make ``meadow.Meadow`` and ``meadow.AsyncMeadow`` send to a new fake,
    and set the credentials the README and examples read from the
    environment."""
    server = FakeMeadow()

    async def async_server(request: httpx.Request) -> httpx.Response:
        await request.aread()
        return server(request)

    class Meadow(meadow.Meadow):
        def __init__(self, **options: Any) -> None:
            options.pop("base_url", None)
            http = httpx.Client(transport=httpx.MockTransport(server))
            super().__init__(base_url=BASE_URL, http_client=http, **options)

    class AsyncMeadow(meadow.AsyncMeadow):
        def __init__(self, **options: Any) -> None:
            options.pop("base_url", None)
            http = httpx.AsyncClient(transport=httpx.MockTransport(async_server))
            super().__init__(base_url=BASE_URL, http_client=http, **options)

    monkeypatch.setenv("MEADOW_API_KEY", "mdw_test_0000000000000000")
    monkeypatch.setenv("MEADOW_SESSION_TOKEN", "session_0000000000000000")
    monkeypatch.setenv("CLAUDE_CODE_OAUTH_TOKEN", "sk-ant-oat01-0000000000000000")
    monkeypatch.setattr(meadow, "Meadow", Meadow)
    monkeypatch.setattr(meadow, "AsyncMeadow", AsyncMeadow)
    yield server
