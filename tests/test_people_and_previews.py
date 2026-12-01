"""The people, invites, project members, route preview, provider key check,
named provider keys, generation lookup, pricing and retention calls. Each case runs on the sync and the async
client and reads the request the fake server received: method, path, body,
and whether a credential was sent."""

from __future__ import annotations

import inspect
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
import yaml

import meadow
from meadow import types
from tests.conftest import API_KEY, Recorder, async_client_for, client_for, reply

SPEC = yaml.safe_load((Path(__file__).resolve().parent.parent / "openapi.yaml").read_text(encoding="utf-8"))
T0 = "2026-01-01T00:00:00Z"
PROJECT = "prj_0000000000000000000000p1"
USER = "usr_0000000000000000000000u1"
INVITE = "inv_0000000000000000000000v1"
GENERATION = "req_000000000000000000000138"
NAMED_KEY = {
    "provider": "anthropic",
    "id": "pk_00000000000000000000000000000001",
    "name": "batch",
    "position": 2,
    "disabled": False,
    "allowed_models": ["claude-haiku-4-5"],
    "last4": "a1B2",
    "project_id": PROJECT,
    "project_ids": [PROJECT],
    "verified_at": T0,
    "created_at": T0,
}
PROJECT_MEMBER = {"user_id": USER, "email": "grace@example.com", "added_at": T0}
MEMBER = {
    "user_id": USER,
    "email": "grace@example.com",
    "role": "admin",
    "created_at": T0,
    "invited_by": None,
    "last_seen_at": T0,
}
INVITE_BODY = {
    "id": INVITE,
    "email": "grace@example.com",
    "role": "member",
    "invited_by": USER,
    "created_at": T0,
    "expires_at": T0,
    "email_status": "sent",
    "email_sent_at": T0,
    "email_error": None,
}
MEMBERSHIP = {"account_id": "acc_0000000000000000000000c1", "account_name": "Engines", "role": "member"}
PREFERENCES = {"object": "user_preferences", "home_layout": {"modules": []}, "updated_at": None}


def example(operation_id: str, status: str) -> Any:
    """The first example the spec gives for an operation's answer."""
    for item in SPEC["paths"].values():
        for operation in item.values():
            if isinstance(operation, dict) and operation.get("operationId") == operation_id:
                content = operation["responses"][status]["content"]["application/json"]
                return next(iter(content["examples"].values()))["value"]
    raise KeyError(operation_id)


def listed(*items: Any) -> dict[str, Any]:
    return {"object": "list", "data": list(items)}


async def _call(client: Any, call: Callable[[Any], Any]) -> Any:
    result = call(client)
    return await result if inspect.isawaitable(result) else result


