from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agent import Agent
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    agent: Agent,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/agent-credentials/{agent}".format(
            agent=quote(str(agent), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent: Agent,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete your default user-level sign-in for an agent

     Deletes your stored sign-in named `default`. No `x-meadow-project` header is
    required. Use `DELETE /v1/agent-credentials/{agent}/{name}` for other names.
    Only the owning person (or a human-created API key they created with the `admin`
    scope) can delete it. Even an account admin or owner cannot delete another
    person's sign-in. New machines with this `agent` are refused once you store none.
    A machine still starting fails its attempt with a detail that says the sign-in
    is gone. Machines that already started keep their copy until they end. To end
    that login everywhere, sign out of it at the provider too.

    Returns 404 when you store no sign-in named `default` for the agent.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        agent=agent,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent: Agent,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete your default user-level sign-in for an agent

     Deletes your stored sign-in named `default`. No `x-meadow-project` header is
    required. Use `DELETE /v1/agent-credentials/{agent}/{name}` for other names.
    Only the owning person (or a human-created API key they created with the `admin`
    scope) can delete it. Even an account admin or owner cannot delete another
    person's sign-in. New machines with this `agent` are refused once you store none.
    A machine still starting fails its attempt with a detail that says the sign-in
    is gone. Machines that already started keep their copy until they end. To end
    that login everywhere, sign out of it at the provider too.

    Returns 404 when you store no sign-in named `default` for the agent.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        agent=agent,
        client=client,
    ).parsed


async def asyncio_detailed(
    agent: Agent,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete your default user-level sign-in for an agent

     Deletes your stored sign-in named `default`. No `x-meadow-project` header is
    required. Use `DELETE /v1/agent-credentials/{agent}/{name}` for other names.
    Only the owning person (or a human-created API key they created with the `admin`
    scope) can delete it. Even an account admin or owner cannot delete another
    person's sign-in. New machines with this `agent` are refused once you store none.
    A machine still starting fails its attempt with a detail that says the sign-in
    is gone. Machines that already started keep their copy until they end. To end
    that login everywhere, sign out of it at the provider too.

    Returns 404 when you store no sign-in named `default` for the agent.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        agent=agent,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent: Agent,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete your default user-level sign-in for an agent

     Deletes your stored sign-in named `default`. No `x-meadow-project` header is
    required. Use `DELETE /v1/agent-credentials/{agent}/{name}` for other names.
    Only the owning person (or a human-created API key they created with the `admin`
    scope) can delete it. Even an account admin or owner cannot delete another
    person's sign-in. New machines with this `agent` are refused once you store none.
    A machine still starting fails its attempt with a detail that says the sign-in
    is gone. Machines that already started keep their copy until they end. To end
    that login everywhere, sign out of it at the provider too.

    Returns 404 when you store no sign-in named `default` for the agent.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            agent=agent,
            client=client,
        )
    ).parsed
