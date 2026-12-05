"""Typed results, the request id of a call that succeeded, the sandbox wait
deadline, and one version number."""

from __future__ import annotations

import inspect
import json
import re
import sys
import textwrap
import tomllib
from pathlib import Path
from typing import Any

import attrs
import httpx2 as httpx
import pytest
import yaml

import meadow
from meadow import types
from meadow._async_api import AsyncSandbox
from meadow._generated.models import Sandbox as SandboxObject
from meadow._sync_api import Sandbox
from tests.conftest import API_KEY, Recorder, async_client_for, client_for, fixture, reply

ROOT = Path(__file__).resolve().parent.parent
SANDBOX = "sbx_0000000000000000000000a1"
REQUEST_ID = "req_000000000000000000000001"
T0 = "2026-01-01T00:00:00Z"
KEY_BODY = {"id": "key_0000000000000000000000k1", "project_id": "prj_0000000000000000000000p1", "created_at": T0}
SANDBOX_BODY = {"id": SANDBOX, "status": "failed", "project_id": "prj_0000000000000000000000p1", "created_at": T0}


# Request id on success


def test_a_model_carries_the_request_id_of_its_answer() -> None:
    recorder = Recorder(reply(200, {**KEY_BODY, "scopes": ["admin"]}, {"x-request-id": "req_00000000000000000000abcd"}))
    key = client_for(recorder).keys.get_current()
    assert isinstance(key, types.Key)
    assert key._request_id == "req_00000000000000000000abcd"


async def test_async_models_and_pages_carry_the_request_id() -> None:
    page = {"object": "list", "data": [KEY_BODY], "has_more": False, "next_cursor": None}
    recorder = Recorder(reply(200, KEY_BODY), reply(200, page, {"x-request-id": "req_0000000000000000000000p2"}))
    async with async_client_for(recorder) as client:
        assert (await client.keys.get("key_0000000000000000000000k1"))._request_id == REQUEST_ID
        listed = await client.keys.list()
    assert listed._request_id == "req_0000000000000000000000p2"
    assert listed.data[0]._request_id is None


def test_a_sandbox_handle_carries_the_request_id_of_its_last_read() -> None:
    recorder = Recorder(
        reply(202, fixture("sandbox_running.json"), {"x-request-id": "req_0000000000000000000000c1"}),
        reply(200, fixture("sandbox_running.json"), {"x-request-id": "req_0000000000000000000000c2"}),
    )
    sandbox = client_for(recorder).sandboxes.create(image="alpine")
    assert sandbox._request_id == "req_0000000000000000000000c1"
    sandbox.refresh()
    assert sandbox._request_id == "req_0000000000000000000000c2"


def test_the_request_id_stays_out_of_repr_equality_and_to_dict() -> None:
    first_reply = reply(200, KEY_BODY, {"x-request-id": "req_00000000000000000000aaa1"})
    second_reply = reply(200, KEY_BODY, {"x-request-id": "req_00000000000000000000aaa2"})
    first = client_for(Recorder(first_reply)).keys.get_current()
    second = client_for(Recorder(second_reply)).keys.get_current()
    assert first == second
    assert "req_" not in repr(first)
    assert "_request_id" not in first.to_dict() and "request_id" not in first.to_dict()


def test_the_request_id_is_sanitized_and_bounded() -> None:
    header = f"{API_KEY}\x1b[31m" + "x" * 300
    key = client_for(Recorder(reply(200, KEY_BODY, {"x-request-id": header}))).keys.get_current()
    assert key._request_id is not None
    assert API_KEY not in key._request_id
    assert "\x1b" not in key._request_id
    assert len(key._request_id) <= 131


def test_a_missing_request_id_is_none() -> None:
    response = httpx.Response(200, json=KEY_BODY)
    assert client_for(Recorder(response)).keys.get_current()._request_id is None


def test_every_generated_model_has_the_request_id_field() -> None:
    """Except request bodies and nested objects that allow no unknown fields:
    no call returns one as its whole answer."""
    nested = {"ModelRoutingMaxPrice", "ModelRoutingSortOptions", "AgentCredentialPut", "ModalEnvironmentsRequest"}
    nested |= {"SandboxCreateReservation"}
    # Request bodies, and nested objects of requests, added with the spec at cf15c35.
    nested |= {"DesktopRecordingStart", "EgressSecretPut", "FileLinkRequest", "MCPSecretPut", "PortPublishRequest"}
    nested |= {"ModelRoutingOptions", "OpenRouterRouting", "OpenRouterRoutingMaxPrice", "ResourcesChange"}
    nested |= {"SandboxPauseRequest", "SandboxResumeRequest", "SandboxResumeRequestReservation", "SshAccessRequest"}
    nested |= {"SandboxProviderSecrets", "VolumeFork", "WorkloadIdentityRequest", "WorkloadIdentityToken"}
    nested |= {"WorkloadIdentityAudienceGrant", "WorkloadIdentityGrants"}
    missing = [
        name
        for name in types.__all__
        if attrs.has(getattr(types, name)) and "_request_id" not in attrs.fields_dict(getattr(types, name))
    ]
    assert [name for name in missing if not name.endswith(("Create", "Update", "Write")) and name not in nested] == []


