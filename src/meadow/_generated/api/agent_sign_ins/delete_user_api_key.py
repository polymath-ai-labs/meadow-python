from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.personal_api_key_provider import PersonalAPIKeyProvider
from ...types import Response


def _get_kwargs(
    provider: PersonalAPIKeyProvider,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/user-api-keys/{provider}".format(
            provider=quote(str(provider), safe=""),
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
    provider: PersonalAPIKeyProvider,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete your default personal API key for a provider

     Delete the saved key named `default` for `provider` from Meadow. If the key
    leaked, revoke it with the provider too. Deletion succeeds immediately even if
    an agent profile references it. Creating or routing a machine with a profile
    referencing a deleted personal key fails closed with 400 `parameter_invalid`.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        provider (PersonalAPIKeyProvider): Model provider slug supported for personal user API
            keys.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        provider=provider,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider: PersonalAPIKeyProvider,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete your default personal API key for a provider

     Delete the saved key named `default` for `provider` from Meadow. If the key
    leaked, revoke it with the provider too. Deletion succeeds immediately even if
    an agent profile references it. Creating or routing a machine with a profile
    referencing a deleted personal key fails closed with 400 `parameter_invalid`.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        provider (PersonalAPIKeyProvider): Model provider slug supported for personal user API
            keys.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        provider=provider,
        client=client,
    ).parsed


async def asyncio_detailed(
    provider: PersonalAPIKeyProvider,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete your default personal API key for a provider

     Delete the saved key named `default` for `provider` from Meadow. If the key
    leaked, revoke it with the provider too. Deletion succeeds immediately even if
    an agent profile references it. Creating or routing a machine with a profile
    referencing a deleted personal key fails closed with 400 `parameter_invalid`.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        provider (PersonalAPIKeyProvider): Model provider slug supported for personal user API
            keys.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        provider=provider,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider: PersonalAPIKeyProvider,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete your default personal API key for a provider

     Delete the saved key named `default` for `provider` from Meadow. If the key
    leaked, revoke it with the provider too. Deletion succeeds immediately even if
    an agent profile references it. Creating or routing a machine with a profile
    referencing a deleted personal key fails closed with 400 `parameter_invalid`.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        provider (PersonalAPIKeyProvider): Model provider slug supported for personal user API
            keys.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            provider=provider,
            client=client,
        )
    ).parsed
