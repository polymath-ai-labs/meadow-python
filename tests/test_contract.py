"""Runs the README's Quickstart, and one or more calls for each group of the
client, against a live Meadow.

Skipped unless MEADOW_API_KEY is set and MEADOW_CONTRACT_TEST=1. Run it
with scripts/contract. Each test makes at most one machine at a time, of
the smallest size, named meadow-test-sdk-python, and deletes it. The second
test also makes and deletes a project and a key in it, and uploads a tiny
build context to the key's own project: there is no call to delete one,
and it expires 24 hours after its last use. It never changes the key it
runs with, a provider key or the account budget.

The calls that need a session token are not run live, except one read
that checks an API key gets 403 ``scope_missing``. An access request is
never sent: it stores a row nobody can delete. ``provider_keys.verify``
runs only on a provider with no stored key, so it changes nothing. The named
key calls run only on a key name that does not exist, and ``reorder`` only
on a provider with no stored key, so each is refused and changes nothing. Set
MEADOW_CONTRACT_USER_ID to a person of the account to add them to the test
project and remove them; without it, adding an unknown user id must give
404 ``member_not_found``.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

import meadow
import meadow.types
from meadow._generated.types import Unset

README = Path(__file__).resolve().parent.parent / "README.md"
NAME = "meadow-test-sdk-python"
MISSING_KEY_NAME = "meadow-test-sdk-missing"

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
    """Delete any machine this test made that is still live. Runs when the
    Quickstart fails or times out before its own delete."""
    with meadow.Meadow() as client:
        for machine in client.machines.list():
            if machine.name == NAME and machine.status not in ("terminating", "terminated"):
                client.machines.delete(machine.id)


def test_quickstart_runs() -> None:
    code = quickstart()
    assert '"my-first-machine"' in code
    try:
        result = subprocess.run(
            [sys.executable, "-c", code.replace('"my-first-machine"', f'"{NAME}"')],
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
    for line in ("exit code 0", "hello from the machine", "hello from your machine", "line 3", "stream exit code 0"):
        assert line in result.stdout

    machine_id = re.search(r"machine (mch_\w+) is running", result.stdout)
    assert machine_id
    with meadow.Meadow() as client:
        after = client.machines.get(machine_id.group(1))
    assert after.status in ("terminating", "terminated")
    assert after.name == NAME


SMALLEST = {"cpu": 1, "memory_mb": 1024}
MISSING_MACHINE = "mch_" + "0" * 24
MISSING_INVITE = "inv_" + "0" * 26
MISSING_USER = "00000000-0000-0000-0000-000000000000"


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
            client.machines.get(MISSING_MACHINE)
        err = caught.value
        assert err.request_id, "a 404 has a request id"
        head = f"404 {err.code}" if err.code else "404"
        assert str(err) == f"{head}: {err.message} (request_id: {err.request_id})"
        print("404 text:", str(err))

        project = client.projects.create(name=NAME)
        note("project", project.id)
        key_id = None
        try:
            members = client.projects.list_members(project.id)
            assert members.data == []
            print("projects.list_members", members._request_id)
            user_id = os.environ.get("MEADOW_CONTRACT_USER_ID")
            if user_id:
                added = client.projects.add_member(project.id, user_id)
                assert added.user_id == user_id
                print("projects.add_member", added._request_id)
                assert [m.user_id for m in client.projects.list_members(project.id)] == [user_id]
                client.projects.remove_member(project.id, user_id)
                assert client.projects.list_members(project.id).data == []
                print("projects.remove_member done")
            else:
                with pytest.raises(meadow.NotFoundError) as missing:
                    client.projects.add_member(project.id, MISSING_USER)
                assert missing.value.code == "member_not_found"
                print("projects.add_member 404:", str(missing.value))

            renamed = client.projects.update(project.id, name=NAME + "-renamed")
            assert renamed.name == NAME + "-renamed"
            assert any(p.id == project.id for p in client.projects.list())

            budget = client.budgets.set_project(project.id, limit_usd=1, reset_interval="monthly", hard_limit=True)
            assert budget.project_id == project.id
            assert client.budgets.get_project(project.id).limit_usd == 1
            client.budgets.delete_project(project.id)

            created = client.keys.create(project_id=project.id, name=NAME, scopes=["machines"])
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
        stored = client.provider_keys.list()
        assert isinstance(stored.data, list)
        assert all(key.name and key.position for key in stored.data)
        # A key belongs to one project. The spec allows null for a key whose
        # project was deleted, and does not require the field.
        assert all(key.project_id is None or isinstance(key.project_id, (str, Unset)) for key in stored.data)
        print("provider_keys.list", [f"{key.provider}:{key.name}" for key in stored.data])
        assert isinstance(client.images.list(limit=1).data, list)

        pricing = client.usage.get_pricing()
        assert pricing.version
        print("usage.get_pricing", pricing._request_id)
        retention = client.usage.get_retention()
        assert retention.object_ == "retention"
        print("usage.get_retention", retention._request_id)
        with pytest.raises(meadow.NotFoundError) as no_generation:
            client.usage.get_generation("req_000000000000000000000000")
        assert no_generation.value.code == "generation_not_found"
        print("usage.get_generation 404:", str(no_generation.value))

        route = client.machines.preview_route(image="python:3.12-slim", resources=SMALLEST)
        assert route.object_ == "machine_route" and isinstance(route.candidates, list)
        print("machines.preview_route", route._request_id, [str(c.provider) for c in route.candidates])

        with pytest.raises(meadow.NotFoundError) as no_invite:
            client.invites.get_link(MISSING_INVITE)
        assert no_invite.value.code == "invite_not_found"
        print("invites.get_link 404:", str(no_invite.value))

        # Verify only a provider with no stored key: a check of a stored key
        # would write its verified_at.
        have = {str(k.provider) for k in stored.data}
        free = sorted(str(slug.value) for slug in meadow.types.ProviderSlug if str(slug.value) not in have)
        if free:
            with pytest.raises(meadow.NotFoundError) as no_key:
                client.provider_keys.verify(free[0])
            print("provider_keys.verify 404:", str(no_key.value))
        else:
            print("provider_keys.verify skipped: every provider has a stored key")

        # The named key calls, on a name no key has: each is refused, so
        # nothing changes. reorder runs only on a provider with no stored key.
        provider = str(stored.data[0].provider) if stored.data else "anthropic"
        for label, call in [
            ("verify_key", lambda: client.provider_keys.verify_key(provider, MISSING_KEY_NAME)),
            ("update_key", lambda: client.provider_keys.update_key(provider, MISSING_KEY_NAME, disabled=True)),
            ("delete_key", lambda: client.provider_keys.delete_key(provider, MISSING_KEY_NAME)),
        ]:
            with pytest.raises(meadow.NotFoundError) as no_named:
                call()
            print(f"provider_keys.{label} 404:", str(no_named.value))
        if free:
            with pytest.raises((meadow.NotFoundError, meadow.BadRequestError)) as no_order:
                client.provider_keys.reorder(free[0], [MISSING_KEY_NAME])
            print("provider_keys.reorder refused:", str(no_order.value))

        # A wiring check: members.list needs a session token, so a key gets 403.
        with pytest.raises(meadow.PermissionDeniedError) as refused:
            client.members.list()
        assert refused.value.code == "scope_missing"
        print("members.list 403:", str(refused.value))

        context = client.images.create_build_context(tiny_build_context())
        note("build context", context.id)
        assert context.id.startswith("ctx_") and context.size_bytes > 0

        machine = client.machines.create(
            image="python:3.12-slim", name=NAME, resources=SMALLEST, timeout_seconds=600, ssh=True
        )
        note("machine", machine.id)
        try:
            running = client.machines.wait_running(machine.id, timeout=300)
            assert running.status == "running"

            updated = client.machines.update(machine.id, network={"allow_domains": ["example.com"]})
            rules = updated.network
            assert rules and list(rules.allow_domains or []) == ["example.com"]
            opened = client.machines.update(machine.id, network=None)
            assert not (opened.network and (opened.network.allow_domains or opened.network.block_all))

            access = client.machines.create_ssh_access(machine.id)
            assert access.host and access.port and access.username

            result = running.exec("echo hi")
            assert result.exit_code == 0 and result.stdout == "hi\n"

            events = list(running.exec_stream("echo one; echo two >&2; exit 3"))
            assert {e.event for e in events} >= {"stdout", "stderr", "exit"}
            assert "".join(e.data for e in events if e.event == "stdout") == "one\n"
            assert events[-1].event == "exit" and events[-1].exit_code == 3

            started = running.exec_background("echo background")
            final = client.machines.get_exec(machine.id, started.id, wait_seconds=20)
            assert str(final.status) != "running"
            assert final.stdout == "background\n"
        finally:
            client.machines.delete(machine.id)
        after = client.machines.get(machine.id)
        assert after.status in ("terminating", "terminated")
        print("made:", made)


async def test_the_async_client() -> None:
    async with meadow.AsyncMeadow() as client:
        key = await client.keys.get_current()
        assert key.id
        print("async keys.get_current", key._request_id)
        stored = await client.provider_keys.list()
        assert isinstance(stored.data, list)
        print("async provider_keys.list", stored._request_id, len(stored.data))
        with pytest.raises(meadow.NotFoundError) as no_generation:
            await client.usage.get_generation("req_000000000000000000000000")
        assert no_generation.value.code == "generation_not_found"
        print("async usage.get_generation 404:", str(no_generation.value))
