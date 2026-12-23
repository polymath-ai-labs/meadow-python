from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_inbox_message import MachineInboxMessage
from ...models.send_machine_inbox_message_request import SendMachineInboxMessageRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    machine_id: str,
    *,
    body: SendMachineInboxMessageRequest,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/inbox".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineInboxMessage:
    if response.status_code == 201:
        response_201 = MachineInboxMessage.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | MachineInboxMessage]:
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
    body: SendMachineInboxMessageRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | MachineInboxMessage]:
    """Send a message to a machine's push inbox

     Stores a JSON message for a machine and, when the machine is running, writes
    `<message_id>.json` atomically with mode `0600`. Meadow uses `MEADOW_INBOX_DIR`
    when set. Otherwise it tries `/run/meadow/inbox` and falls back to
    `${XDG_RUNTIME_DIR:-/tmp}/meadow-inbox-$(id -u)` when needed.
    Meadow never executes inbox message content as a command.

    Payload size is capped at 64 KiB serialized. Retrying with the same
    `idempotency_key` (body field or `Idempotency-Key` header) and the same
    payload returns the original message; reusing the key with a different
    payload returns `409` `idempotency_key_reused`.

    When zero data retention (ZDR) is enabled on the project, key or machine, this
    route answers `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member).

    Args:
        machine_id (str):
        idempotency_key (str | Unset):
        body (SendMachineInboxMessageRequest): Request body for `POST
            /v1/machines/{machine_id}/inbox`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineInboxMessage]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SendMachineInboxMessageRequest,
    idempotency_key: str | Unset = UNSET,
) -> Error | MachineInboxMessage | None:
    """Send a message to a machine's push inbox

     Stores a JSON message for a machine and, when the machine is running, writes
    `<message_id>.json` atomically with mode `0600`. Meadow uses `MEADOW_INBOX_DIR`
    when set. Otherwise it tries `/run/meadow/inbox` and falls back to
    `${XDG_RUNTIME_DIR:-/tmp}/meadow-inbox-$(id -u)` when needed.
    Meadow never executes inbox message content as a command.

    Payload size is capped at 64 KiB serialized. Retrying with the same
    `idempotency_key` (body field or `Idempotency-Key` header) and the same
    payload returns the original message; reusing the key with a different
    payload returns `409` `idempotency_key_reused`.

    When zero data retention (ZDR) is enabled on the project, key or machine, this
    route answers `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member).

    Args:
        machine_id (str):
        idempotency_key (str | Unset):
        body (SendMachineInboxMessageRequest): Request body for `POST
            /v1/machines/{machine_id}/inbox`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineInboxMessage
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SendMachineInboxMessageRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | MachineInboxMessage]:
    """Send a message to a machine's push inbox

     Stores a JSON message for a machine and, when the machine is running, writes
    `<message_id>.json` atomically with mode `0600`. Meadow uses `MEADOW_INBOX_DIR`
    when set. Otherwise it tries `/run/meadow/inbox` and falls back to
    `${XDG_RUNTIME_DIR:-/tmp}/meadow-inbox-$(id -u)` when needed.
    Meadow never executes inbox message content as a command.

    Payload size is capped at 64 KiB serialized. Retrying with the same
    `idempotency_key` (body field or `Idempotency-Key` header) and the same
    payload returns the original message; reusing the key with a different
    payload returns `409` `idempotency_key_reused`.

    When zero data retention (ZDR) is enabled on the project, key or machine, this
    route answers `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member).

    Args:
        machine_id (str):
        idempotency_key (str | Unset):
        body (SendMachineInboxMessageRequest): Request body for `POST
            /v1/machines/{machine_id}/inbox`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineInboxMessage]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SendMachineInboxMessageRequest,
    idempotency_key: str | Unset = UNSET,
) -> Error | MachineInboxMessage | None:
    """Send a message to a machine's push inbox

     Stores a JSON message for a machine and, when the machine is running, writes
    `<message_id>.json` atomically with mode `0600`. Meadow uses `MEADOW_INBOX_DIR`
    when set. Otherwise it tries `/run/meadow/inbox` and falls back to
    `${XDG_RUNTIME_DIR:-/tmp}/meadow-inbox-$(id -u)` when needed.
    Meadow never executes inbox message content as a command.

    Payload size is capped at 64 KiB serialized. Retrying with the same
    `idempotency_key` (body field or `Idempotency-Key` header) and the same
    payload returns the original message; reusing the key with a different
    payload returns `409` `idempotency_key_reused`.

    When zero data retention (ZDR) is enabled on the project, key or machine, this
    route answers `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member).

    Args:
        machine_id (str):
        idempotency_key (str | Unset):
        body (SendMachineInboxMessageRequest): Request body for `POST
            /v1/machines/{machine_id}/inbox`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineInboxMessage
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
