from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.snapshot import Snapshot
from ...models.snapshot_create import SnapshotCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    body: SnapshotCreate | Unset = UNSET,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 600,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    params: dict[str, Any] = {}

    params["wait"] = wait

    params["wait_timeout_seconds"] = wait_timeout_seconds

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/snapshot".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
        "params": params,
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Snapshot:
    if response.status_code == 201:
        response_201 = Snapshot.from_dict(response.json())

        return response_201

    if response.status_code == 202:
        response_202 = Snapshot.from_dict(response.json())

        return response_202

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Snapshot]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SnapshotCreate | Unset = UNSET,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 600,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Snapshot]:
    """Take a snapshot of a sandbox

     Saves the sandbox's files, and its memory when `memory` is true. Start new
    sandboxes from it with `snapshot_id` on `POST /v1/sandboxes`, also many at once
    with `count`. A snapshot stays on the provider and key of its sandbox, so a
    sandbox started from it runs there too.

    - `memory: false` (default): files only. The source sandbox keeps running.
      Needs the `snapshot` capability.
    - `memory: true`: files, memory and processes. Needs the `memory_snapshot`
      capability, and on Modal the sandbox must have been created with
      `capabilities: ["memory_snapshot"]`. Modal ends the source sandbox when it takes
      a memory snapshot, so on Modal send `end_sandbox: true` to allow that. Without
      it the call returns 400 with code `unsupported`. The source sandbox then becomes
      `terminated` and the snapshot reads `sandbox_ended: true`.
    - Vercel (`snapshot_and_stop`, behind the feature flag `sandbox-snapshots-vercel`,
      off by default; while it is off the call returns 403 `feature_disabled`): a
      snapshot saves the files and stops the source sandbox, so send `end_sandbox: true`,
      or the call returns 400 `unsupported`. Meadow then deletes the source, settles its
      hold, and the snapshot reads `sandbox_ended: true`. Files only: `memory: true` and
      `path` return 400. A sandbox created with `egress_secrets` returns 400
      `unsupported`. Vercel bills snapshot storage on your team, and Meadow does not
      count it toward a spend limit, so when the key or a key above it has a spend
      limit, or the project a hard budget, the snapshot is kept at most 7 days (the
      default then) and a larger `ttl_seconds` returns 400. No configuration lists
      `snapshot_and_stop` yet.

    A sandbox that holds credentials Meadow put there, such as an agent sign-in
    (`agent`), cannot be snapshotted yet: the call returns 400 with code
    `unsupported`. A copy would carry those credentials to every sandbox started
    from it.

    Returns 201 when the snapshot is `ready` in the answer, and 202 with `status`
    `creating` otherwise. Poll `GET /v1/snapshots/{snapshot_id}`, or add `?wait=true`.
    A source sandbox that is not `running` returns 409.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 600.
        idempotency_key (str | Unset):
        body (SnapshotCreate | Unset): The body of `POST /v1/sandboxes/{sandbox_id}/snapshot`.
            Every field is optional. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Snapshot]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        body=body,
        wait=wait,
        wait_timeout_seconds=wait_timeout_seconds,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SnapshotCreate | Unset = UNSET,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 600,
    idempotency_key: str | Unset = UNSET,
) -> Error | Snapshot | None:
    """Take a snapshot of a sandbox

     Saves the sandbox's files, and its memory when `memory` is true. Start new
    sandboxes from it with `snapshot_id` on `POST /v1/sandboxes`, also many at once
    with `count`. A snapshot stays on the provider and key of its sandbox, so a
    sandbox started from it runs there too.

    - `memory: false` (default): files only. The source sandbox keeps running.
      Needs the `snapshot` capability.
    - `memory: true`: files, memory and processes. Needs the `memory_snapshot`
      capability, and on Modal the sandbox must have been created with
      `capabilities: ["memory_snapshot"]`. Modal ends the source sandbox when it takes
      a memory snapshot, so on Modal send `end_sandbox: true` to allow that. Without
      it the call returns 400 with code `unsupported`. The source sandbox then becomes
      `terminated` and the snapshot reads `sandbox_ended: true`.
    - Vercel (`snapshot_and_stop`, behind the feature flag `sandbox-snapshots-vercel`,
      off by default; while it is off the call returns 403 `feature_disabled`): a
      snapshot saves the files and stops the source sandbox, so send `end_sandbox: true`,
      or the call returns 400 `unsupported`. Meadow then deletes the source, settles its
      hold, and the snapshot reads `sandbox_ended: true`. Files only: `memory: true` and
      `path` return 400. A sandbox created with `egress_secrets` returns 400
      `unsupported`. Vercel bills snapshot storage on your team, and Meadow does not
      count it toward a spend limit, so when the key or a key above it has a spend
      limit, or the project a hard budget, the snapshot is kept at most 7 days (the
      default then) and a larger `ttl_seconds` returns 400. No configuration lists
      `snapshot_and_stop` yet.

    A sandbox that holds credentials Meadow put there, such as an agent sign-in
    (`agent`), cannot be snapshotted yet: the call returns 400 with code
    `unsupported`. A copy would carry those credentials to every sandbox started
    from it.

    Returns 201 when the snapshot is `ready` in the answer, and 202 with `status`
    `creating` otherwise. Poll `GET /v1/snapshots/{snapshot_id}`, or add `?wait=true`.
    A source sandbox that is not `running` returns 409.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 600.
        idempotency_key (str | Unset):
        body (SnapshotCreate | Unset): The body of `POST /v1/sandboxes/{sandbox_id}/snapshot`.
            Every field is optional. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Snapshot
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        body=body,
        wait=wait,
        wait_timeout_seconds=wait_timeout_seconds,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SnapshotCreate | Unset = UNSET,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 600,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Snapshot]:
    """Take a snapshot of a sandbox

     Saves the sandbox's files, and its memory when `memory` is true. Start new
    sandboxes from it with `snapshot_id` on `POST /v1/sandboxes`, also many at once
    with `count`. A snapshot stays on the provider and key of its sandbox, so a
    sandbox started from it runs there too.

    - `memory: false` (default): files only. The source sandbox keeps running.
      Needs the `snapshot` capability.
    - `memory: true`: files, memory and processes. Needs the `memory_snapshot`
      capability, and on Modal the sandbox must have been created with
      `capabilities: ["memory_snapshot"]`. Modal ends the source sandbox when it takes
      a memory snapshot, so on Modal send `end_sandbox: true` to allow that. Without
      it the call returns 400 with code `unsupported`. The source sandbox then becomes
      `terminated` and the snapshot reads `sandbox_ended: true`.
    - Vercel (`snapshot_and_stop`, behind the feature flag `sandbox-snapshots-vercel`,
      off by default; while it is off the call returns 403 `feature_disabled`): a
      snapshot saves the files and stops the source sandbox, so send `end_sandbox: true`,
      or the call returns 400 `unsupported`. Meadow then deletes the source, settles its
      hold, and the snapshot reads `sandbox_ended: true`. Files only: `memory: true` and
      `path` return 400. A sandbox created with `egress_secrets` returns 400
      `unsupported`. Vercel bills snapshot storage on your team, and Meadow does not
      count it toward a spend limit, so when the key or a key above it has a spend
      limit, or the project a hard budget, the snapshot is kept at most 7 days (the
      default then) and a larger `ttl_seconds` returns 400. No configuration lists
      `snapshot_and_stop` yet.

    A sandbox that holds credentials Meadow put there, such as an agent sign-in
    (`agent`), cannot be snapshotted yet: the call returns 400 with code
    `unsupported`. A copy would carry those credentials to every sandbox started
    from it.

    Returns 201 when the snapshot is `ready` in the answer, and 202 with `status`
    `creating` otherwise. Poll `GET /v1/snapshots/{snapshot_id}`, or add `?wait=true`.
    A source sandbox that is not `running` returns 409.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 600.
        idempotency_key (str | Unset):
        body (SnapshotCreate | Unset): The body of `POST /v1/sandboxes/{sandbox_id}/snapshot`.
            Every field is optional. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Snapshot]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        body=body,
        wait=wait,
        wait_timeout_seconds=wait_timeout_seconds,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SnapshotCreate | Unset = UNSET,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 600,
    idempotency_key: str | Unset = UNSET,
) -> Error | Snapshot | None:
    """Take a snapshot of a sandbox

     Saves the sandbox's files, and its memory when `memory` is true. Start new
    sandboxes from it with `snapshot_id` on `POST /v1/sandboxes`, also many at once
    with `count`. A snapshot stays on the provider and key of its sandbox, so a
    sandbox started from it runs there too.

    - `memory: false` (default): files only. The source sandbox keeps running.
      Needs the `snapshot` capability.
    - `memory: true`: files, memory and processes. Needs the `memory_snapshot`
      capability, and on Modal the sandbox must have been created with
      `capabilities: ["memory_snapshot"]`. Modal ends the source sandbox when it takes
      a memory snapshot, so on Modal send `end_sandbox: true` to allow that. Without
      it the call returns 400 with code `unsupported`. The source sandbox then becomes
      `terminated` and the snapshot reads `sandbox_ended: true`.
    - Vercel (`snapshot_and_stop`, behind the feature flag `sandbox-snapshots-vercel`,
      off by default; while it is off the call returns 403 `feature_disabled`): a
      snapshot saves the files and stops the source sandbox, so send `end_sandbox: true`,
      or the call returns 400 `unsupported`. Meadow then deletes the source, settles its
      hold, and the snapshot reads `sandbox_ended: true`. Files only: `memory: true` and
      `path` return 400. A sandbox created with `egress_secrets` returns 400
      `unsupported`. Vercel bills snapshot storage on your team, and Meadow does not
      count it toward a spend limit, so when the key or a key above it has a spend
      limit, or the project a hard budget, the snapshot is kept at most 7 days (the
      default then) and a larger `ttl_seconds` returns 400. No configuration lists
      `snapshot_and_stop` yet.

    A sandbox that holds credentials Meadow put there, such as an agent sign-in
    (`agent`), cannot be snapshotted yet: the call returns 400 with code
    `unsupported`. A copy would carry those credentials to every sandbox started
    from it.

    Returns 201 when the snapshot is `ready` in the answer, and 202 with `status`
    `creating` otherwise. Poll `GET /v1/snapshots/{snapshot_id}`, or add `?wait=true`.
    A source sandbox that is not `running` returns 409.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 600.
        idempotency_key (str | Unset):
        body (SnapshotCreate | Unset): The body of `POST /v1/sandboxes/{sandbox_id}/snapshot`.
            Every field is optional. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Snapshot
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            body=body,
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
        )
    ).parsed
