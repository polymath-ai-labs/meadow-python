from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.user_api_key_list import UserAPIKeyList
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/user-api-keys",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UserAPIKeyList:
    if response.status_code == 200:
        response_200 = UserAPIKeyList.from_dict(response.json())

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
) -> Response[Error | UserAPIKeyList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | UserAPIKeyList]:
    """List your personal model provider API keys

     Lists only your own stored personal model provider API keys in this account,
    without secrets. No `x-meadow-project` header is required. Personal keys follow
    you across every project you can access in this account and are never visible
    to teammates or account admins.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UserAPIKeyList]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | UserAPIKeyList | None:
    """List your personal model provider API keys

     Lists only your own stored personal model provider API keys in this account,
    without secrets. No `x-meadow-project` header is required. Personal keys follow
    you across every project you can access in this account and are never visible
    to teammates or account admins.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UserAPIKeyList
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | UserAPIKeyList]:
    """List your personal model provider API keys

     Lists only your own stored personal model provider API keys in this account,
    without secrets. No `x-meadow-project` header is required. Personal keys follow
    you across every project you can access in this account and are never visible
    to teammates or account admins.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UserAPIKeyList]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | UserAPIKeyList | None:
    """List your personal model provider API keys

     Lists only your own stored personal model provider API keys in this account,
    without secrets. No `x-meadow-project` header is required. Personal keys follow
    you across every project you can access in this account and are never visible
    to teammates or account admins.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UserAPIKeyList
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