# (id, the call, status and body of the answer, method, path, body sent or
# None, credential sent, the model the call returns or None)
CASES: list[tuple[str, Callable[[Any], Any], int, Any, str, str, Any, bool, type | None]] = [
    (
        "sandboxes.preview_route",
        lambda c: c.sandboxes.preview_route(image="python:3.12-slim", resources={"cpu": 1, "memory_mb": 1024}),
        200,
        example("routeSandbox", "200"),
        "POST",
        "/v1/sandboxes/route",
        {"image": "python:3.12-slim", "resources": {"cpu": 1, "memory_mb": 1024}},
        True,
        types.SandboxRoute,
    ),
    (
        "provider_keys.verify",
        lambda c: c.provider_keys.verify("modal"),
        200,
        {"provider": "modal", "created_at": T0, "verified_at": T0},
        "POST",
        "/v1/provider-keys/modal/verify",
        None,
        True,
        types.ProviderKey,
    ),
    (
        "usage.get_pricing",
        lambda c: c.usage.get_pricing(),
        200,
        example("getPricing", "200"),
        "GET",
        "/v1/pricing",
        None,
        False,
        types.PricingTable,
    ),
    (
        "usage.get_retention",
        lambda c: c.usage.get_retention(),
        200,
        example("getRetention", "200"),
        "GET",
        "/v1/retention",
        None,
        True,
        types.Retention,
    ),
    (
        "provider_keys.set_key",
        lambda c: c.provider_keys.set_key(
            "anthropic", "batch", credentials={"api_key": "sk-0000"}, allowed_models=["claude-haiku-4-5"], position=2
        ),
        200,
        NAMED_KEY,
        "PUT",
        "/v1/provider-keys/anthropic/keys/batch",
        {"credentials": {"api_key": "sk-0000"}, "allowed_models": ["claude-haiku-4-5"], "position": 2},
        True,
        types.ProviderKey,
    ),
    (
        "provider_keys.update_key",
        lambda c: c.provider_keys.update_key("anthropic", "batch", new_name="team-a", disabled=True),
        200,
        {**NAMED_KEY, "name": "team-a", "disabled": True},
        "PATCH",
        "/v1/provider-keys/anthropic/keys/batch",
        {"name": "team-a", "disabled": True},
        True,
        types.ProviderKey,
    ),
    (
        "provider_keys.delete_key",
        lambda c: c.provider_keys.delete_key("anthropic", "batch"),
        204,
        None,
        "DELETE",
        "/v1/provider-keys/anthropic/keys/batch",
        None,
        True,
        None,
    ),
    (
        "provider_keys.verify_key",
        lambda c: c.provider_keys.verify_key("anthropic", "batch"),
        200,
        NAMED_KEY,
        "POST",
        "/v1/provider-keys/anthropic/keys/batch/verify",
        None,
        True,
        types.ProviderKey,
    ),
    (
        "provider_keys.reorder",
        lambda c: c.provider_keys.reorder("anthropic", ["batch", "default"]),
        200,
        {"object": "list", "has_more": False, "data": [{**NAMED_KEY, "position": 1}]},
        "PUT",
        "/v1/provider-keys/anthropic/order",
        {"order": ["batch", "default"]},
        True,
        None,
    ),
    (
        "provider_keys.copy",
        lambda c: c.provider_keys.copy(PROJECT, ["pk_00000000000000000000000000000001"]),
        200,
        {"object": "list", "has_more": False, "data": [NAMED_KEY]},
        "POST",
        f"/v1/projects/{PROJECT}/provider-keys/copy",
        {"key_ids": ["pk_00000000000000000000000000000001"]},
        True,
        None,
    ),
    (
        "usage.get_generation",
        lambda c: c.usage.get_generation(GENERATION),
        200,
        example("getGeneration", "200"),
        "GET",
        "/v1/generation",
        None,
        True,
        types.Generation,
    ),
    (
        "projects.list_members",
        lambda c: c.projects.list_members(PROJECT),
        200,
        listed(PROJECT_MEMBER),
        "GET",
        f"/v1/projects/{PROJECT}/members",
        None,
        True,
        None,
    ),
    (
        "projects.add_member",
        lambda c: c.projects.add_member(PROJECT, USER),
        200,
        PROJECT_MEMBER,
        "PUT",
        f"/v1/projects/{PROJECT}/members/{USER}",
        None,
        True,
        types.ProjectMember,
    ),
    (
        "projects.remove_member",
        lambda c: c.projects.remove_member(PROJECT, USER),
        204,
        None,
        "DELETE",
        f"/v1/projects/{PROJECT}/members/{USER}",
        None,
        True,
        None,
    ),
    (
        "members.list",
        lambda c: c.members.list(),
        200,
        example("listMembers", "200"),
        "GET",
        "/v1/members",
        None,
        True,
        None,
    ),
    (
        "members.update",
        lambda c: c.members.update(USER, role="admin"),
        200,
        MEMBER,
        "PATCH",
        f"/v1/members/{USER}",
        {"role": "admin"},
        True,
        types.Member,
    ),
    (
        "members.remove",
        lambda c: c.members.remove(USER),
        204,
        None,
        "DELETE",
        f"/v1/members/{USER}",
        None,
        True,
        None,
    ),
    (
        "invites.list",
        lambda c: c.invites.list(),
        200,
        listed(INVITE_BODY),
        "GET",
        "/v1/invites",
        None,
        True,
        None,
    ),
    (
        "invites.create",
        lambda c: c.invites.create(email="grace@example.com", role="member"),
        201,
        INVITE_BODY,
        "POST",
        "/v1/invites",
        {"email": "grace@example.com", "role": "member"},
        True,
        types.Invite,
    ),
    (
        "invites.revoke",
        lambda c: c.invites.revoke(INVITE),
        204,
        None,
        "DELETE",
        f"/v1/invites/{INVITE}",
        None,
        True,
        None,
    ),
    (
        "invites.resend",
        lambda c: c.invites.resend(INVITE),
        200,
        example("resendInvite", "200"),
        "POST",
        f"/v1/invites/{INVITE}/resend",
        None,
        True,
        types.Invite,
    ),
    (
        "invites.accept",
        lambda c: c.invites.accept(INVITE),
        200,
        MEMBERSHIP,
        "POST",
        f"/v1/invites/{INVITE}/accept",
        None,
        True,
        types.Membership,
    ),
    (
        "invites.get_link",
        lambda c: c.invites.get_link(INVITE),
        200,
        example("getInviteLink", "200"),
        "GET",
        f"/v1/invite-links/{INVITE}",
        None,
        False,
        types.InviteLink,
    ),
    (
        "me.get",
        lambda c: c.me.get(),
        200,
        example("getMe", "200"),
        "GET",
        "/v1/me",
        None,
        True,
        types.Me,
    ),
    (
        "me.get_preferences",
        lambda c: c.me.get_preferences(),
        200,
        PREFERENCES,
        "GET",
        "/v1/me/preferences",
        None,
        True,
        types.UserPreferences,
    ),
    (
        "me.set_preferences",
        lambda c: c.me.set_preferences(home_layout={"modules": []}),
        200,
        PREFERENCES,
        "PUT",
        "/v1/me/preferences",
        {"home_layout": {"modules": []}},
        True,
        types.UserPreferences,
    ),
    (
        "access_requests.create",
        lambda c: c.access_requests.create(
            email="ada@example.com",
            name="Ada",
            company="Analytical Engines",
            use_case="Agents that run tests in sandboxes",
            needs="both",
        ),
        202,
        {"status": "received"},
        "POST",
        "/v1/access-requests",
        {
            "email": "ada@example.com",
            "name": "Ada",
            "company": "Analytical Engines",
            "use_case": "Agents that run tests in sandboxes",
            "needs": "both",
        },
        False,
        types.AccessRequestReceived,
    ),
]


