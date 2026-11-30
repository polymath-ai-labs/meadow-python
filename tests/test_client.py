from __future__ import annotations

import json
import platform
import sys

import httpx2 as httpx
import pytest

import meadow
from tests.conftest import API_KEY, BASE_URL, Recorder, async_client_for, client_for, fixture, reply


def test_needs_a_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("MEADOW_API_KEY", raising=False)
    with pytest.raises(meadow.MeadowError, match="MEADOW_API_KEY"):
        meadow.Meadow()


def test_reads_the_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("MEADOW_API_KEY", API_KEY)
    monkeypatch.delenv("MEADOW_BASE_URL", raising=False)
    assert meadow.Meadow().base_url == "https://api.usemeadow.ai"
    monkeypatch.setenv("MEADOW_BASE_URL", "https://meadow.example/")
    assert meadow.Meadow().base_url == "https://meadow.example"


def test_sends_key_and_user_agent() -> None:
    recorder = Recorder(reply(200, fixture("sandbox_running.json")))
    client_for(recorder).sandboxes.get("sbx_0000000000000000000000a1")
    request = recorder.requests[0]
    assert str(request.url) == f"{BASE_URL}/v1/sandboxes/sbx_0000000000000000000000a1"
    assert request.headers["authorization"] == f"Bearer {API_KEY}"
    python = platform.python_version()
    want = f"meadow-python/{meadow.__version__} (python {python}; {sys.platform} {platform.machine()})"
    assert request.headers["user-agent"] == want


def test_create_sends_the_body_wait_and_an_idempotency_key() -> None:
    recorder = Recorder(reply(202, fixture("sandbox_running.json")))
    sandbox = client_for(recorder).sandboxes.create(image="python:3.12-slim", timeout_seconds=600, wait=True)
    request = recorder.requests[0]
    assert json.loads(request.content) == {"image": "python:3.12-slim", "timeout_seconds": 600}
    assert request.url.params["wait"] == "true"
    assert len(request.headers["idempotency-key"]) == 36
    assert sandbox.id == "sbx_0000000000000000000000a1"
    assert sandbox.status == "running"
    assert str(sandbox.provider) == "modal"


def test_extra_body_reaches_the_server() -> None:
    recorder = Recorder(reply(202, fixture("sandbox_running.json")))
    client_for(recorder).sandboxes.create(image="alpine", extra_body={"new_field": 1})
    assert json.loads(recorder.requests[0].content)["new_field"] == 1


def test_exec_sends_argv_and_reads_the_result() -> None:
    recorder = Recorder(reply(200, {"exit_code": 0, "stdout": "42\n", "stderr": "", "timed_out": False}))
    result = client_for(recorder).sandboxes.exec("sbx_0000000000000000000000a1", ["python", "-c", "print(42)"])
    assert json.loads(recorder.requests[0].content) == {"command": ["python", "-c", "print(42)"]}
    assert "idempotency-key" not in recorder.requests[0].headers
    assert (result.exit_code, result.stdout) == (0, "42\n")


def test_background_exec_carries_an_idempotency_key() -> None:
    exec_ = {"id": "exe_0000000000000000000000e1", "status": "running", "stdout": "", "stderr": ""}
    recorder = Recorder(reply(202, exec_))
    started = client_for(recorder).sandboxes.exec_background("sbx_0000000000000000000000a1", "sleep 5")
    assert json.loads(recorder.requests[0].content)["background"] is True
    assert "idempotency-key" in recorder.requests[0].headers
    assert started.id == "exe_0000000000000000000000e1"


def test_files_round_trip() -> None:
    recorder = Recorder(reply(204), reply(200, b"hello\n", {"content-type": "application/octet-stream"}))
    client = client_for(recorder)
    client.sandboxes.upload_file("sbx_0000000000000000000000a1", "/tmp/a.txt", "hello\n")
    assert client.sandboxes.download_file("sbx_0000000000000000000000a1", "/tmp/a.txt") == b"hello\n"
    upload, download = recorder.requests
    assert (upload.method, upload.url.params["path"], upload.content) == ("PUT", "/tmp/a.txt", b"hello\n")
    assert upload.headers["content-type"] == "application/octet-stream"
    assert (download.method, download.url.params["path"]) == ("GET", "/tmp/a.txt")


def test_build_context_is_sent_as_gzip() -> None:
    context_body = {
        "id": "bctx_0000000000000000000000b1",
        "size_bytes": 3,
        "sha256": "0" * 64,
        "expires_at": "2026-01-02T00:00:00Z",
    }
    recorder = Recorder(reply(201, context_body))
    context = client_for(recorder).images.create_build_context(b"\x1f\x8b\x08")
    assert recorder.requests[0].headers["content-type"] == "application/gzip"
    assert context.id == "bctx_0000000000000000000000b1"


def test_sandbox_context_deletes_on_exit_even_after_an_error() -> None:
    recorder = Recorder(reply(202, fixture("sandbox_running.json")), reply(204))
    client = client_for(recorder)
    with pytest.raises(RuntimeError), client.sandboxes.create(image="alpine") as sandbox:
        assert sandbox.id
        raise RuntimeError("boom")
    assert recorder.requests[1].method == "DELETE"