def test_no_public_type_name_carries_a_status_code_or_a_branch_number() -> None:
    """``CreateKeyResponse201`` or ``SandboxProviderType0`` is the generator's
    name, not the API's. A new one gets a name in
    scripts/openapi-python-client.yaml (``class_overrides``)."""
    assert [name for name in types.__all__ if re.search(r"\d{3}|Type\d", name)] == []


def test_every_class_override_names_a_public_type() -> None:
    """An override whose generated name has changed does nothing, and the
    generator does not say so. Its target name is then missing here."""
    config = yaml.safe_load((ROOT / "scripts" / "openapi-python-client.yaml").read_text(encoding="utf-8"))
    targets = {override["class_name"] for override in config["class_overrides"].values()}
    assert sorted(targets - set(types.__all__)) == []


def test_a_nullable_enum_is_one_class() -> None:
    sandbox = types.Sandbox.from_dict({**SANDBOX_BODY, "failure_reason": "timeout", "provider": "modal"})
    assert sandbox.failure_reason is types.SandboxFailureReason.TIMEOUT
    assert sandbox.provider is types.SandboxProvider.MODAL
    unknown = types.Sandbox.from_dict({**SANDBOX_BODY, "failure_reason": "brand_new", "provider": None})
    assert (unknown.failure_reason, unknown.provider) == ("brand_new", None)
    assert types.KeyUpdate.from_dict({"limit_reset": "daily"}).limit_reset is types.KeyLimitReset.DAILY


# Typed results


def test_a_read_key_names_its_scopes_for_what_they_hold() -> None:
    key = client_for(Recorder(reply(200, {**KEY_BODY, "scopes": ["admin", "models"]}))).keys.get_current()
    assert key.scopes == [types.KeyScope.ADMIN, types.KeyScope.MODELS]
    assert "KeyCreate" not in repr(key.scopes)


def test_new_key_sandbox_and_webhook_fields_parse_cleanly() -> None:
    key = client_for(
        Recorder(
            reply(
                200,
                {
                    **KEY_BODY,
                    "source": "api",
                    "spend_headers": True,
                    "limit": 25.0,
                    "limit_action": "pause_sandboxes",
                    "limit_reserved": 1.5,
                    "limit_available": 20.0,
                    "tool_hold": "estimated",
                    "tool_hold_effect": "Advisory for server tools.",
                },
            )
        )
    ).keys.get_current()
    assert key.source is types.KeySource.API
    assert key.spend_headers is True
    assert key.limit_action is types.KeyLimitAction.PAUSE_SANDBOXES
    assert key.limit_reserved == 1.5
    assert key.limit_available == 20.0
    assert key.tool_hold is types.KeyToolHold.ESTIMATED
    assert "KeyCreate" not in repr(key.tool_hold)
    assert types.KeyUpdate.from_dict({"tool_hold": "strict"}).tool_hold is types.KeyToolHold.STRICT

    paused_body = {
        **fixture("sandbox_running.json"),
        "status": "paused",
        "status_reason": "spend_limit",
        "paused_delete_at": "2026-01-04T00:00:00Z",
    }
    sandbox = client_for(Recorder(reply(200, paused_body))).sandboxes.get(SANDBOX)
    assert sandbox.status_reason is types.SandboxStatusReason.SPEND_LIMIT
    assert sandbox.paused_delete_at is not None
    assert sandbox.paused_delete_at.isoformat() == "2026-01-04T00:00:00+00:00"

    event = types.KeySpendLimitEvent.from_dict(
        {
            "id": "whevt_000000000000000000000001",
            "type": "key.spend_limit_exceeded",
            "created_at": T0,
            "key": {
                "id": "key_0000000000000000000000k1",
                "name": "ci",
                "project_id": "prj_0000000000000000000000p1",
                "limit": 10.0,
                "usage": 10.0,
                "period_start": T0,
                "action": "pause_sandboxes",
            },
        }
    )
    assert event.type_ is types.KeySpendLimitEventType.KEY_SPEND_LIMIT_EXCEEDED
    assert event.key.action is types.KeySpendLimitEventKeyAction.PAUSE_SANDBOXES