@pytest.mark.parametrize(
    ("call", "status", "answer", "method", "path", "body", "auth", "model"),
    [case[1:] for case in CASES],
    ids=[case[0] for case in CASES],
)
async def test_each_call_sends_its_request_and_reads_the_answer(
    call: Callable[[Any], Any],
    status: int,
    answer: Any,
    method: str,
    path: str,
    body: Any,
    auth: bool,
    model: type | None,
) -> None:
    for make in (client_for, async_client_for):
        recorder = Recorder(reply(status, answer))
        result = await _call(make(recorder), call)
        request = recorder.requests[0]
        assert (request.method, request.url.path) == (method, path)
        if body is None:
            assert request.content == b""
        else:
            assert json.loads(request.content) == body
        if auth:
            assert request.headers["authorization"] == f"Bearer {API_KEY}"
        else:
            assert "authorization" not in request.headers
        if model is not None:
            assert isinstance(result, model)
            assert result._request_id == "req_000000000000000000000001"
        elif status == 204:
            assert result is None


@pytest.mark.parametrize(
    ("call", "answer", "field"),
    [
        (lambda c: c.projects.list_members(PROJECT), listed(PROJECT_MEMBER), "user_id"),
        (lambda c: c.members.list(), listed(MEMBER), "role"),
        (lambda c: c.invites.list(), listed(INVITE_BODY), "id"),
    ],
    ids=["project members", "members", "invites"],
)
async def test_the_unpaginated_lists_are_one_page(call: Callable[[Any], Any], answer: Any, field: str) -> None:
    for make in (client_for, async_client_for):
        page = await _call(make(Recorder(reply(200, answer))), call)
        assert page.has_more is False and page.has_next_page() is False
        assert getattr(page.data[0], field) == answer["data"][0][field]
        assert page._request_id == "req_000000000000000000000001"


def test_a_route_preview_takes_the_create_fields_and_extra_body() -> None:
    recorder = Recorder(reply(200, example("routeSandbox", "200")))
    route = client_for(recorder).sandboxes.preview_route(
        image="alpine", env={}, labels={}, provider={"order": ["modal"]}, extra_body={"new_field": 1}
    )
    assert json.loads(recorder.requests[0].content) == {
        "image": "alpine",
        "provider": {"order": ["modal"]},
        "new_field": 1,
    }
    assert route.object_ == "sandbox_route"
    assert isinstance(route.candidates, list)


@pytest.mark.parametrize(
    ("call", "body"),
    [
        (lambda c: c.provider_keys.update_key("openai", "a"), {}),
        (
            lambda c: c.provider_keys.update_key("openai", "a", project_ids=None, allowed_models=None),
            {"allowed_models": None},
        ),
        (
            lambda c: c.provider_keys.update_key("openai", "a", project_ids=["prj_1"], position=1, disabled=False),
            {"project_ids": ["prj_1"], "position": 1, "disabled": False},
        ),
        (
            lambda c: c.provider_keys.set_key("openai", "a", credentials={"api_key": "k"}, allowed_models=None),
            {"credentials": {"api_key": "k"}, "allowed_models": None},
        ),
        (
            lambda c: c.provider_keys.set_key("openai", "a", credentials={"api_key": "k"}, project_ids=("prj_1",)),
            {"credentials": {"api_key": "k"}, "project_ids": ["prj_1"]},
        ),
        (
            lambda c: c.provider_keys.set_key("openai", "a", credentials={"api_key": "k"}, project_ids=None),
            {"credentials": {"api_key": "k"}},
        ),
        (
            lambda c: c.provider_keys.set_key("openai", "a", credentials={"api_key": "k"}, project_id="prj_1"),
            {"credentials": {"api_key": "k"}, "project_id": "prj_1"},
        ),
    ],
    ids=[
        "update nothing",
        "update models to null",
        "update values",
        "set_key null models",
        "set_key projects",
        "set_key projects None not sent",
        "set_key project",
    ],
)
async def test_a_named_key_call_sends_only_what_was_passed(call: Callable[[Any], Any], body: Any) -> None:
    for make in (client_for, async_client_for):
        recorder = Recorder(reply(200, NAMED_KEY))
        await _call(make(recorder), call)
        assert json.loads(recorder.requests[0].content) == body


