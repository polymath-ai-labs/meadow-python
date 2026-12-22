from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.personal_api_key_provider import PersonalAPIKeyProvider
from ...models.user_api_key import UserAPIKey
from ...models.user_api_key_put import UserAPIKeyPut
from ...types import Response


def _get_kwargs(
    provider: PersonalAPIKeyProvider,
    name: str,
    *,
    body: UserAPIKeyPut,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/user-api-keys/{provider}/{name}".format(
            provider=quote(str(provider), safe=""),
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UserAPIKey:
    if response.status_code == 200:
        response_200 = UserAPIKey.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | UserAPIKey]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider: PersonalAPIKeyProvider,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: UserAPIKeyPut,
) -> Response[Error | UserAPIKey]:
    """Store or replace one named personal API key for a provider

     Stores your encrypted personal API key under `name` for `provider`, in place
    of any earlier key with that name. No `x-meadow-project` header is required.
    Meadow never returns the secret. Each person can store up to 50 personal API
    keys per account.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        provider (PersonalAPIKeyProvider): Model provider slug supported for personal user API
            keys.
        name (str):
        body (UserAPIKeyPut): Store or replace a personal model provider API key. Unknown fields
            return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UserAPIKey]
    """

    kwargs = _get_kwargs(
        provider=provider,
        name=name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider: PersonalAPIKeyProvider,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: UserAPIKeyPut,
) -> Error | UserAPIKey | None:
    """Store or replace one named personal API key for a provider

     Stores your encrypted personal API key under `name` for `provider`, in place
    of any earlier key with that name. No `x-meadow-project` header is required.
    Meadow never returns the secret. Each person can store up to 50 personal API
    keys per account.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        provider (PersonalAPIKeyProvider): Model provider slug supported for personal user API
            keys.
        name (str):
        body (UserAPIKeyPut): Store or replace a personal model provider API key. Unknown fields
            return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UserAPIKey
    """

    return sync_detailed(
        provider=provider,
        name=name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    provider: PersonalAPIKeyProvider,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: UserAPIKeyPut,
) -> Response[Error | UserAPIKey]:
    """Store or replace one named personal API key for a provider

     Stores your encrypted personal API key under `name` for `provider`, in place
    of any earlier key with that name. No `x-meadow-project` header is required.
    Meadow never returns the secret. Each person can store up to 50 personal API
    keys per account.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        provider (PersonalAPIKeyProvider): Model provider slug supported for personal user API
            keys.
        name (str):
        body (UserAPIKeyPut): Store or replace a personal model provider API key. Unknown fields
            return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UserAPIKey]
    """

    kwargs = _get_kwargs(
        provider=provider,
        name=name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider: PersonalAPIKeyProvider,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: UserAPIKeyPut,
) -> Error | UserAPIKey | None:
    """Store or replace one named personal API key for a provider

     Stores your encrypted personal API key under `name` for `provider`, in place
    of any earlier key with that name. No `x-meadow-project` header is required.
    Meadow never returns the secret. Each person can store up to 50 personal API
    keys per account.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        provider (PersonalAPIKeyProvider): Model provider slug supported for personal user API
            keys.
        name (str):
        body (UserAPIKeyPut): Store or replace a personal model provider API key. Unknown fields
            return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UserAPIKey
    """

    return (
        await asyncio_detailed(
            provider=provider,
            name=name,
            client=client,
            body=body,
        )
    ).parsed
