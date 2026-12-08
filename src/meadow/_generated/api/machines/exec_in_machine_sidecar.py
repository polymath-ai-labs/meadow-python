from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_sidecar_exec import MachineSidecarExec
from ...models.machine_sidecar_exec_result import MachineSidecarExecResult
from ...types import Response


def _get_kwargs(
    machine_id: str,
    sidecar_name: str,
    *,
    body: MachineSidecarExec,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/sidecars/{sidecar_name}/exec".format(
            machine_id=quote(str(machine_id), safe=""),
            sidecar_name=quote(str(sidecar_name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MachineSidecarExecResult:
    if response.status_code == 200:
        response_200 = MachineSidecarExecResult.from_dict(response.json())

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
) -> Response[Error | MachineSidecarExecResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    machine_id: str,
    sidecar_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineSidecarExec,
) -> Response[Error | MachineSidecarExecResult]:
    """Run a command in a sidecar

     Runs a command in one declared sidecar and waits for it to end, at most
    `timeout_seconds`. Returns the exit code and at most 1 MiB of each output
    stream. A command stopped at its timeout returns exit code 124. Meadow stores
    no output.

    Writes a `machine.sidecar_exec` audit entry with the sidecar's name and the
    exit code, never the command. Behind the `modal-sidecars` feature flag.

    Scope: `machines`.

    Args:
        machine_id (str):
        sidecar_name (str):
        body (MachineSidecarExec):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineSidecarExecResult]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        sidecar_name=sidecar_name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    sidecar_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineSidecarExec,
) -> Error | MachineSidecarExecResult | None:
    """Run a command in a sidecar

     Runs a command in one declared sidecar and waits for it to end, at most
    `timeout_seconds`. Returns the exit code and at most 1 MiB of each output
    stream. A command stopped at its timeout returns exit code 124. Meadow stores
    no output.

    Writes a `machine.sidecar_exec` audit entry with the sidecar's name and the
    exit code, never the command. Behind the `modal-sidecars` feature flag.

    Scope: `machines`.

    Args:
        machine_id (str):
        sidecar_name (str):
        body (MachineSidecarExec):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineSidecarExecResult
    """

    return sync_detailed(
        machine_id=machine_id,
        sidecar_name=sidecar_name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    sidecar_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineSidecarExec,
) -> Response[Error | MachineSidecarExecResult]:
    """Run a command in a sidecar

     Runs a command in one declared sidecar and waits for it to end, at most
    `timeout_seconds`. Returns the exit code and at most 1 MiB of each output
    stream. A command stopped at its timeout returns exit code 124. Meadow stores
    no output.

    Writes a `machine.sidecar_exec` audit entry with the sidecar's name and the
    exit code, never the command. Behind the `modal-sidecars` feature flag.

    Scope: `machines`.

    Args:
        machine_id (str):
        sidecar_name (str):
        body (MachineSidecarExec):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineSidecarExecResult]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        sidecar_name=sidecar_name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    sidecar_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineSidecarExec,
) -> Error | MachineSidecarExecResult | None:
    """Run a command in a sidecar

     Runs a command in one declared sidecar and waits for it to end, at most
    `timeout_seconds`. Returns the exit code and at most 1 MiB of each output
    stream. A command stopped at its timeout returns exit code 124. Meadow stores
    no output.

    Writes a `machine.sidecar_exec` audit entry with the sidecar's name and the
    exit code, never the command. Behind the `modal-sidecars` feature flag.

    Scope: `machines`.

    Args:
        machine_id (str):
        sidecar_name (str):
        body (MachineSidecarExec):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineSidecarExecResult
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            sidecar_name=sidecar_name,
            client=client,
            body=body,
        )
    ).parsed