def test_delete_of_a_gone_sandbox_is_not_an_error() -> None:
    gone = {"error": {"type": "not_found", "code": "sandbox_not_found", "message": "sandbox not found"}}
    recorder = Recorder(reply(404, gone))
    assert client_for(recorder).sandboxes.delete("sbx_0000000000000000000000a1") is None


async def test_delete_of_a_gone_sandbox_is_not_an_error_on_the_async_client() -> None:
    gone = {"error": {"type": "not_found", "code": "sandbox_not_found", "message": "sandbox not found"}}
    client = async_client_for(Recorder(reply(404, gone)))
    assert await client.sandboxes.delete("sbx_0000000000000000000000a1") is None


@pytest.mark.parametrize(
    "body",
    [
        {"error": {"type": "not_found", "code": "route_not_found", "message": "no such route"}},
        {"error": {"type": "not_found", "message": "not found"}},
        "<html>404</html>",
    ],
)
async def test_delete_raises_a_404_that_does_not_say_the_sandbox_is_gone(body: object) -> None:
    # A wrong base_url path answers 404 too. Only sandbox_not_found means gone.
    with pytest.raises(meadow.NotFoundError):
        client_for(Recorder(reply(404, body))).sandboxes.delete("sbx_0000000000000000000000a1")
    with pytest.raises(meadow.NotFoundError):
        await async_client_for(Recorder(reply(404, body))).sandboxes.delete("sbx_0000000000000000000000a1")


def test_list_iterates_every_page() -> None:
    first = {"object": "list", "data": [fixture("sandbox_running.json")], "has_more": True, "next_cursor": "c2"}
    second_item = {**fixture("sandbox_running.json"), "id": "sbx_0000000000000000000000a2"}
    second = {"object": "list", "data": [second_item], "has_more": False, "next_cursor": None}
    recorder = Recorder(reply(200, first), reply(200, second))
    page = client_for(recorder).sandboxes.list(status="running", limit=1)
    assert page.has_more and page.next_cursor == "c2"
    assert [s.id for s in page] == ["sbx_0000000000000000000000a1", "sbx_0000000000000000000000a2"]
    assert recorder.requests[0].url.params["status"] == "running"
    assert recorder.requests[1].url.params["cursor"] == "c2"


def test_a_call_timeout_overrides_the_client_default() -> None:
    seen: list[dict[str, float | None]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request.extensions["timeout"])
        return reply(202 if request.method == "POST" else 200, fixture("sandbox_running.json"))

    client = client_for(Recorder(handler, handler, handler), timeout=5.0)
    client.sandboxes.get("sbx_0000000000000000000000a1")
    client.sandboxes.get("sbx_0000000000000000000000a1", timeout=1.5)
    client.sandboxes.create(image="alpine", wait=True)
    assert seen[0]["read"] == pytest.approx(5.0, abs=0.1)
    assert seen[1]["read"] == pytest.approx(1.5, abs=0.1)
    assert seen[2]["read"] == pytest.approx(330.0, abs=0.1)


def test_budgets_address_the_account_or_a_project() -> None:
    budget = {
        "id": "bud_0000000000000000000000b1",
        "object": "budget",
        "scope": "account",
        "project_id": None,
        "limit_usd": 50,
        "reset_interval": "monthly",
        "hard_limit": False,
        "alert_thresholds": [0.8],
        "spend_usd": 1.5,
        "remaining_usd": 48.5,
        "resets_at": "2026-02-01T00:00:00Z",
        "unknown_cost_records": 0,
        "created_at": "2026-01-01T00:00:00Z",
        "updated_at": "2026-01-01T00:00:00Z",
    }
    project = "prj_0000000000000000000000p1"
    recorder = Recorder(*(reply(200, budget) for _ in range(4)), reply(204), reply(204))
    client = client_for(recorder)
    client.budgets.get()
    client.budgets.put(limit_usd=50, reset_interval="monthly", alert_thresholds=[0.8])
    client.budgets.get_project(project)
    client.budgets.put_project(project, limit_usd=5, reset_interval="daily", hard_limit=True)
    client.budgets.delete()
    client.budgets.delete_project(project)
    seen = [(r.method, r.url.path) for r in recorder.requests]
    assert seen == [
        ("GET", "/v1/budget"),
        ("PUT", "/v1/budget"),
        ("GET", f"/v1/projects/{project}/budget"),
        ("PUT", f"/v1/projects/{project}/budget"),
        ("DELETE", "/v1/budget"),
        ("DELETE", f"/v1/projects/{project}/budget"),
    ]
    assert json.loads(recorder.requests[1].content) == {
        "limit_usd": 50,
        "reset_interval": "monthly",
        "alert_thresholds": [0.8],
    }
    assert json.loads(recorder.requests[3].content) == {"limit_usd": 5, "reset_interval": "daily", "hard_limit": True}


def test_a_project_budget_needs_a_project_id() -> None:
    recorder = Recorder()
    client = client_for(recorder)
    with pytest.raises(TypeError):
        client.budgets.delete_project(None)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        client.budgets.get(project_id="prj_0000000000000000000000p1")  # type: ignore[call-arg]
    assert recorder.requests == []
