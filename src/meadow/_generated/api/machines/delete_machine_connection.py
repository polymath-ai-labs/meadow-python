from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_connection_closed import MachineConnectionClosed
from ...types import Response


def _get_kwargs(
    machine_id: str,
    connection_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/machines/{machine_id}/connections/{connection_id}".format(
            machine_id=quote(str(machine_id), safe=""),
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MachineConnectionClosed:
    if response.status_code == 200:
        response_200 = MachineConnectionClosed.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | MachineConnectionClosed]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    machine_id: str,
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | MachineConnectionClosed]:
    """Revoke and close a machine connection

     Revokes a connection grant, marks the connection closed, and closes both
    legs of an active local binary WebSocket relay session. For native SSH
    connections, this does not revoke the provider SSH key or disconnect an
    existing native TCP session. Never behind a feature flag so active
    connections can always be closed.

    Scope: `machines`.

    Args:
        machine_id (str):
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineConnectionClosed]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        connection_id=connection_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | MachineConnectionClosed | None:
    """Revoke and close a machine connection

     Revokes a connection grant, marks the connection closed, and closes both
    legs of an active local binary WebSocket relay session. For native SSH
    connections, this does not revoke the provider SSH key or disconnect an
    existing native TCP session. Never behind a feature flag so active
    connections can always be closed.

    Scope: `machines`.

    Args:
        machine_id (str):
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineConnectionClosed
    """

    return sync_detailed(
        machine_id=machine_id,
        connection_id=connection_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | MachineConnectionClosed]:
    """Revoke and close a machine connection

     Revokes a connection grant, marks the connection closed, and closes both
    legs of an active local binary WebSocket relay session. For native SSH
    connections, this does not revoke the provider SSH key or disconnect an
    existing native TCP session. Never behind a feature flag so active
    connections can always be closed.

    Scope: `machines`.

    Args:
        machine_id (str):
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineConnectionClosed]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        connection_id=connection_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | MachineConnectionClosed | None:
    """Revoke and close a machine connection

     Revokes a connection grant, marks the connection closed, and closes both
    legs of an active local binary WebSocket relay session. For native SSH
    connections, this does not revoke the provider SSH key or disconnect an
    existing native TCP session. Never behind a feature flag so active
    connections can always be closed.

    Scope: `machines`.

    Args:
        machine_id (str):
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineConnectionClosed
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            connection_id=connection_id,
            client=client,
        )
    ).parsed