def test_public_methods_name_their_types() -> None:
    """No public method of a resource group returns Any or a page of Any."""
    found: list[str] = []
    for client_class in (meadow.Meadow, meadow.AsyncMeadow):
        client = client_class(api_key=API_KEY)
        groups = [group for name, group in vars(client).items() if hasattr(group, "_client")]
        assert len(groups) == 22
        for resource in map(type, groups):
            for name, fn in inspect.getmembers(resource, inspect.isfunction):
                if name.startswith("_"):
                    continue
                annotation = str(inspect.signature(fn).return_annotation)
                if annotation == "Any" or "[Any]" in annotation:
                    found.append(f"{resource.__name__}.{name} -> {annotation}")
    assert found == []


def test_a_list_answer_without_data_is_an_empty_page() -> None:
    page = client_for(Recorder(reply(200, {"object": "list"}))).projects.list()
    assert page.data == [] and list(page) == []


def test_the_sandbox_handle_has_a_property_for_every_model_field() -> None:
    fields = {f.name for f in attrs.fields(SandboxObject)} - {"_request_id"}
    for handle in (Sandbox, AsyncSandbox):
        missing = sorted(
            name for name in fields if not isinstance(inspect.getattr_static(handle, name, None), property)
        )
        assert missing == [], handle.__name__


def test_the_sandbox_handle_still_reads_unknown_fields() -> None:
    body = {**fixture("sandbox_running.json"), "sandbox_health": "ok"}
    sandbox = client_for(Recorder(reply(200, body))).sandboxes.get(SANDBOX)
    assert sandbox.additional_properties["sandbox_health"] == "ok"
    assert sandbox.resources.cpu == 2


CONSUMER = textwrap.dedent(
    """
    from meadow import Meadow

    client = Meadow(api_key="mdw_x")
    key = client.keys.create(project_id="prj_1")
    secret: int = key.secret
    client.keys.update("key_1", max_tokenz=1)
    sandbox = client.sandboxes.get("sbx_1")
    sandbox.statuz
    page = client.images.list()
    image_id: int = page.data[0].id
    """
)


def test_a_type_checker_catches_misspelt_fields_and_wrong_types(tmp_path: Path) -> None:
    mypy_api = pytest.importorskip("mypy.api")
    path = tmp_path / "consumer.py"
    path.write_text(CONSUMER, encoding="utf-8")
    out, _, status = mypy_api.run(
        [str(path), "--strict", "--no-incremental", "--cache-dir", str(tmp_path / ".mypy"), "--python-version", "3.11"]
    )
    assert status == 1, out
    lines = {int(m.group(1)) for m in re.finditer(r"consumer\.py:(\d+): error", out)}
    assert lines == {6, 7, 9, 11}, out


# The sandbox wait deadline


class Clock:
    """A fake monotonic clock that moves only when the code under test sleeps."""

    def __init__(self) -> None:
        self.now = 1000.0
        self.slept: list[float] = []

    def monotonic(self) -> float:
        return self.now

    def sleep(self, seconds: float) -> None:
        self.slept.append(seconds)
        self.now += seconds

    async def asleep(self, seconds: float) -> None:
        self.sleep(seconds)


@pytest.fixture
def clock(monkeypatch: pytest.MonkeyPatch) -> Clock:
    fake = Clock()
    monkeypatch.setattr("meadow._sync_api.time.monotonic", fake.monotonic)
    monkeypatch.setattr("meadow._sync_api.time.sleep", fake.sleep)
    monkeypatch.setattr("meadow._async_api.asyncio.sleep", fake.asleep)
    return fake


def creating() -> httpx.Response:
    return reply(200, {**fixture("sandbox_running.json"), "status": "creating"})


def read_timeouts(recorder: Recorder) -> list[float]:
    return [request.extensions["timeout"]["read"] for request in recorder.requests]


