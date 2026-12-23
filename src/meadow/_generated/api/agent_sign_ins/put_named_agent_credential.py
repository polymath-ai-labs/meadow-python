from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agent import Agent
from ...models.agent_credential import AgentCredential
from ...models.agent_credential_put import AgentCredentialPut
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    agent: Agent,
    name: str,
    *,
    body: AgentCredentialPut,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/agent-credentials/{agent}/{name}".format(
            agent=quote(str(agent), safe=""),
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AgentCredential | Error:
    if response.status_code == 200:
        response_200 = AgentCredential.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AgentCredential | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent: Agent,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: AgentCredentialPut,
) -> Response[AgentCredential | Error]:
    """Store or replace one named user-level sign-in for an agent

     Stores your personal sign-in under `name`, encrypted, in place of any earlier
    one with that name. No `x-meadow-project` header is required. Once stored, you
    can use it across every project you belong to in this account. Meadow never
    returns it. Each person can store up to 20 `claude-code` sign-ins, up to 20
    `codex` sign-ins, and at most 1 `antigravity` sign-in per account; one more
    returns 400 `agent_sign_in_limit_reached`. A sign-in belongs strictly to the
    person who stores it: the signed-in person, or the person who created the
    calling key. A key no person created, such as one minted by another key, gets
    403 `agent_sign_in_not_yours`.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).
        name (str):
        body (AgentCredentialPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCredential | Error]
    """

    kwargs = _get_kwargs(
        agent=agent,
        name=name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent: Agent,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: AgentCredentialPut,
) -> AgentCredential | Error | None:
    """Store or replace one named user-level sign-in for an agent

     Stores your personal sign-in under `name`, encrypted, in place of any earlier
    one with that name. No `x-meadow-project` header is required. Once stored, you
    can use it across every project you belong to in this account. Meadow never
    returns it. Each person can store up to 20 `claude-code` sign-ins, up to 20
    `codex` sign-ins, and at most 1 `antigravity` sign-in per account; one more
    returns 400 `agent_sign_in_limit_reached`. A sign-in belongs strictly to the
    person who stores it: the signed-in person, or the person who created the
    calling key. A key no person created, such as one minted by another key, gets
    403 `agent_sign_in_not_yours`.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).
        name (str):
        body (AgentCredentialPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCredential | Error
    """

    return sync_detailed(
        agent=agent,
        name=name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    agent: Agent,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: AgentCredentialPut,
) -> Response[AgentCredential | Error]:
    """Store or replace one named user-level sign-in for an agent

     Stores your personal sign-in under `name`, encrypted, in place of any earlier
    one with that name. No `x-meadow-project` header is required. Once stored, you
    can use it across every project you belong to in this account. Meadow never
    returns it. Each person can store up to 20 `claude-code` sign-ins, up to 20
    `codex` sign-ins, and at most 1 `antigravity` sign-in per account; one more
    returns 400 `agent_sign_in_limit_reached`. A sign-in belongs strictly to the
    person who stores it: the signed-in person, or the person who created the
    calling key. A key no person created, such as one minted by another key, gets
    403 `agent_sign_in_not_yours`.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).
        name (str):
        body (AgentCredentialPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCredential | Error]
    """

    kwargs = _get_kwargs(
        agent=agent,
        name=name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent: Agent,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: AgentCredentialPut,
) -> AgentCredential | Error | None:
    """Store or replace one named user-level sign-in for an agent

     Stores your personal sign-in under `name`, encrypted, in place of any earlier
    one with that name. No `x-meadow-project` header is required. Once stored, you
    can use it across every project you belong to in this account. Meadow never
    returns it. Each person can store up to 20 `claude-code` sign-ins, up to 20
    `codex` sign-ins, and at most 1 `antigravity` sign-in per account; one more
    returns 400 `agent_sign_in_limit_reached`. A sign-in belongs strictly to the
    person who stores it: the signed-in person, or the person who created the
    calling key. A key no person created, such as one minted by another key, gets
    403 `agent_sign_in_not_yours`.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).
        name (str):
        body (AgentCredentialPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCredential | Error
    """

    return (
        await asyncio_detailed(
            agent=agent,
            name=name,
            client=client,
            body=body,
        )
    ).parsed
