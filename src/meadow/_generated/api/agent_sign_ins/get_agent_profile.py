from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agent_profile import AgentProfile
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    profile: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/agent-profiles/{profile}".format(
            profile=quote(str(profile), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AgentProfile | Error:
    if response.status_code == 200:
        response_200 = AgentProfile.from_dict(response.json())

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
) -> Response[AgentProfile | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    profile: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AgentProfile | Error]:
    """Read one of your personal agent harness profiles

     Returns one of your personal agent harness profiles by name. Returns 404 when
    no profile with this name belongs to you. No `x-meadow-project` header is required.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        profile (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProfile | Error]
    """

    kwargs = _get_kwargs(
        profile=profile,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    profile: str,
    *,
    client: AuthenticatedClient | Client,
) -> AgentProfile | Error | None:
    """Read one of your personal agent harness profiles

     Returns one of your personal agent harness profiles by name. Returns 404 when
    no profile with this name belongs to you. No `x-meadow-project` header is required.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        profile (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProfile | Error
    """

    return sync_detailed(
        profile=profile,
        client=client,
    ).parsed


async def asyncio_detailed(
    profile: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[AgentProfile | Error]:
    """Read one of your personal agent harness profiles

     Returns one of your personal agent harness profiles by name. Returns 404 when
    no profile with this name belongs to you. No `x-meadow-project` header is required.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        profile (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProfile | Error]
    """

    kwargs = _get_kwargs(
        profile=profile,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    profile: str,
    *,
    client: AuthenticatedClient | Client,
) -> AgentProfile | Error | None:
    """Read one of your personal agent harness profiles

     Returns one of your personal agent harness profiles by name. Returns 404 when
    no profile with this name belongs to you. No `x-meadow-project` header is required.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        profile (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProfile | Error
    """

    return (
        await asyncio_detailed(
            profile=profile,
            client=client,
        )
    ).parsed
