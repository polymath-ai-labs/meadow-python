from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_webhook_created import ProviderWebhookCreated
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/webhooks/providers/e2b",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ProviderWebhookCreated:
    if response.status_code == 201:
        response_201 = ProviderWebhookCreated.from_dict(response.json())

        return response_201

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
) -> Response[Error | ProviderWebhookCreated]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProviderWebhookCreated]:
    """Create an E2B webhook receiver

     Creates a receiver in the project with a new signing secret and returns the
    secret once. Store it: Meadow never returns it again. Register `url` with E2B
    as a sandbox lifecycle webhook, with `secret` as its signature secret, for the
    team whose API key the project stores. A project keeps up to 5 receivers.

    Scope: `admin`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderWebhookCreated]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProviderWebhookCreated | None:
    """Create an E2B webhook receiver

     Creates a receiver in the project with a new signing secret and returns the
    secret once. Store it: Meadow never returns it again. Register `url` with E2B
    as a sandbox lifecycle webhook, with `secret` as its signature secret, for the
    team whose API key the project stores. A project keeps up to 5 receivers.

    Scope: `admin`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderWebhookCreated
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProviderWebhookCreated]:
    """Create an E2B webhook receiver

     Creates a receiver in the project with a new signing secret and returns the
    secret once. Store it: Meadow never returns it again. Register `url` with E2B
    as a sandbox lifecycle webhook, with `secret` as its signature secret, for the
    team whose API key the project stores. A project keeps up to 5 receivers.

    Scope: `admin`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderWebhookCreated]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProviderWebhookCreated | None:
    """Create an E2B webhook receiver

     Creates a receiver in the project with a new signing secret and returns the
    secret once. Store it: Meadow never returns it again. Register `url` with E2B
    as a sandbox lifecycle webhook, with `secret` as its signature secret, for the
    team whose API key the project stores. A project keeps up to 5 receivers.

    Scope: `admin`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderWebhookCreated
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