async def _wait(make: Any, recorder: Recorder, **options: Any) -> Any:
    client = make(recorder)
    sandbox = client.sandboxes.get(SANDBOX)
    if inspect.isawaitable(sandbox):
        sandbox = await sandbox
        return await sandbox.wait_running(**options)
    return sandbox.wait_running(**options)


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_a_wait_never_sleeps_or_polls_past_its_timeout(clock: Clock, make: Any) -> None:
    recorder = Recorder(*[creating() for _ in range(10)])
    with pytest.raises(meadow.MeadowError, match="still creating after the wait ended"):
        await _wait(make, recorder, timeout=5, interval=2)
    assert sum(clock.slept) == pytest.approx(5)
    assert clock.slept == [2, 2, 1]
    # The first read is the get; each poll after it is bounded by what is left.
    assert read_timeouts(recorder)[1:] == pytest.approx([3, 1])


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_a_sandbox_ready_after_the_deadline_is_not_a_success(clock: Clock, make: Any) -> None:
    recorder = Recorder(creating(), reply(200, fixture("sandbox_running.json")))
    with pytest.raises(meadow.MeadowError, match="after the wait ended"):
        await _wait(make, recorder, timeout=3, interval=10)
    assert clock.slept == [3]
    assert len(recorder.requests) == 1


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_a_stalled_poll_ends_the_wait(clock: Clock, make: Any) -> None:
    stall = httpx.ReadTimeout("stalled")
    recorder = Recorder(creating(), stall, stall, stall)
    with pytest.raises(meadow.MeadowError, match="after the wait ended") as caught:
        await _wait(make, recorder, timeout=5, interval=1)
    assert not isinstance(caught.value, meadow.APITimeoutError)
    assert read_timeouts(recorder)[1] == pytest.approx(4)


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_a_long_wait_keeps_the_client_timeout_per_poll(clock: Clock, make: Any) -> None:
    recorder = Recorder(creating(), reply(200, fixture("sandbox_running.json")))
    sandbox = await _wait(make, recorder, timeout=600, interval=2)
    assert sandbox.status == "running"
    assert read_timeouts(recorder)[1] == pytest.approx(60)


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_the_sandboxes_resource_waits_too(clock: Clock, make: Any) -> None:
    recorder = Recorder(creating(), creating(), reply(200, fixture("sandbox_running.json")))
    client = make(recorder)
    sandbox = client.sandboxes.wait_running(SANDBOX, timeout=10, interval=1)
    if inspect.isawaitable(sandbox):
        sandbox = await sandbox
    assert isinstance(sandbox, Sandbox | AsyncSandbox)
    assert sandbox.status == "running"
    assert clock.slept == [1, 1]
    assert [r.url.path for r in recorder.requests] == [f"/v1/sandboxes/{SANDBOX}"] * 3


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_the_resource_wait_bounds_its_first_read(clock: Clock, make: Any) -> None:
    stall = httpx.ReadTimeout("stalled")
    recorder = Recorder(stall, stall, stall)
    client = make(recorder)
    with pytest.raises(meadow.MeadowError, match="still creating after the wait ended") as caught:
        result = client.sandboxes.wait_running(SANDBOX, timeout=5)
        if inspect.isawaitable(result):
            await result
    assert not isinstance(caught.value, meadow.APITimeoutError)
    assert read_timeouts(recorder)[0] == pytest.approx(5)


@pytest.mark.parametrize("make", [client_for, async_client_for], ids=["sync", "async"])
async def test_a_sandbox_handle_starts_a_background_command(make: Any) -> None:
    started = {"id": "exec_0000000000000000000000e1", "object": "exec", "status": "running", "command": "sleep 5"}
    recorder = Recorder(reply(200, fixture("sandbox_running.json")), reply(202, started))
    client = make(recorder)
    sandbox = client.sandboxes.get(SANDBOX)
    if inspect.isawaitable(sandbox):
        sandbox = await sandbox
    exec_ = sandbox.exec_background("sleep 5", idempotency_key="bg-1")
    if inspect.isawaitable(exec_):
        exec_ = await exec_
    assert exec_.id == "exec_0000000000000000000000e1"
    sent = recorder.requests[1]
    assert (sent.method, sent.url.path) == ("POST", f"/v1/sandboxes/{SANDBOX}/exec")
    assert json.loads(sent.content) == {"command": "sleep 5", "background": True}
    assert sent.headers["idempotency-key"] == "bg-1"


# Version


def test_the_package_version_has_one_value() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    assert meadow.__version__ == project["version"]
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    # Before the release the date is YYYY-MM-DD; release.yml refuses a tag
    # until it is a real date.
    heading = rf"^## \[{re.escape(project['version'])}\] - (\d{{4}}-\d\d-\d\d|YYYY-MM-DD)$"
    assert re.search(heading, changelog, re.M), "CHANGELOG.md needs a heading for this version"


def test_the_classifiers_name_every_version_ci_tests() -> None:
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    classifiers = {
        c.rsplit(" :: ", 1)[1] for c in project["classifiers"] if c.startswith("Programming Language :: Python :: 3.")
    }
    ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    matrix = set(re.findall(r'"(3\.\d+)"', re.search(r"python: \[([^\]]+)\]", ci).group(1)))  # type: ignore[union-attr]
    assert classifiers == matrix
    lowest = min(matrix, key=lambda v: int(v.split(".")[1]))
    assert project["requires-python"] == f">={lowest}"
    assert sys.version_info >= (3, int(lowest.split(".")[1]))
