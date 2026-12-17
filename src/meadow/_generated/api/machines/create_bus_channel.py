from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.bus_channel import BusChannel
from ...models.create_bus_channel_request import CreateBusChannelRequest
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CreateBusChannelRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/bus/channels",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BusChannel | Error:
    if response.status_code == 201:
        response_201 = BusChannel.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[BusChannel | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateBusChannelRequest,
) -> Response[BusChannel | Error]:
    """Create a project-scoped bus channel

     Creates a named bus channel scoped to the caller's project. Channel names
    must match `^[a-z0-9][a-z0-9_-]{0,62}$` and are unique within a project.

    Scope: `machines` (or signed-in project member). Keys issued to a machine
    and keys with `machine_scope: own` cannot access project channels.

    Args:
        body (CreateBusChannelRequest): Request body for `POST /v1/bus/channels`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusChannel | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateBusChannelRequest,
) -> BusChannel | Error | None:
    """Create a project-scoped bus channel

     Creates a named bus channel scoped to the caller's project. Channel names
    must match `^[a-z0-9][a-z0-9_-]{0,62}$` and are unique within a project.

    Scope: `machines` (or signed-in project member). Keys issued to a machine
    and keys with `machine_scope: own` cannot access project channels.

    Args:
        body (CreateBusChannelRequest): Request body for `POST /v1/bus/channels`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusChannel | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateBusChannelRequest,
) -> Response[BusChannel | Error]:
    """Create a project-scoped bus channel

     Creates a named bus channel scoped to the caller's project. Channel names
    must match `^[a-z0-9][a-z0-9_-]{0,62}$` and are unique within a project.

    Scope: `machines` (or signed-in project member). Keys issued to a machine
    and keys with `machine_scope: own` cannot access project channels.

    Args:
        body (CreateBusChannelRequest): Request body for `POST /v1/bus/channels`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusChannel | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateBusChannelRequest,
) -> BusChannel | Error | None:
    """Create a project-scoped bus channel

     Creates a named bus channel scoped to the caller's project. Channel names
    must match `^[a-z0-9][a-z0-9_-]{0,62}$` and are unique within a project.

    Scope: `machines` (or signed-in project member). Keys issued to a machine
    and keys with `machine_scope: own` cannot access project channels.

    Args:
        body (CreateBusChannelRequest): Request body for `POST /v1/bus/channels`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusChannel | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
