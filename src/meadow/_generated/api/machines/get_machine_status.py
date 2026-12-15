from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_status_snapshot import MachineStatusSnapshot
from ...types import Response


def _get_kwargs(
    machine_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/machines/{machine_id}/status".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MachineStatusSnapshot:
    if response.status_code == 200:
        response_200 = MachineStatusSnapshot.from_dict(response.json())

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
) -> Response[Error | MachineStatusSnapshot]:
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
) -> Response[Error | MachineStatusSnapshot]:
    """Read a machine's stored status passively

     Returns a minimal stored-state snapshot for one machine (`id`, `status`,
    `provider`, `created_at`, `updated_at`, `expires_at`, and terminal fields when
    present).

    This route is strictly passive and read-only. It never updates
    `last_activity_at`, never acquires a lease, never calls the provider, and never
    computes live cost or network usage. Use it for passive polling when you want
    `idle_timeout_seconds` to keep firing, or prefer project webhooks and
    `GET /v1/machines/{machine_id}/events`.

    Because this route reads stored control-plane state without live provider
    reconciliation, status changes made outside Meadow may lag until the next
    background check, an active `GET /v1/machines/{machine_id}`, or an inbound
    provider webhook.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineStatusSnapshot]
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
) -> Error | MachineStatusSnapshot | None:
    """Read a machine's stored status passively

     Returns a minimal stored-state snapshot for one machine (`id`, `status`,
    `provider`, `created_at`, `updated_at`, `expires_at`, and terminal fields when
    present).

    This route is strictly passive and read-only. It never updates
    `last_activity_at`, never acquires a lease, never calls the provider, and never
    computes live cost or network usage. Use it for passive polling when you want
    `idle_timeout_seconds` to keep firing, or prefer project webhooks and
    `GET /v1/machines/{machine_id}/events`.

    Because this route reads stored control-plane state without live provider
    reconciliation, status changes made outside Meadow may lag until the next
    background check, an active `GET /v1/machines/{machine_id}`, or an inbound
    provider webhook.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineStatusSnapshot
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | MachineStatusSnapshot]:
    """Read a machine's stored status passively

     Returns a minimal stored-state snapshot for one machine (`id`, `status`,
    `provider`, `created_at`, `updated_at`, `expires_at`, and terminal fields when
    present).

    This route is strictly passive and read-only. It never updates
    `last_activity_at`, never acquires a lease, never calls the provider, and never
    computes live cost or network usage. Use it for passive polling when you want
    `idle_timeout_seconds` to keep firing, or prefer project webhooks and
    `GET /v1/machines/{machine_id}/events`.

    Because this route reads stored control-plane state without live provider
    reconciliation, status changes made outside Meadow may lag until the next
    background check, an active `GET /v1/machines/{machine_id}`, or an inbound
    provider webhook.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineStatusSnapshot]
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
) -> Error | MachineStatusSnapshot | None:
    """Read a machine's stored status passively

     Returns a minimal stored-state snapshot for one machine (`id`, `status`,
    `provider`, `created_at`, `updated_at`, `expires_at`, and terminal fields when
    present).

    This route is strictly passive and read-only. It never updates
    `last_activity_at`, never acquires a lease, never calls the provider, and never
    computes live cost or network usage. Use it for passive polling when you want
    `idle_timeout_seconds` to keep firing, or prefer project webhooks and
    `GET /v1/machines/{machine_id}/events`.

    Because this route reads stored control-plane state without live provider
    reconciliation, status changes made outside Meadow may lag until the next
    background check, an active `GET /v1/machines/{machine_id}`, or an inbound
    provider webhook.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineStatusSnapshot
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
        )
    ).parsed
