from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine import Machine
from ...types import Response


def _get_kwargs(
    machine_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/machines/{machine_id}".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Machine:
    if response.status_code == 200:
        response_200 = Machine.from_dict(response.json())

        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Machine]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Machine]:
    """Get a machine

     Returns one machine with its status, the provider hosting it, the attempts made
    to create it, and `cost`: what the provider billed for it, read after it ends. Use it
    to poll after create or delete. A machine stays readable after it has ended.
    `cost` comes from the usage records, which are written about once a minute, so
    a new machine reads `price_unknown` with `not_recorded` for up to a minute.

    This call counts as activity and resets the idle timer of a running machine. A
    client that polls more often than `idle_timeout_seconds` keeps the machine alive
    until `timeout_seconds`. To watch without keeping it alive, use project webhooks,
    `GET /v1/machines/{machine_id}/events` (SSE), `GET /v1/machines/{machine_id}/status`,
    or `GET /v1/machines`.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Machine]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | Machine | None:
    """Get a machine

     Returns one machine with its status, the provider hosting it, the attempts made
    to create it, and `cost`: what the provider billed for it, read after it ends. Use it
    to poll after create or delete. A machine stays readable after it has ended.
    `cost` comes from the usage records, which are written about once a minute, so
    a new machine reads `price_unknown` with `not_recorded` for up to a minute.

    This call counts as activity and resets the idle timer of a running machine. A
    client that polls more often than `idle_timeout_seconds` keeps the machine alive
    until `timeout_seconds`. To watch without keeping it alive, use project webhooks,
    `GET /v1/machines/{machine_id}/events` (SSE), `GET /v1/machines/{machine_id}/status`,
    or `GET /v1/machines`.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Machine
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Machine]:
    """Get a machine

     Returns one machine with its status, the provider hosting it, the attempts made
    to create it, and `cost`: what the provider billed for it, read after it ends. Use it
    to poll after create or delete. A machine stays readable after it has ended.
    `cost` comes from the usage records, which are written about once a minute, so
    a new machine reads `price_unknown` with `not_recorded` for up to a minute.

    This call counts as activity and resets the idle timer of a running machine. A
    client that polls more often than `idle_timeout_seconds` keeps the machine alive
    until `timeout_seconds`. To watch without keeping it alive, use project webhooks,
    `GET /v1/machines/{machine_id}/events` (SSE), `GET /v1/machines/{machine_id}/status`,
    or `GET /v1/machines`.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Machine]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | Machine | None:
    """Get a machine

     Returns one machine with its status, the provider hosting it, the attempts made
    to create it, and `cost`: what the provider billed for it, read after it ends. Use it
    to poll after create or delete. A machine stays readable after it has ended.
    `cost` comes from the usage records, which are written about once a minute, so
    a new machine reads `price_unknown` with `not_recorded` for up to a minute.

    This call counts as activity and resets the idle timer of a running machine. A
    client that polls more often than `idle_timeout_seconds` keeps the machine alive
    until `timeout_seconds`. To watch without keeping it alive, use project webhooks,
    `GET /v1/machines/{machine_id}/events` (SSE), `GET /v1/machines/{machine_id}/status`,
    or `GET /v1/machines`.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Machine
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
        )
    ).parsed
