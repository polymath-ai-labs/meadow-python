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

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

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
    """Store or replace one named sign-in for an agent

     Stores the sign-in under `name`, encrypted, in place of any earlier one with
    that name. Meadow never returns it. A project stores up to 20 `claude-code`
    sign-ins and up to 20 `antigravity` sign-ins (at most 1 `antigravity` sign-in
    per person per project); one more returns 400 `agent_sign_in_limit_reached`.
    A `claude-code` or `antigravity` sign-in belongs to the person who stores it:
    the signed-in person, or the person who created the calling key. A key no
    person created, such as one minted by another key, gets 403
    `agent_sign_in_not_yours`, and so does a store over a name another person's
    sign-in holds. A `codex` sign-in takes only the name `default`, and this route
    then does the same as `PUT /v1/agent-credentials/codex`.

    For `claude-code`, run `claude setup-token` on your own machine, sign in with
    the Claude account this sign-in is for, and send the token it prints as
    `credential`. For `antigravity`, sign in with
    `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1 agy` in a fresh home and send the
    resulting `antigravity-oauth-token` JSON file as `credential`. Meadow checks
    shape only and does not call the provider to verify it.

    Scope: `admin`.

    Args:
        agent (Agent): A coding agent whose sign-in a project can store. `codex` is the OpenAI
            Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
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
    """Store or replace one named sign-in for an agent

     Stores the sign-in under `name`, encrypted, in place of any earlier one with
    that name. Meadow never returns it. A project stores up to 20 `claude-code`
    sign-ins and up to 20 `antigravity` sign-ins (at most 1 `antigravity` sign-in
    per person per project); one more returns 400 `agent_sign_in_limit_reached`.
    A `claude-code` or `antigravity` sign-in belongs to the person who stores it:
    the signed-in person, or the person who created the calling key. A key no
    person created, such as one minted by another key, gets 403
    `agent_sign_in_not_yours`, and so does a store over a name another person's
    sign-in holds. A `codex` sign-in takes only the name `default`, and this route
    then does the same as `PUT /v1/agent-credentials/codex`.

    For `claude-code`, run `claude setup-token` on your own machine, sign in with
    the Claude account this sign-in is for, and send the token it prints as
    `credential`. For `antigravity`, sign in with
    `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1 agy` in a fresh home and send the
    resulting `antigravity-oauth-token` JSON file as `credential`. Meadow checks
    shape only and does not call the provider to verify it.

    Scope: `admin`.

    Args:
        agent (Agent): A coding agent whose sign-in a project can store. `codex` is the OpenAI
            Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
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
    """Store or replace one named sign-in for an agent

     Stores the sign-in under `name`, encrypted, in place of any earlier one with
    that name. Meadow never returns it. A project stores up to 20 `claude-code`
    sign-ins and up to 20 `antigravity` sign-ins (at most 1 `antigravity` sign-in
    per person per project); one more returns 400 `agent_sign_in_limit_reached`.
    A `claude-code` or `antigravity` sign-in belongs to the person who stores it:
    the signed-in person, or the person who created the calling key. A key no
    person created, such as one minted by another key, gets 403
    `agent_sign_in_not_yours`, and so does a store over a name another person's
    sign-in holds. A `codex` sign-in takes only the name `default`, and this route
    then does the same as `PUT /v1/agent-credentials/codex`.

    For `claude-code`, run `claude setup-token` on your own machine, sign in with
    the Claude account this sign-in is for, and send the token it prints as
    `credential`. For `antigravity`, sign in with
    `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1 agy` in a fresh home and send the
    resulting `antigravity-oauth-token` JSON file as `credential`. Meadow checks
    shape only and does not call the provider to verify it.

    Scope: `admin`.

    Args:
        agent (Agent): A coding agent whose sign-in a project can store. `codex` is the OpenAI
            Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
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
    """Store or replace one named sign-in for an agent

     Stores the sign-in under `name`, encrypted, in place of any earlier one with
    that name. Meadow never returns it. A project stores up to 20 `claude-code`
    sign-ins and up to 20 `antigravity` sign-ins (at most 1 `antigravity` sign-in
    per person per project); one more returns 400 `agent_sign_in_limit_reached`.
    A `claude-code` or `antigravity` sign-in belongs to the person who stores it:
    the signed-in person, or the person who created the calling key. A key no
    person created, such as one minted by another key, gets 403
    `agent_sign_in_not_yours`, and so does a store over a name another person's
    sign-in holds. A `codex` sign-in takes only the name `default`, and this route
    then does the same as `PUT /v1/agent-credentials/codex`.

    For `claude-code`, run `claude setup-token` on your own machine, sign in with
    the Claude account this sign-in is for, and send the token it prints as
    `credential`. For `antigravity`, sign in with
    `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1 agy` in a fresh home and send the
    resulting `antigravity-oauth-token` JSON file as `credential`. Meadow checks
    shape only and does not call the provider to verify it.

    Scope: `admin`.

    Args:
        agent (Agent): A coding agent whose sign-in a project can store. `codex` is the OpenAI
            Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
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
