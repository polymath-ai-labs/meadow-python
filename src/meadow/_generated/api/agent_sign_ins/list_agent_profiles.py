from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agent_profile_list import AgentProfileList
from ...models.error import Error
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/agent-profiles",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AgentProfileList | Error:
    if response.status_code == 200:
        response_200 = AgentProfileList.from_dict(response.json())

        return response_200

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
) -> Response[AgentProfileList | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[AgentProfileList | Error]:
    """List your personal agent harness profiles

     Lists only your own personal agent harness profiles in this account, default
    profile first and then alphabetical by name. No `x-meadow-project` header is
    required. Profiles are strictly private to their owner.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProfileList | Error]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> AgentProfileList | Error | None:
    """List your personal agent harness profiles

     Lists only your own personal agent harness profiles in this account, default
    profile first and then alphabetical by name. No `x-meadow-project` header is
    required. Profiles are strictly private to their owner.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProfileList | Error
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[AgentProfileList | Error]:
    """List your personal agent harness profiles

     Lists only your own personal agent harness profiles in this account, default
    profile first and then alphabetical by name. No `x-meadow-project` header is
    required. Profiles are strictly private to their owner.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProfileList | Error]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> AgentProfileList | Error | None:
    """List your personal agent harness profiles

     Lists only your own personal agent harness profiles in this account, default
    profile first and then alphabetical by name. No `x-meadow-project` header is
    required. Profiles are strictly private to their owner.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProfileList | Error
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