async def test_a_reorder_returns_the_keys_as_one_page() -> None:
    answer = {
        "object": "list",
        "has_more": False,
        "data": [{**NAMED_KEY, "position": 1}, {**NAMED_KEY, "name": "default"}],
    }
    for make in (client_for, async_client_for):
        page = await _call(
            make(Recorder(reply(200, answer))), lambda c: c.provider_keys.reorder("anthropic", ("batch", "default"))
        )
        assert [key.name for key in page.data] == ["batch", "default"]
        assert page.has_next_page() is False
        assert page._request_id == "req_000000000000000000000001"


def test_a_listed_provider_can_have_several_named_keys() -> None:
    answer = {"object": "list", "has_more": False, "data": [NAMED_KEY, {**NAMED_KEY, "name": "default", "position": 1}]}
    page = client_for(Recorder(reply(200, answer))).provider_keys.list()
    assert [(str(k.provider), k.name, k.position) for k in page.data] == [
        ("anthropic", "batch", 2),
        ("anthropic", "default", 1),
    ]


def test_an_unknown_named_key_raises_not_found() -> None:
    error = {"error": {"type": "not_found", "code": "provider_key_not_found", "message": "no such key"}}
    with pytest.raises(meadow.NotFoundError):
        client_for(Recorder(reply(404, error))).provider_keys.verify_key("anthropic", "nope")


async def test_a_generation_is_looked_up_by_id_in_the_query() -> None:
    answer = example("getGeneration", "200")
    for make in (client_for, async_client_for):
        recorder = Recorder(reply(200, answer))
        generation = await _call(make(recorder), lambda c: c.usage.get_generation("chatcmpl-0000 a/b"))
        request = recorder.requests[0]
        assert request.url.path == "/v1/generation"
        assert dict(request.url.params) == {"id": "chatcmpl-0000 a/b"}
        assert generation.id == answer["data"]["id"]
        assert generation.provider_name == "anthropic"
        assert generation.total_cost == answer["data"]["total_cost"]
        assert generation.is_byok is True
        assert generation.error_code is None


def test_an_unknown_generation_raises_not_found() -> None:
    error = {
        "error": {"type": "not_found", "code": "generation_not_found", "message": "generation not found"},
        "request_id": "req_000000000000000000000002",
    }
    with pytest.raises(meadow.NotFoundError) as caught:
        client_for(Recorder(reply(404, error))).usage.get_generation(GENERATION)
    assert caught.value.code == "generation_not_found"


def test_a_session_only_call_shows_the_server_s_refusal() -> None:
    error = {
        "error": {"type": "permission_error", "code": "scope_missing", "message": "this route needs a session"},
        "request_id": "req_000000000000000000000002",
    }
    with pytest.raises(meadow.PermissionDeniedError) as caught:
        client_for(Recorder(reply(403, error))).members.list()
    assert caught.value.code == "scope_missing"


@pytest.mark.parametrize(
    "call",
    [
        lambda c: c.members.update("../keys", role="admin"),
        lambda c: c.invites.get_link("a/b"),
        lambda c: c.projects.add_member(PROJECT, "u%2Fx"),
        lambda c: c.provider_keys.verify("nope"),
        lambda c: c.provider_keys.delete_key("anthropic", "a/b"),
        lambda c: c.provider_keys.verify_key("anthropic", ".."),
        lambda c: c.provider_keys.reorder("nope", ["a"]),
    ],
    ids=["member", "invite link", "project member", "provider", "key name", "dot key name", "reorder provider"],
)
async def test_an_id_that_could_reach_another_route_is_refused(call: Callable[[Any], Any]) -> None:
    for make in (client_for, async_client_for):
        recorder = Recorder()
        with pytest.raises(meadow.MeadowError, match="invalid id"):
            await _call(make(recorder), call)
        assert recorder.requests == []
