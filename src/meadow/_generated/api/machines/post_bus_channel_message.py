from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.bus_message import BusMessage
from ...models.error import Error
from ...models.post_bus_channel_message_request import PostBusChannelMessageRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    channel: str,
    *,
    body: PostBusChannelMessageRequest,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/bus/channels/{channel}/messages".format(
            channel=quote(str(channel), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BusMessage | Error:
    if response.status_code == 201:
        response_201 = BusMessage.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[BusMessage | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    channel: str,
    *,
    client: AuthenticatedClient | Client,
    body: PostBusChannelMessageRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[BusMessage | Error]:
    """Post a message to a project bus channel

     Posts a message to a project-scoped bus channel. Parses `@<machine-name>`,
    `@<machine-id>`, and `@here` mentions from `body` and fans out inbox
    messages to matching running machines in the same project. Machines
    with zero data retention are skipped. A missing channel returns
    `404` `bus_channel_not_found`.

    Retry with the same `Idempotency-Key` and body in this channel to
    retrieve the original post without repeating delivery. Reusing a key
    with a different body returns `409` `idempotency_key_reused`.

    Meadow never executes bus message content as commands. When zero data
    retention (ZDR) is enabled on the project or key, this route answers
    `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member). Keys issued to a machine
    and keys with `machine_scope: own` cannot access project channels.

    Args:
        channel (str):
        idempotency_key (str | Unset):
        body (PostBusChannelMessageRequest): Request body for `POST
            /v1/bus/channels/{channel}/messages`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusMessage | Error]
    """

    kwargs = _get_kwargs(
        channel=channel,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    channel: str,
    *,
    client: AuthenticatedClient | Client,
    body: PostBusChannelMessageRequest,
    idempotency_key: str | Unset = UNSET,
) -> BusMessage | Error | None:
    """Post a message to a project bus channel

     Posts a message to a project-scoped bus channel. Parses `@<machine-name>`,
    `@<machine-id>`, and `@here` mentions from `body` and fans out inbox
    messages to matching running machines in the same project. Machines
    with zero data retention are skipped. A missing channel returns
    `404` `bus_channel_not_found`.

    Retry with the same `Idempotency-Key` and body in this channel to
    retrieve the original post without repeating delivery. Reusing a key
    with a different body returns `409` `idempotency_key_reused`.

    Meadow never executes bus message content as commands. When zero data
    retention (ZDR) is enabled on the project or key, this route answers
    `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member). Keys issued to a machine
    and keys with `machine_scope: own` cannot access project channels.

    Args:
        channel (str):
        idempotency_key (str | Unset):
        body (PostBusChannelMessageRequest): Request body for `POST
            /v1/bus/channels/{channel}/messages`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusMessage | Error
    """

    return sync_detailed(
        channel=channel,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    channel: str,
    *,
    client: AuthenticatedClient | Client,
    body: PostBusChannelMessageRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[BusMessage | Error]:
    """Post a message to a project bus channel

     Posts a message to a project-scoped bus channel. Parses `@<machine-name>`,
    `@<machine-id>`, and `@here` mentions from `body` and fans out inbox
    messages to matching running machines in the same project. Machines
    with zero data retention are skipped. A missing channel returns
    `404` `bus_channel_not_found`.

    Retry with the same `Idempotency-Key` and body in this channel to
    retrieve the original post without repeating delivery. Reusing a key
    with a different body returns `409` `idempotency_key_reused`.

    Meadow never executes bus message content as commands. When zero data
    retention (ZDR) is enabled on the project or key, this route answers
    `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member). Keys issued to a machine
    and keys with `machine_scope: own` cannot access project channels.

    Args:
        channel (str):
        idempotency_key (str | Unset):
        body (PostBusChannelMessageRequest): Request body for `POST
            /v1/bus/channels/{channel}/messages`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusMessage | Error]
    """

    kwargs = _get_kwargs(
        channel=channel,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    channel: str,
    *,
    client: AuthenticatedClient | Client,
    body: PostBusChannelMessageRequest,
    idempotency_key: str | Unset = UNSET,
) -> BusMessage | Error | None:
    """Post a message to a project bus channel

     Posts a message to a project-scoped bus channel. Parses `@<machine-name>`,
    `@<machine-id>`, and `@here` mentions from `body` and fans out inbox
    messages to matching running machines in the same project. Machines
    with zero data retention are skipped. A missing channel returns
    `404` `bus_channel_not_found`.

    Retry with the same `Idempotency-Key` and body in this channel to
    retrieve the original post without repeating delivery. Reusing a key
    with a different body returns `409` `idempotency_key_reused`.

    Meadow never executes bus message content as commands. When zero data
    retention (ZDR) is enabled on the project or key, this route answers
    `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member). Keys issued to a machine
    and keys with `machine_scope: own` cannot access project channels.

    Args:
        channel (str):
        idempotency_key (str | Unset):
        body (PostBusChannelMessageRequest): Request body for `POST
            /v1/bus/channels/{channel}/messages`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusMessage | Error
    """

    return (
        await asyncio_detailed(
            channel=channel,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
