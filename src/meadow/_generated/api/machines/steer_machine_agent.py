from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_steer_request import MachineSteerRequest
from ...models.machine_steer_response import MachineSteerResponse
from ...types import Response


def _get_kwargs(
    machine_id: str,
    *,
    body: MachineSteerRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/steer".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineSteerResponse:
    if response.status_code == 200:
        response_200 = MachineSteerResponse.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | MachineSteerResponse]:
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
    body: MachineSteerRequest,
) -> Response[Error | MachineSteerResponse]:
    """Send mid-turn guidance to a running conversation without stopping it

     Delivers a follow-up guidance message to a running conversation on
    `meadow-agentd` without terminating its harness process. Emits
    `steer_queued` and `steer_applied` events when the running turn
    supports live stdin steering. Returns `400` with `error.code` set to
    `unsupported` without queueing an event when the active turn runs in
    non-interactive batch mode. Message text is never logged.

    Preview: off by default, behind the `sandbox-agent-conversations` feature flag
    (returns 403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineSteerRequest): Request body for `POST /v1/machines/{machine_id}/steer`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineSteerResponse]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineSteerRequest,
) -> Error | MachineSteerResponse | None:
    """Send mid-turn guidance to a running conversation without stopping it

     Delivers a follow-up guidance message to a running conversation on
    `meadow-agentd` without terminating its harness process. Emits
    `steer_queued` and `steer_applied` events when the running turn
    supports live stdin steering. Returns `400` with `error.code` set to
    `unsupported` without queueing an event when the active turn runs in
    non-interactive batch mode. Message text is never logged.

    Preview: off by default, behind the `sandbox-agent-conversations` feature flag
    (returns 403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineSteerRequest): Request body for `POST /v1/machines/{machine_id}/steer`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineSteerResponse
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineSteerRequest,
) -> Response[Error | MachineSteerResponse]:
    """Send mid-turn guidance to a running conversation without stopping it

     Delivers a follow-up guidance message to a running conversation on
    `meadow-agentd` without terminating its harness process. Emits
    `steer_queued` and `steer_applied` events when the running turn
    supports live stdin steering. Returns `400` with `error.code` set to
    `unsupported` without queueing an event when the active turn runs in
    non-interactive batch mode. Message text is never logged.

    Preview: off by default, behind the `sandbox-agent-conversations` feature flag
    (returns 403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineSteerRequest): Request body for `POST /v1/machines/{machine_id}/steer`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineSteerResponse]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineSteerRequest,
) -> Error | MachineSteerResponse | None:
    """Send mid-turn guidance to a running conversation without stopping it

     Delivers a follow-up guidance message to a running conversation on
    `meadow-agentd` without terminating its harness process. Emits
    `steer_queued` and `steer_applied` events when the running turn
    supports live stdin steering. Returns `400` with `error.code` set to
    `unsupported` without queueing an event when the active turn runs in
    non-interactive batch mode. Message text is never logged.

    Preview: off by default, behind the `sandbox-agent-conversations` feature flag
    (returns 403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineSteerRequest): Request body for `POST /v1/machines/{machine_id}/steer`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineSteerResponse
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            body=body,
        )
    ).parsed
