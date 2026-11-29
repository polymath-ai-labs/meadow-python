"""Runs the README's Quickstart, and one or more calls for each group of the
client, against a live Meadow.

Skipped unless MEADOW_API_KEY is set and MEADOW_CONTRACT_TEST=1. Run it
with scripts/contract. Each test makes at most one sandbox at a time, of
the smallest size, named meadow-test-sdk-python, and deletes it. The second
test also makes and deletes a project and a key in it, and uploads a tiny
build context to the key's own project: there is no call to delete one,
and it expires 24 hours after its last use. It never changes the key it
runs with, a provider key or the account budget.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

import meadow

README = Path(__file__).resolve().parent.parent / "README.md"
NAME = "meadow-test-sdk-python"

pytestmark = [
    pytest.mark.contract,
    pytest.mark.skipif(
        not os.environ.get("MEADOW_API_KEY") or os.environ.get("MEADOW_CONTRACT_TEST") != "1",
        reason="needs MEADOW_API_KEY and MEADOW_CONTRACT_TEST=1",
    ),
]


def quickstart() -> str:
    text = README.read_text(encoding="utf-8")
    section = text.split("\n## Quickstart\n", 1)[1].split("\n## ", 1)[0]
    match = re.search(r"```python\n(.*?)```", section, re.S)
    assert match, "README has no python block under ## Quickstart"
    return match.group(1)


def sweep() -> None:
    """Delete any sandbox this test made that is still live. Runs when the
    Quickstart fails or times out before its own delete."""
    with meadow.Meadow() as client:
        for sandbox in client.sandboxes.list():
            if sandbox.name == NAME and sandbox.status not in ("terminating", "terminated"):
                client.sandboxes.delete(sandbox.id)


def test_quickstart_runs() -> None:
    code = quickstart()
    assert '"my-first-sandbox"' in code
    try:
        result = subprocess.run(
            [sys.executable, "-c", code.replace('"my-first-sandbox"', f'"{NAME}"')],
            capture_output=True,
            text=True,
            timeout=900,
        )
    except subprocess.TimeoutExpired:
        sweep()
        raise
    if result.returncode != 0:
        sweep()
    print(result.stdout)
    print(result.stderr, file=sys.stderr)
    assert result.returncode == 0
    for line in ("exit code 0", "hello from the sandbox", "hello from your machine", "line 3", "stream exit code 0"):
        assert line in result.stdout

    sandbox_id = re.search(r"sandbox (sbx_\w+) is running", result.stdout)
    assert sandbox_id
    with meadow.Meadow() as client:
        after = client.sandboxes.get(sandbox_id.group(1))
    assert after.status in ("terminating", "terminated")
    assert after.name == NAME


SMALLEST = {"cpu": 1, "memory_mb": 1024}
MISSING_SANDBOX = "sbx_" + "0" * 24


def tiny_build_context() -> bytes:
    """A gzipped tar holding one Dockerfile, the same bytes on every run."""
    import gzip
    import io
    import tarfile

    dockerfile = b"FROM python:3.12-slim\n"
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        info = tarfile.TarInfo("Dockerfile")
        info.size, info.mtime, info.mode = len(dockerfile), 0, 0o644
        tar.addfile(info, io.BytesIO(dockerfile))
    return gzip.compress(raw.getvalue(), mtime=0)


def test_each_area_of_the_api() -> None:
    """One call or more for each group of the client, against a live Meadow.
    Every object it makes is named meadow-test-sdk-python and is deleted
    before it returns, on a failure too. It prints the id of each object it
    makes and each request id."""
    made: list[tuple[str, str]] = []

    def note(kind: str, ident: str) -> None:
        made.append((kind, ident))
        print(f"made {kind} {ident}")

    with meadow.Meadow() as client:
        current = client.keys.get_current()
        assert current.id.startswith("key_")
        print("keys.get_current", current._request_id)

        # Errors carry the same text in every SDK.
        with pytest.raises(meadow.NotFoundError) as caught:
            client.sandboxes.get(MISSING_SANDBOX)
        err = caught.value
        assert err.request_id, "a 404 has a request id"
        head = f"404 {err.code}" if err.code else "404"
        assert str(err) == f"{head}: {err.message} (request_id: {err.request_id})"
        print("404 text:", str(err))

        project = client.projects.create(name=NAME)
        note("project", project.id)
        key_id = None
        try:
            renamed = client.projects.update(project.id, name=NAME + "-renamed")
            assert renamed.name == NAME + "-renamed"
            assert any(p.id == project.id for p in client.projects.list())

            budget = client.budgets.put_project(project.id, limit_usd=1, reset_interval="monthly", hard_limit=True)
            assert budget.project_id == project.id
            assert client.budgets.get_project(project.id).limit_usd == 1
            client.budgets.delete_project(project.id)

            created = client.keys.create(project_id=project.id, name=NAME, scopes=["sandboxes"])
            key_id = created.id
            note("key", key_id)
            assert client.keys.get(key_id).name == NAME
            assert client.keys.update(key_id, name=NAME + "-renamed").name == NAME + "-renamed"
            rotated = client.keys.rotate(key_id)
            assert rotated.id == key_id and rotated.secret
            assert any(k.id == key_id for k in client.keys.list(limit=200))
            client.keys.revoke(key_id)
            key_id = None
        finally:
            if key_id is not None:
                client.keys.revoke(key_id)
            client.projects.delete(project.id)
        with pytest.raises(meadow.NotFoundError):
            client.projects.get(project.id)

        usage = client.usage.get()
        print("usage.get", usage._request_id)
        page = client.usage.list_requests(limit=1)
        assert len(page.data) <= 1
        logs = client.audit_logs.list(limit=1)
        assert len(logs.data) <= 1
        assert isinstance(client.provider_keys.list().data, list)
        assert isinstance(client.images.list(limit=1).data, list)

        context = client.images.create_build_context(tiny_build_context())
        note("build context", context.id)
        assert context.id.startswith("ctx_") and context.size_bytes > 0

        sandbox = client.sandboxes.create(
            image="python:3.12-slim", name=NAME, resources=SMALLEST, timeout_seconds=600, ssh=True
        )
        note("sandbox", sandbox.id)
        try:
            running = client.sandboxes.wait_running(sandbox.id, timeout=300)
            assert running.status == "running"

            updated = client.sandboxes.update(sandbox.id, network={"allow_domains": ["example.com"]})
            rules = updated.network
            assert rules and list(rules.allow_domains or []) == ["example.com"]
            opened = client.sandboxes.update(sandbox.id, network=None)
            assert not (opened.network and (opened.network.allow_domains or opened.network.block_all))

            access = client.sandboxes.create_ssh_access(sandbox.id)
            assert access.host and access.port and access.username

            result = running.exec("echo hi")
            assert result.exit_code == 0 and result.stdout == "hi\n"

            events = list(running.exec_stream("echo one; echo two >&2; exit 3"))
            assert {e.event for e in events} >= {"stdout", "stderr", "exit"}
            assert "".join(e.data for e in events if e.event == "stdout") == "one\n"
            assert events[-1].event == "exit" and events[-1].exit_code == 3

            started = running.exec_background("echo background")
            final = client.sandboxes.get_exec(sandbox.id, started.id, wait_seconds=20)
            assert str(final.status) != "running"
            assert final.stdout == "background\n"
        finally:
            client.sandboxes.delete(sandbox.id)
        after = client.sandboxes.get(sandbox.id)
        assert after.status in ("terminating", "terminated")
        print("made:", made)
