from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine import Machine
from ...models.machine_pause_request import MachinePauseRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    machine_id: str,
    *,
    body: MachinePauseRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/pause".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Machine:
    if response.status_code == 200:
        response_200 = Machine.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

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
    body: MachinePauseRequest | Unset = UNSET,
) -> Response[Error | Machine]:
    """Pause a machine

     Stops a `running` machine and keeps its files. A files-only pause (`pause`)
    promises the files only. Meadow ends each running command as `killed`, and the
    machine's processes may end. On some providers, such as Munito, the same pause
    also keeps processes, so do not rely on a clean boot. For a memory pause
    (`memory_pause`), processes and background commands survive and stay `running`
    across the pause. The machine becomes `paused` with `paused_at` set. A
    paused machine still counts toward `max_machines`, and its `expires_at` does not
    move: it still ends at `expires_at`. Pausing a `paused` machine changes nothing
    and returns it. Any status other than `running` or `paused` returns 409. The
    request body is optional.

    `{"force": true}` stops the machine even when its provider cannot save the disk
    now. Only Boat has a forced stop: Boat keeps the last disk it saved, and
    everything written since that save is lost for good. Send it only after a pause
    without `force` failed. Any other provider answers 400 `unsupported`. Behind
    the `sandbox-force-pause` feature flag (403 `feature_disabled` while it is off).

    Only a provider whose configuration has the `pause` capability can pause
    (`GET /v1/providers`), and only a machine whose create sent
    `capabilities: ["pause"]`: Daytona decides at create whether a stopped machine
    is kept or deleted. Any other machine returns 400 with code `unsupported` and
    `details.capability` `pause`.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachinePauseRequest | Unset): Optional pause options.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Machine]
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
    body: MachinePauseRequest | Unset = UNSET,
) -> Error | Machine | None:
    """Pause a machine

     Stops a `running` machine and keeps its files. A files-only pause (`pause`)
    promises the files only. Meadow ends each running command as `killed`, and the
    machine's processes may end. On some providers, such as Munito, the same pause
    also keeps processes, so do not rely on a clean boot. For a memory pause
    (`memory_pause`), processes and background commands survive and stay `running`
    across the pause. The machine becomes `paused` with `paused_at` set. A
    paused machine still counts toward `max_machines`, and its `expires_at` does not
    move: it still ends at `expires_at`. Pausing a `paused` machine changes nothing
    and returns it. Any status other than `running` or `paused` returns 409. The
    request body is optional.

    `{"force": true}` stops the machine even when its provider cannot save the disk
    now. Only Boat has a forced stop: Boat keeps the last disk it saved, and
    everything written since that save is lost for good. Send it only after a pause
    without `force` failed. Any other provider answers 400 `unsupported`. Behind
    the `sandbox-force-pause` feature flag (403 `feature_disabled` while it is off).

    Only a provider whose configuration has the `pause` capability can pause
    (`GET /v1/providers`), and only a machine whose create sent
    `capabilities: ["pause"]`: Daytona decides at create whether a stopped machine
    is kept or deleted. Any other machine returns 400 with code `unsupported` and
    `details.capability` `pause`.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachinePauseRequest | Unset): Optional pause options.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Machine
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
    body: MachinePauseRequest | Unset = UNSET,
) -> Response[Error | Machine]:
    """Pause a machine

     Stops a `running` machine and keeps its files. A files-only pause (`pause`)
    promises the files only. Meadow ends each running command as `killed`, and the
    machine's processes may end. On some providers, such as Munito, the same pause
    also keeps processes, so do not rely on a clean boot. For a memory pause
    (`memory_pause`), processes and background commands survive and stay `running`
    across the pause. The machine becomes `paused` with `paused_at` set. A
    paused machine still counts toward `max_machines`, and its `expires_at` does not
    move: it still ends at `expires_at`. Pausing a `paused` machine changes nothing
    and returns it. Any status other than `running` or `paused` returns 409. The
    request body is optional.

    `{"force": true}` stops the machine even when its provider cannot save the disk
    now. Only Boat has a forced stop: Boat keeps the last disk it saved, and
    everything written since that save is lost for good. Send it only after a pause
    without `force` failed. Any other provider answers 400 `unsupported`. Behind
    the `sandbox-force-pause` feature flag (403 `feature_disabled` while it is off).

    Only a provider whose configuration has the `pause` capability can pause
    (`GET /v1/providers`), and only a machine whose create sent
    `capabilities: ["pause"]`: Daytona decides at create whether a stopped machine
    is kept or deleted. Any other machine returns 400 with code `unsupported` and
    `details.capability` `pause`.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachinePauseRequest | Unset): Optional pause options.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Machine]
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
    body: MachinePauseRequest | Unset = UNSET,
) -> Error | Machine | None:
    """Pause a machine

     Stops a `running` machine and keeps its files. A files-only pause (`pause`)
    promises the files only. Meadow ends each running command as `killed`, and the
    machine's processes may end. On some providers, such as Munito, the same pause
    also keeps processes, so do not rely on a clean boot. For a memory pause
    (`memory_pause`), processes and background commands survive and stay `running`
    across the pause. The machine becomes `paused` with `paused_at` set. A
    paused machine still counts toward `max_machines`, and its `expires_at` does not
    move: it still ends at `expires_at`. Pausing a `paused` machine changes nothing
    and returns it. Any status other than `running` or `paused` returns 409. The
    request body is optional.

    `{"force": true}` stops the machine even when its provider cannot save the disk
    now. Only Boat has a forced stop: Boat keeps the last disk it saved, and
    everything written since that save is lost for good. Send it only after a pause
    without `force` failed. Any other provider answers 400 `unsupported`. Behind
    the `sandbox-force-pause` feature flag (403 `feature_disabled` while it is off).

    Only a provider whose configuration has the `pause` capability can pause
    (`GET /v1/providers`), and only a machine whose create sent
    `capabilities: ["pause"]`: Daytona decides at create whether a stopped machine
    is kept or deleted. Any other machine returns 400 with code `unsupported` and
    `details.capability` `pause`.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachinePauseRequest | Unset): Optional pause options.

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
            body=body,
        )
    ).parsed
