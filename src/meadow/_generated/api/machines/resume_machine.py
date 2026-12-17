from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine import Machine
from ...models.machine_resume_request import MachineResumeRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    machine_id: str,
    *,
    body: MachineResumeRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/resume".format(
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

    if response.status_code == 402:
        response_402 = Error.from_dict(response.json())

        return response_402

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
    body: MachineResumeRequest | Unset = UNSET,
) -> Response[Error | Machine]:
    """Resume a paused machine

     Starts a `paused` machine again on the same provider. The files are as they were.
    Only a machine created with `memory_pause` is promised that its processes
    continue. After a files-only pause, processes may start fresh, and on some
    providers they continue. The machine becomes `running`, `paused_at` becomes null, and
    `resumed_at` is set to the UTC resume timestamp.
    Resuming a `running` machine changes nothing and returns it. Any other status
    returns 409, and so does a paused machine past its `expires_at`, which Meadow is
    ending. The request body is optional; pass `{"reboot": true}` to discard a
    saved memory image and boot from disk on providers that support it (E2B).
    When E2B will not restore a memory snapshot because the guest agent was
    unresponsive at the pause, the resume returns 409 with a message that says to
    resume with `reboot: true`.

    A persistent macOS machine (`persistent_storage` set) starts on a Mac
    reservation. With the `sandbox-macos-persistent` flag off it returns 403
    `feature_disabled`. A start first takes a free slot on a Mac the project
    already paid for, which buys nothing. With no free slot it returns 402
    `mac_purchase_required`, with the live price, unless this call sends
    `reservation: {"accept_minimum_charge": true}`. With that consent Meadow
    checks the live price against its table, records the 24 hour price for the
    calling key before Daytona is asked, and then buys. A key with a dollar limit,
    a key under one, or a project under a hard budget gets 403
    `key_spend_price_unknown` for a start that would buy, while no Daytona bill has
    confirmed what a Mac costs. A retry after an unclear answer replays the same
    purchase and is not charged twice. Past `storage_expires_at` it returns 409
    `storage_expired`.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineResumeRequest | Unset): Optional resume options.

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
    body: MachineResumeRequest | Unset = UNSET,
) -> Error | Machine | None:
    """Resume a paused machine

     Starts a `paused` machine again on the same provider. The files are as they were.
    Only a machine created with `memory_pause` is promised that its processes
    continue. After a files-only pause, processes may start fresh, and on some
    providers they continue. The machine becomes `running`, `paused_at` becomes null, and
    `resumed_at` is set to the UTC resume timestamp.
    Resuming a `running` machine changes nothing and returns it. Any other status
    returns 409, and so does a paused machine past its `expires_at`, which Meadow is
    ending. The request body is optional; pass `{"reboot": true}` to discard a
    saved memory image and boot from disk on providers that support it (E2B).
    When E2B will not restore a memory snapshot because the guest agent was
    unresponsive at the pause, the resume returns 409 with a message that says to
    resume with `reboot: true`.

    A persistent macOS machine (`persistent_storage` set) starts on a Mac
    reservation. With the `sandbox-macos-persistent` flag off it returns 403
    `feature_disabled`. A start first takes a free slot on a Mac the project
    already paid for, which buys nothing. With no free slot it returns 402
    `mac_purchase_required`, with the live price, unless this call sends
    `reservation: {"accept_minimum_charge": true}`. With that consent Meadow
    checks the live price against its table, records the 24 hour price for the
    calling key before Daytona is asked, and then buys. A key with a dollar limit,
    a key under one, or a project under a hard budget gets 403
    `key_spend_price_unknown` for a start that would buy, while no Daytona bill has
    confirmed what a Mac costs. A retry after an unclear answer replays the same
    purchase and is not charged twice. Past `storage_expires_at` it returns 409
    `storage_expired`.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineResumeRequest | Unset): Optional resume options.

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
    body: MachineResumeRequest | Unset = UNSET,
) -> Response[Error | Machine]:
    """Resume a paused machine

     Starts a `paused` machine again on the same provider. The files are as they were.
    Only a machine created with `memory_pause` is promised that its processes
    continue. After a files-only pause, processes may start fresh, and on some
    providers they continue. The machine becomes `running`, `paused_at` becomes null, and
    `resumed_at` is set to the UTC resume timestamp.
    Resuming a `running` machine changes nothing and returns it. Any other status
    returns 409, and so does a paused machine past its `expires_at`, which Meadow is
    ending. The request body is optional; pass `{"reboot": true}` to discard a
    saved memory image and boot from disk on providers that support it (E2B).
    When E2B will not restore a memory snapshot because the guest agent was
    unresponsive at the pause, the resume returns 409 with a message that says to
    resume with `reboot: true`.

    A persistent macOS machine (`persistent_storage` set) starts on a Mac
    reservation. With the `sandbox-macos-persistent` flag off it returns 403
    `feature_disabled`. A start first takes a free slot on a Mac the project
    already paid for, which buys nothing. With no free slot it returns 402
    `mac_purchase_required`, with the live price, unless this call sends
    `reservation: {"accept_minimum_charge": true}`. With that consent Meadow
    checks the live price against its table, records the 24 hour price for the
    calling key before Daytona is asked, and then buys. A key with a dollar limit,
    a key under one, or a project under a hard budget gets 403
    `key_spend_price_unknown` for a start that would buy, while no Daytona bill has
    confirmed what a Mac costs. A retry after an unclear answer replays the same
    purchase and is not charged twice. Past `storage_expires_at` it returns 409
    `storage_expired`.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineResumeRequest | Unset): Optional resume options.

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
    body: MachineResumeRequest | Unset = UNSET,
) -> Error | Machine | None:
    """Resume a paused machine

     Starts a `paused` machine again on the same provider. The files are as they were.
    Only a machine created with `memory_pause` is promised that its processes
    continue. After a files-only pause, processes may start fresh, and on some
    providers they continue. The machine becomes `running`, `paused_at` becomes null, and
    `resumed_at` is set to the UTC resume timestamp.
    Resuming a `running` machine changes nothing and returns it. Any other status
    returns 409, and so does a paused machine past its `expires_at`, which Meadow is
    ending. The request body is optional; pass `{"reboot": true}` to discard a
    saved memory image and boot from disk on providers that support it (E2B).
    When E2B will not restore a memory snapshot because the guest agent was
    unresponsive at the pause, the resume returns 409 with a message that says to
    resume with `reboot: true`.

    A persistent macOS machine (`persistent_storage` set) starts on a Mac
    reservation. With the `sandbox-macos-persistent` flag off it returns 403
    `feature_disabled`. A start first takes a free slot on a Mac the project
    already paid for, which buys nothing. With no free slot it returns 402
    `mac_purchase_required`, with the live price, unless this call sends
    `reservation: {"accept_minimum_charge": true}`. With that consent Meadow
    checks the live price against its table, records the 24 hour price for the
    calling key before Daytona is asked, and then buys. A key with a dollar limit,
    a key under one, or a project under a hard budget gets 403
    `key_spend_price_unknown` for a start that would buy, while no Daytona bill has
    confirmed what a Mac costs. A retry after an unclear answer replays the same
    purchase and is not charged twice. Past `storage_expires_at` it returns 409
    `storage_expired`.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineResumeRequest | Unset): Optional resume options.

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
