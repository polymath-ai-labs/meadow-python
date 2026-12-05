from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_list import ProviderList
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/providers",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ProviderList:
    if response.status_code == 200:
        response_200 = ProviderList.from_dict(response.json())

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
) -> Response[Error | ProviderList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProviderList]:
    """List sandbox providers and what each can do

     Returns each sandbox provider with the ways it can run a sandbox
    (`configurations`), and the meaning of each capability name. Send capability
    names as `capabilities` on `POST /v1/sandboxes` to keep only providers that have
    them.

    A capability is listed for a configuration only after Meadow tested it live on
    that provider. `access` is `direct` when the key's project stores a usable key for
    the provider, and `unavailable` otherwise. A provider outside the
    `allowed_sandbox_providers` of the calling key or of a key above it is
    `not_allowed`, with no configurations, whether or not the project stores a key
    for it.

    A provider or capability that is off for the account is left out. A new account
    sees Daytona and Modal.

    Scope: `sandboxes`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderList]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProviderList | None:
    """List sandbox providers and what each can do

     Returns each sandbox provider with the ways it can run a sandbox
    (`configurations`), and the meaning of each capability name. Send capability
    names as `capabilities` on `POST /v1/sandboxes` to keep only providers that have
    them.

    A capability is listed for a configuration only after Meadow tested it live on
    that provider. `access` is `direct` when the key's project stores a usable key for
    the provider, and `unavailable` otherwise. A provider outside the
    `allowed_sandbox_providers` of the calling key or of a key above it is
    `not_allowed`, with no configurations, whether or not the project stores a key
    for it.

    A provider or capability that is off for the account is left out. A new account
    sees Daytona and Modal.

    Scope: `sandboxes`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderList
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProviderList]:
    """List sandbox providers and what each can do

     Returns each sandbox provider with the ways it can run a sandbox
    (`configurations`), and the meaning of each capability name. Send capability
    names as `capabilities` on `POST /v1/sandboxes` to keep only providers that have
    them.

    A capability is listed for a configuration only after Meadow tested it live on
    that provider. `access` is `direct` when the key's project stores a usable key for
    the provider, and `unavailable` otherwise. A provider outside the
    `allowed_sandbox_providers` of the calling key or of a key above it is
    `not_allowed`, with no configurations, whether or not the project stores a key
    for it.

    A provider or capability that is off for the account is left out. A new account
    sees Daytona and Modal.

    Scope: `sandboxes`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderList]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProviderList | None:
    """List sandbox providers and what each can do

     Returns each sandbox provider with the ways it can run a sandbox
    (`configurations`), and the meaning of each capability name. Send capability
    names as `capabilities` on `POST /v1/sandboxes` to keep only providers that have
    them.

    A capability is listed for a configuration only after Meadow tested it live on
    that provider. `access` is `direct` when the key's project stores a usable key for
    the provider, and `unavailable` otherwise. A provider outside the
    `allowed_sandbox_providers` of the calling key or of a key above it is
    `not_allowed`, with no configurations, whether or not the project stores a key
    for it.

    A provider or capability that is off for the account is left out. A new account
    sees Daytona and Modal.

    Scope: `sandboxes`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderList
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
