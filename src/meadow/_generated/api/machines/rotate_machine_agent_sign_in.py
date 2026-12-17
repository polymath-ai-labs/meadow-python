from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_agent_sign_in_rotation import MachineAgentSignInRotation
from ...models.rotate_machine_agent_sign_in_request import RotateMachineAgentSignInRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    machine_id: str,
    *,
    body: RotateMachineAgentSignInRequest,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/agent-sign-in/rotate".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MachineAgentSignInRotation:
    if response.status_code == 200:
        response_200 = MachineAgentSignInRotation.from_dict(response.json())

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
) -> Response[Error | MachineAgentSignInRotation]:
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
    body: RotateMachineAgentSignInRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | MachineAgentSignInRotation]:
    """Switch the active sign-in of a private machine, or report a rate limit

     Switches the active `claude-code` sign-in of a running `private_owner_only`
    machine to another member of its pool, without rebuilding the machine. Only the
    person who owns the machine can call it. Meadow installs the new sign-in in
    `$HOME/.claude/settings.json` (mode 0600) with an atomic rename and keeps no copy
    of the previous file.

    `expected_generation` must be the machine's current `generation` (see
    `agent_sign_in_pools` on `GET /v1/machines/{machine_id}`). A stale generation
    returns 409. With `sign_in`, Meadow takes that member or refuses; it never falls
    through to another. Without it, Meadow takes the member no pick has used for
    longest, skipping the active one, any that is cooling down, and any that was
    replaced, deleted or moved since the pool was attached. When every other valid
    member is cooling down it returns 429 `agent_sign_in_cooling` with
    `retry-after` and `details.retry_at`. When none is valid it returns 409
    `agent_sign_in_unavailable`.

    `reason: rate_limited` reports a confirmed limit of the active sign-in first.
    Send `report_seq`, the machine's `next_report_seq`, and optionally
    `retry_after_seconds` (5 minutes when left out). Every copy of that sign-in, in
    any project, is skipped until the reset, including by new machines. A reset over
    24 hours puts the sign-in on a review hold instead, until you store a fresh one.
    A report never shortens an active reset. The sequence is consumed even when the
    switch then fails, or with `report_only: true`, which records the report and
    switches nothing. A machine with a single owner-only sign-in can report but not
    switch.

    A running `claude` keeps the sign-in it started with. Finish or stop the
    current turn, then start the client again (`restart_required`). Meadow never
    reruns a turn.

    `Idempotency-Key` is required. A retry with the same key and body returns the
    recorded outcome and never switches again. A switch interrupted after the
    rename is finished, or undone, by the next switch on the machine, from digests
    Meadow keeps of the file before and after. When the file changed in between,
    Meadow leaves it alone and returns 409 until the owner attaches a sign-in again
    with `replace: true`.

    Records `machine.agent_sign_in_reported` and `machine.agent_sign_in_switched`
    audit log entries, never the sign-in. Behind the `agent-sign-in-pools` feature
    flag, off by default (403 `feature_disabled`).

    Scope: `machines` (a key created by the machine's owner), or the signed-in owner
    in the dashboard (with `x-meadow-project`).

    Args:
        machine_id (str):
        idempotency_key (str | Unset):
        body (RotateMachineAgentSignInRequest): Request body for `POST
            /v1/machines/{machine_id}/agent-sign-in/rotate`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineAgentSignInRotation]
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
    body: RotateMachineAgentSignInRequest,
    idempotency_key: str | Unset = UNSET,
) -> Error | MachineAgentSignInRotation | None:
    """Switch the active sign-in of a private machine, or report a rate limit

     Switches the active `claude-code` sign-in of a running `private_owner_only`
    machine to another member of its pool, without rebuilding the machine. Only the
    person who owns the machine can call it. Meadow installs the new sign-in in
    `$HOME/.claude/settings.json` (mode 0600) with an atomic rename and keeps no copy
    of the previous file.

    `expected_generation` must be the machine's current `generation` (see
    `agent_sign_in_pools` on `GET /v1/machines/{machine_id}`). A stale generation
    returns 409. With `sign_in`, Meadow takes that member or refuses; it never falls
    through to another. Without it, Meadow takes the member no pick has used for
    longest, skipping the active one, any that is cooling down, and any that was
    replaced, deleted or moved since the pool was attached. When every other valid
    member is cooling down it returns 429 `agent_sign_in_cooling` with
    `retry-after` and `details.retry_at`. When none is valid it returns 409
    `agent_sign_in_unavailable`.

    `reason: rate_limited` reports a confirmed limit of the active sign-in first.
    Send `report_seq`, the machine's `next_report_seq`, and optionally
    `retry_after_seconds` (5 minutes when left out). Every copy of that sign-in, in
    any project, is skipped until the reset, including by new machines. A reset over
    24 hours puts the sign-in on a review hold instead, until you store a fresh one.
    A report never shortens an active reset. The sequence is consumed even when the
    switch then fails, or with `report_only: true`, which records the report and
    switches nothing. A machine with a single owner-only sign-in can report but not
    switch.

    A running `claude` keeps the sign-in it started with. Finish or stop the
    current turn, then start the client again (`restart_required`). Meadow never
    reruns a turn.

    `Idempotency-Key` is required. A retry with the same key and body returns the
    recorded outcome and never switches again. A switch interrupted after the
    rename is finished, or undone, by the next switch on the machine, from digests
    Meadow keeps of the file before and after. When the file changed in between,
    Meadow leaves it alone and returns 409 until the owner attaches a sign-in again
    with `replace: true`.

    Records `machine.agent_sign_in_reported` and `machine.agent_sign_in_switched`
    audit log entries, never the sign-in. Behind the `agent-sign-in-pools` feature
    flag, off by default (403 `feature_disabled`).

    Scope: `machines` (a key created by the machine's owner), or the signed-in owner
    in the dashboard (with `x-meadow-project`).

    Args:
        machine_id (str):
        idempotency_key (str | Unset):
        body (RotateMachineAgentSignInRequest): Request body for `POST
            /v1/machines/{machine_id}/agent-sign-in/rotate`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineAgentSignInRotation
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
    body: RotateMachineAgentSignInRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | MachineAgentSignInRotation]:
    """Switch the active sign-in of a private machine, or report a rate limit

     Switches the active `claude-code` sign-in of a running `private_owner_only`
    machine to another member of its pool, without rebuilding the machine. Only the
    person who owns the machine can call it. Meadow installs the new sign-in in
    `$HOME/.claude/settings.json` (mode 0600) with an atomic rename and keeps no copy
    of the previous file.

    `expected_generation` must be the machine's current `generation` (see
    `agent_sign_in_pools` on `GET /v1/machines/{machine_id}`). A stale generation
    returns 409. With `sign_in`, Meadow takes that member or refuses; it never falls
    through to another. Without it, Meadow takes the member no pick has used for
    longest, skipping the active one, any that is cooling down, and any that was
    replaced, deleted or moved since the pool was attached. When every other valid
    member is cooling down it returns 429 `agent_sign_in_cooling` with
    `retry-after` and `details.retry_at`. When none is valid it returns 409
    `agent_sign_in_unavailable`.

    `reason: rate_limited` reports a confirmed limit of the active sign-in first.
    Send `report_seq`, the machine's `next_report_seq`, and optionally
    `retry_after_seconds` (5 minutes when left out). Every copy of that sign-in, in
    any project, is skipped until the reset, including by new machines. A reset over
    24 hours puts the sign-in on a review hold instead, until you store a fresh one.
    A report never shortens an active reset. The sequence is consumed even when the
    switch then fails, or with `report_only: true`, which records the report and
    switches nothing. A machine with a single owner-only sign-in can report but not
    switch.

    A running `claude` keeps the sign-in it started with. Finish or stop the
    current turn, then start the client again (`restart_required`). Meadow never
    reruns a turn.

    `Idempotency-Key` is required. A retry with the same key and body returns the
    recorded outcome and never switches again. A switch interrupted after the
    rename is finished, or undone, by the next switch on the machine, from digests
    Meadow keeps of the file before and after. When the file changed in between,
    Meadow leaves it alone and returns 409 until the owner attaches a sign-in again
    with `replace: true`.

    Records `machine.agent_sign_in_reported` and `machine.agent_sign_in_switched`
    audit log entries, never the sign-in. Behind the `agent-sign-in-pools` feature
    flag, off by default (403 `feature_disabled`).

    Scope: `machines` (a key created by the machine's owner), or the signed-in owner
    in the dashboard (with `x-meadow-project`).

    Args:
        machine_id (str):
        idempotency_key (str | Unset):
        body (RotateMachineAgentSignInRequest): Request body for `POST
            /v1/machines/{machine_id}/agent-sign-in/rotate`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineAgentSignInRotation]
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
    body: RotateMachineAgentSignInRequest,
    idempotency_key: str | Unset = UNSET,
) -> Error | MachineAgentSignInRotation | None:
    """Switch the active sign-in of a private machine, or report a rate limit

     Switches the active `claude-code` sign-in of a running `private_owner_only`
    machine to another member of its pool, without rebuilding the machine. Only the
    person who owns the machine can call it. Meadow installs the new sign-in in
    `$HOME/.claude/settings.json` (mode 0600) with an atomic rename and keeps no copy
    of the previous file.

    `expected_generation` must be the machine's current `generation` (see
    `agent_sign_in_pools` on `GET /v1/machines/{machine_id}`). A stale generation
    returns 409. With `sign_in`, Meadow takes that member or refuses; it never falls
    through to another. Without it, Meadow takes the member no pick has used for
    longest, skipping the active one, any that is cooling down, and any that was
    replaced, deleted or moved since the pool was attached. When every other valid
    member is cooling down it returns 429 `agent_sign_in_cooling` with
    `retry-after` and `details.retry_at`. When none is valid it returns 409
    `agent_sign_in_unavailable`.

    `reason: rate_limited` reports a confirmed limit of the active sign-in first.
    Send `report_seq`, the machine's `next_report_seq`, and optionally
    `retry_after_seconds` (5 minutes when left out). Every copy of that sign-in, in
    any project, is skipped until the reset, including by new machines. A reset over
    24 hours puts the sign-in on a review hold instead, until you store a fresh one.
    A report never shortens an active reset. The sequence is consumed even when the
    switch then fails, or with `report_only: true`, which records the report and
    switches nothing. A machine with a single owner-only sign-in can report but not
    switch.

    A running `claude` keeps the sign-in it started with. Finish or stop the
    current turn, then start the client again (`restart_required`). Meadow never
    reruns a turn.

    `Idempotency-Key` is required. A retry with the same key and body returns the
    recorded outcome and never switches again. A switch interrupted after the
    rename is finished, or undone, by the next switch on the machine, from digests
    Meadow keeps of the file before and after. When the file changed in between,
    Meadow leaves it alone and returns 409 until the owner attaches a sign-in again
    with `replace: true`.

    Records `machine.agent_sign_in_reported` and `machine.agent_sign_in_switched`
    audit log entries, never the sign-in. Behind the `agent-sign-in-pools` feature
    flag, off by default (403 `feature_disabled`).

    Scope: `machines` (a key created by the machine's owner), or the signed-in owner
    in the dashboard (with `x-meadow-project`).

    Args:
        machine_id (str):
        idempotency_key (str | Unset):
        body (RotateMachineAgentSignInRequest): Request body for `POST
            /v1/machines/{machine_id}/agent-sign-in/rotate`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineAgentSignInRotation
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
