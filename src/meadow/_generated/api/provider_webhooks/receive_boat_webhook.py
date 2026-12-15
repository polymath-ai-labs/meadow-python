from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_webhook_delivery import ProviderWebhookDelivery
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/webhooks/providers/boat",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ProviderWebhookDelivery:
    if response.status_code == 200:
        response_200 = ProviderWebhookDelivery.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ProviderWebhookDelivery]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProviderWebhookDelivery]:
    """Receive a Boat lifecycle event

     Boat calls this route to push machine lifecycle transitions (`running`, `paused`,
    `stopped`, `terminated`, `failed`). It needs no Meadow API key: the HMAC-SHA256
    signature in `X-Boat-Signature-256` (or `X-Boat-Signature`) verified against
    `MEADOW_BOAT_WEBHOOK_SECRET` in constant time is the only credential.

    Off by default, behind the `provider-boat-webhooks` feature flag. Fails closed
    with 503 when `MEADOW_BOAT_WEBHOOK_SECRET` is unset, and returns 401 on a missing
    or invalid signature. Deliveries are bounded to 64 KiB and deduplicated by event
    id. Unknown or non-Boat machine ids return 200 with `outcome: "unknown_machine"`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderWebhookDelivery]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProviderWebhookDelivery | None:
    """Receive a Boat lifecycle event

     Boat calls this route to push machine lifecycle transitions (`running`, `paused`,
    `stopped`, `terminated`, `failed`). It needs no Meadow API key: the HMAC-SHA256
    signature in `X-Boat-Signature-256` (or `X-Boat-Signature`) verified against
    `MEADOW_BOAT_WEBHOOK_SECRET` in constant time is the only credential.

    Off by default, behind the `provider-boat-webhooks` feature flag. Fails closed
    with 503 when `MEADOW_BOAT_WEBHOOK_SECRET` is unset, and returns 401 on a missing
    or invalid signature. Deliveries are bounded to 64 KiB and deduplicated by event
    id. Unknown or non-Boat machine ids return 200 with `outcome: "unknown_machine"`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderWebhookDelivery
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProviderWebhookDelivery]:
    """Receive a Boat lifecycle event

     Boat calls this route to push machine lifecycle transitions (`running`, `paused`,
    `stopped`, `terminated`, `failed`). It needs no Meadow API key: the HMAC-SHA256
    signature in `X-Boat-Signature-256` (or `X-Boat-Signature`) verified against
    `MEADOW_BOAT_WEBHOOK_SECRET` in constant time is the only credential.

    Off by default, behind the `provider-boat-webhooks` feature flag. Fails closed
    with 503 when `MEADOW_BOAT_WEBHOOK_SECRET` is unset, and returns 401 on a missing
    or invalid signature. Deliveries are bounded to 64 KiB and deduplicated by event
    id. Unknown or non-Boat machine ids return 200 with `outcome: "unknown_machine"`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderWebhookDelivery]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProviderWebhookDelivery | None:
    """Receive a Boat lifecycle event

     Boat calls this route to push machine lifecycle transitions (`running`, `paused`,
    `stopped`, `terminated`, `failed`). It needs no Meadow API key: the HMAC-SHA256
    signature in `X-Boat-Signature-256` (or `X-Boat-Signature`) verified against
    `MEADOW_BOAT_WEBHOOK_SECRET` in constant time is the only credential.

    Off by default, behind the `provider-boat-webhooks` feature flag. Fails closed
    with 503 when `MEADOW_BOAT_WEBHOOK_SECRET` is unset, and returns 401 on a missing
    or invalid signature. Deliveries are bounded to 64 KiB and deduplicated by event
    id. Unknown or non-Boat machine ids return 200 with `outcome: "unknown_machine"`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderWebhookDelivery
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
