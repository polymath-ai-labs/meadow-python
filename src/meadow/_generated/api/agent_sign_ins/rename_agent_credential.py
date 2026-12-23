from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agent import Agent
from ...models.agent_credential import AgentCredential
from ...models.agent_credential_patch import AgentCredentialPatch
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    agent: Agent,
    name: str,
    *,
    body: AgentCredentialPatch,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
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
    body: AgentCredentialPatch,
) -> Response[AgentCredential | Error]:
    """Rename one of your stored coding agent sign-ins

     Renames one of your stored user-level coding agent sign-ins in place without
    changing its immutable id or re-encrypting its secret. No `x-meadow-project`
    header is required. Returns 404 when no sign-in with this name belongs to you
    (even if another person in the account uses that name). Returns 409 when the
    target name is already in use by another of your sign-ins for this agent, or
    when `expected_updated_at` does not match. Emits an `agent_credential.renamed`
    audit entry.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).
        name (str):
        body (AgentCredentialPatch): Rename a stored user-level coding agent sign-in in place.
            Unknown fields return 400.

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
    body: AgentCredentialPatch,
) -> AgentCredential | Error | None:
    """Rename one of your stored coding agent sign-ins

     Renames one of your stored user-level coding agent sign-ins in place without
    changing its immutable id or re-encrypting its secret. No `x-meadow-project`
    header is required. Returns 404 when no sign-in with this name belongs to you
    (even if another person in the account uses that name). Returns 409 when the
    target name is already in use by another of your sign-ins for this agent, or
    when `expected_updated_at` does not match. Emits an `agent_credential.renamed`
    audit entry.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).
        name (str):
        body (AgentCredentialPatch): Rename a stored user-level coding agent sign-in in place.
            Unknown fields return 400.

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
    body: AgentCredentialPatch,
) -> Response[AgentCredential | Error]:
    """Rename one of your stored coding agent sign-ins

     Renames one of your stored user-level coding agent sign-ins in place without
    changing its immutable id or re-encrypting its secret. No `x-meadow-project`
    header is required. Returns 404 when no sign-in with this name belongs to you
    (even if another person in the account uses that name). Returns 409 when the
    target name is already in use by another of your sign-ins for this agent, or
    when `expected_updated_at` does not match. Emits an `agent_credential.renamed`
    audit entry.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).
        name (str):
        body (AgentCredentialPatch): Rename a stored user-level coding agent sign-in in place.
            Unknown fields return 400.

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
    body: AgentCredentialPatch,
) -> AgentCredential | Error | None:
    """Rename one of your stored coding agent sign-ins

     Renames one of your stored user-level coding agent sign-ins in place without
    changing its immutable id or re-encrypting its secret. No `x-meadow-project`
    header is required. Returns 404 when no sign-in with this name belongs to you
    (even if another person in the account uses that name). Returns 409 when the
    target name is already in use by another of your sign-ins for this agent, or
    when `expected_updated_at` does not match. Emits an `agent_credential.renamed`
    audit entry.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).
        name (str):
        body (AgentCredentialPatch): Rename a stored user-level coding agent sign-in in place.
            Unknown fields return 400.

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
