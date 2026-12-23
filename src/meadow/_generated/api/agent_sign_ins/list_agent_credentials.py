from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agent_credential_list import AgentCredentialList
from ...models.error import Error
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/agent-credentials",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AgentCredentialList | Error:
    if response.status_code == 200:
        response_200 = AgentCredentialList.from_dict(response.json())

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
) -> Response[AgentCredentialList | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[AgentCredentialList | Error]:
    """List your stored coding agent sign-ins

     Returns only the caller's own user-level coding agent sign-ins in this account,
    sorted by agent and then name. No `x-meadow-project` header is required. Even an
    account admin or owner cannot list another person's personal sign-ins. The
    sign-in itself is never returned: `last4` shows the last four characters of the
    Codex or Antigravity refresh token or of the Claude Code token, so you can tell
    which login is stored.

    Scope: `admin` (for API keys), or any signed-in account member.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCredentialList | Error]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> AgentCredentialList | Error | None:
    """List your stored coding agent sign-ins

     Returns only the caller's own user-level coding agent sign-ins in this account,
    sorted by agent and then name. No `x-meadow-project` header is required. Even an
    account admin or owner cannot list another person's personal sign-ins. The
    sign-in itself is never returned: `last4` shows the last four characters of the
    Codex or Antigravity refresh token or of the Claude Code token, so you can tell
    which login is stored.

    Scope: `admin` (for API keys), or any signed-in account member.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCredentialList | Error
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[AgentCredentialList | Error]:
    """List your stored coding agent sign-ins

     Returns only the caller's own user-level coding agent sign-ins in this account,
    sorted by agent and then name. No `x-meadow-project` header is required. Even an
    account admin or owner cannot list another person's personal sign-ins. The
    sign-in itself is never returned: `last4` shows the last four characters of the
    Codex or Antigravity refresh token or of the Claude Code token, so you can tell
    which login is stored.

    Scope: `admin` (for API keys), or any signed-in account member.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCredentialList | Error]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> AgentCredentialList | Error | None:
    """List your stored coding agent sign-ins

     Returns only the caller's own user-level coding agent sign-ins in this account,
    sorted by agent and then name. No `x-meadow-project` header is required. Even an
    account admin or owner cannot list another person's personal sign-ins. The
    sign-in itself is never returned: `last4` shows the last four characters of the
    Codex or Antigravity refresh token or of the Claude Code token, so you can tell
    which login is stored.

    Scope: `admin` (for API keys), or any signed-in account member.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCredentialList | Error
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
