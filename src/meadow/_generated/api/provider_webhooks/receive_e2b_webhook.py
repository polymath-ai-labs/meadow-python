from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_webhook_delivery import ProviderWebhookDelivery
from ...types import Response


def _get_kwargs(
    webhook_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/webhooks/providers/e2b/{webhook_id}".format(
            webhook_id=quote(str(webhook_id), safe=""),
        ),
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
    webhook_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProviderWebhookDelivery]:
    """Receive an E2B lifecycle event

     E2B calls this route. It needs no key: the `e2b-signature` header is the only
    credential. Meadow computes the SHA-256 of the receiver's secret followed by
    the raw body, base64 encoded without padding, and compares it with the header
    in constant time. `e2b-signature-version`, when sent, must be `v1`.

    A missing or wrong signature, or an unknown receiver, gets 401 and nothing is
    read. A signed body that is not one lifecycle event gets 400. A signed event
    gets 200 with what Meadow did with it in `outcome`:

    - `applied`: the event is the newest of its sandbox. A
      `sandbox.lifecycle.killed` event makes Meadow read E2B for the sandbox and
      end it when E2B confirms it is gone; its `execution_time` is recorded once.
    - `duplicate`: Meadow already processed this event `id`, from a delivery or
      from its own read of E2B's event feed. Nothing changes.
    - `out_of_order`: an event with a later `timestamp` was already applied.
      Nothing changes. A `sandbox.lifecycle.killed` event is never out of order:
      it applies whenever the sandbox has not ended.
    - `after_end`: the sandbox already ended. Nothing changes: an event never
      brings an ended sandbox back.
    - `unknown_sandbox`: the sandbox is not one of the project's. Nothing is
      stored, so a later delivery is read again.

    Meadow keeps the event's id, type, times and E2B's execution time, never its
    metadata. The body is at most 64 KiB.

    One source address may send 1200 requests a minute to one Meadow server
    instance; past that it gets 429 with `Retry-After`, and nothing is read.

    Args:
        webhook_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderWebhookDelivery]
    """

    kwargs = _get_kwargs(
        webhook_id=webhook_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    webhook_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProviderWebhookDelivery | None:
    """Receive an E2B lifecycle event

     E2B calls this route. It needs no key: the `e2b-signature` header is the only
    credential. Meadow computes the SHA-256 of the receiver's secret followed by
    the raw body, base64 encoded without padding, and compares it with the header
    in constant time. `e2b-signature-version`, when sent, must be `v1`.

    A missing or wrong signature, or an unknown receiver, gets 401 and nothing is
    read. A signed body that is not one lifecycle event gets 400. A signed event
    gets 200 with what Meadow did with it in `outcome`:

    - `applied`: the event is the newest of its sandbox. A
      `sandbox.lifecycle.killed` event makes Meadow read E2B for the sandbox and
      end it when E2B confirms it is gone; its `execution_time` is recorded once.
    - `duplicate`: Meadow already processed this event `id`, from a delivery or
      from its own read of E2B's event feed. Nothing changes.
    - `out_of_order`: an event with a later `timestamp` was already applied.
      Nothing changes. A `sandbox.lifecycle.killed` event is never out of order:
      it applies whenever the sandbox has not ended.
    - `after_end`: the sandbox already ended. Nothing changes: an event never
      brings an ended sandbox back.
    - `unknown_sandbox`: the sandbox is not one of the project's. Nothing is
      stored, so a later delivery is read again.

    Meadow keeps the event's id, type, times and E2B's execution time, never its
    metadata. The body is at most 64 KiB.

    One source address may send 1200 requests a minute to one Meadow server
    instance; past that it gets 429 with `Retry-After`, and nothing is read.

    Args:
        webhook_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderWebhookDelivery
    """

    return sync_detailed(
        webhook_id=webhook_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    webhook_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProviderWebhookDelivery]:
    """Receive an E2B lifecycle event

     E2B calls this route. It needs no key: the `e2b-signature` header is the only
    credential. Meadow computes the SHA-256 of the receiver's secret followed by
    the raw body, base64 encoded without padding, and compares it with the header
    in constant time. `e2b-signature-version`, when sent, must be `v1`.

    A missing or wrong signature, or an unknown receiver, gets 401 and nothing is
    read. A signed body that is not one lifecycle event gets 400. A signed event
    gets 200 with what Meadow did with it in `outcome`:

    - `applied`: the event is the newest of its sandbox. A
      `sandbox.lifecycle.killed` event makes Meadow read E2B for the sandbox and
      end it when E2B confirms it is gone; its `execution_time` is recorded once.
    - `duplicate`: Meadow already processed this event `id`, from a delivery or
      from its own read of E2B's event feed. Nothing changes.
    - `out_of_order`: an event with a later `timestamp` was already applied.
      Nothing changes. A `sandbox.lifecycle.killed` event is never out of order:
      it applies whenever the sandbox has not ended.
    - `after_end`: the sandbox already ended. Nothing changes: an event never
      brings an ended sandbox back.
    - `unknown_sandbox`: the sandbox is not one of the project's. Nothing is
      stored, so a later delivery is read again.

    Meadow keeps the event's id, type, times and E2B's execution time, never its
    metadata. The body is at most 64 KiB.

    One source address may send 1200 requests a minute to one Meadow server
    instance; past that it gets 429 with `Retry-After`, and nothing is read.

    Args:
        webhook_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderWebhookDelivery]
    """

    kwargs = _get_kwargs(
        webhook_id=webhook_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    webhook_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProviderWebhookDelivery | None:
    """Receive an E2B lifecycle event

     E2B calls this route. It needs no key: the `e2b-signature` header is the only
    credential. Meadow computes the SHA-256 of the receiver's secret followed by
    the raw body, base64 encoded without padding, and compares it with the header
    in constant time. `e2b-signature-version`, when sent, must be `v1`.

    A missing or wrong signature, or an unknown receiver, gets 401 and nothing is
    read. A signed body that is not one lifecycle event gets 400. A signed event
    gets 200 with what Meadow did with it in `outcome`:

    - `applied`: the event is the newest of its sandbox. A
      `sandbox.lifecycle.killed` event makes Meadow read E2B for the sandbox and
      end it when E2B confirms it is gone; its `execution_time` is recorded once.
    - `duplicate`: Meadow already processed this event `id`, from a delivery or
      from its own read of E2B's event feed. Nothing changes.
    - `out_of_order`: an event with a later `timestamp` was already applied.
      Nothing changes. A `sandbox.lifecycle.killed` event is never out of order:
      it applies whenever the sandbox has not ended.
    - `after_end`: the sandbox already ended. Nothing changes: an event never
      brings an ended sandbox back.
    - `unknown_sandbox`: the sandbox is not one of the project's. Nothing is
      stored, so a later delivery is read again.

    Meadow keeps the event's id, type, times and E2B's execution time, never its
    metadata. The body is at most 64 KiB.

    One source address may send 1200 requests a minute to one Meadow server
    instance; past that it gets 429 with `Retry-After`, and nothing is read.

    Args:
        webhook_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderWebhookDelivery
    """

    return (
        await asyncio_detailed(
            webhook_id=webhook_id,
            client=client,
        )
    ).parsed
