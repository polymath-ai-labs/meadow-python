from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_inbox_message_metadata import MachineInboxMessageMetadata
from ...types import Response


def _get_kwargs(
    machine_id: str,
    message_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/inbox/{message_id}/ack".format(
            machine_id=quote(str(machine_id), safe=""),
            message_id=quote(str(message_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MachineInboxMessageMetadata:
    if response.status_code == 200:
        response_200 = MachineInboxMessageMetadata.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | MachineInboxMessageMetadata]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    machine_id: str,
    message_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | MachineInboxMessageMetadata]:
    """Acknowledge a machine inbox message

     Marks an inbox message as `acked` atomically. Acknowledging an already
    acknowledged message is idempotent and returns the message metadata without the body.

    Scope: `machines` (or signed-in project member).

    Args:
        machine_id (str):
        message_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineInboxMessageMetadata]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        message_id=message_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    message_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | MachineInboxMessageMetadata | None:
    """Acknowledge a machine inbox message

     Marks an inbox message as `acked` atomically. Acknowledging an already
    acknowledged message is idempotent and returns the message metadata without the body.

    Scope: `machines` (or signed-in project member).

    Args:
        machine_id (str):
        message_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineInboxMessageMetadata
    """

    return sync_detailed(
        machine_id=machine_id,
        message_id=message_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    message_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | MachineInboxMessageMetadata]:
    """Acknowledge a machine inbox message

     Marks an inbox message as `acked` atomically. Acknowledging an already
    acknowledged message is idempotent and returns the message metadata without the body.

    Scope: `machines` (or signed-in project member).

    Args:
        machine_id (str):
        message_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineInboxMessageMetadata]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        message_id=message_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    message_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | MachineInboxMessageMetadata | None:
    """Acknowledge a machine inbox message

     Marks an inbox message as `acked` atomically. Acknowledging an already
    acknowledged message is idempotent and returns the message metadata without the body.

    Scope: `machines` (or signed-in project member).

    Args:
        machine_id (str):
        message_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineInboxMessageMetadata
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            message_id=message_id,
            client=client,
        )
    ).parsed
