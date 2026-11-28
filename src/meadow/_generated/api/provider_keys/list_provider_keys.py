from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_provider_keys_response_200 import ListProviderKeysResponse200
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/provider-keys",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListProviderKeysResponse200:
    if response.status_code == 200:
        response_200 = ListProviderKeysResponse200.from_dict(response.json())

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
) -> Response[Error | ListProviderKeysResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ListProviderKeysResponse200]:
    """List stored vendor credentials

     Returns one entry per provider that has a stored credential, sorted by provider
    name, in one response. Secrets are never returned. `last4` shows the last four
    characters of the key so you can tell which one is stored.

    A `daytona` or `modal` entry also carries `sandbox_health`: whether recent
    sandbox creates on that provider failed, and whether Meadow is trying it last
    for now. It is read-only.

    Scope: `admin`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListProviderKeysResponse200]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | ListProviderKeysResponse200 | None:
    """List stored vendor credentials

     Returns one entry per provider that has a stored credential, sorted by provider
    name, in one response. Secrets are never returned. `last4` shows the last four
    characters of the key so you can tell which one is stored.

    A `daytona` or `modal` entry also carries `sandbox_health`: whether recent
    sandbox creates on that provider failed, and whether Meadow is trying it last
    for now. It is read-only.

    Scope: `admin`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListProviderKeysResponse200
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ListProviderKeysResponse200]:
    """List stored vendor credentials

     Returns one entry per provider that has a stored credential, sorted by provider
    name, in one response. Secrets are never returned. `last4` shows the last four
    characters of the key so you can tell which one is stored.

    A `daytona` or `modal` entry also carries `sandbox_health`: whether recent
    sandbox creates on that provider failed, and whether Meadow is trying it last
    for now. It is read-only.

    Scope: `admin`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListProviderKeysResponse200]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | ListProviderKeysResponse200 | None:
    """List stored vendor credentials

     Returns one entry per provider that has a stored credential, sorted by provider
    name, in one response. Secrets are never returned. `last4` shows the last four
    characters of the key so you can tell which one is stored.

    A `daytona` or `modal` entry also carries `sandbox_health`: whether recent
    sandbox creates on that provider failed, and whether Meadow is trying it last
    for now. It is read-only.

    Scope: `admin`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListProviderKeysResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
