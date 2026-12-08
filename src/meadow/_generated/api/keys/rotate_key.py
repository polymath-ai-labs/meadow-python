from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.key_rotate import KeyRotate
from ...models.rotated_key import RotatedKey
from ...types import UNSET, Response, Unset


def _get_kwargs(
    key_id: str,
    *,
    body: KeyRotate | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/keys/{key_id}/rotate".format(
            key_id=quote(str(key_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | RotatedKey:
    if response.status_code == 200:
        response_200 = RotatedKey.from_dict(response.json())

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

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | RotatedKey]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    key_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeyRotate | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | RotatedKey]:
    """Give a key a new secret

     Replaces the key's secret and returns the new one. Shown once. The key id, its
    project, scopes, limits, counters, `expires_at` and every key minted from it
    stay as they are, and usage records keep the same `key_id`.

    `grace_period_seconds` keeps the old secret working for that long, so you can
    deploy the new one first. Left out or 0, the old secret stops at once. The
    most is 604800 (7 days). The grace period never runs past the key's
    `expires_at`. While it runs, `previous_secret_expires_at` on the key says when
    the old secret stops.

    A key keeps one old secret. Rotating again inside a grace period ends the
    earlier old secret at once. Both secrets are the same key: a revoked, disabled
    or expired key is refused through either one, and both count against the same
    limits.

    Send `Idempotency-Key` so a lost response can be retried. A retry within one
    hour by the same caller with the same value and grace period gives the key
    another new secret and leaves the old secret as the first call left it: with a
    grace period it keeps working until the same end. The response carries
    `Idempotent-Replayed: true`, and the secret of the earlier response stops at
    once. Meadow stores only hashes, so it cannot return the first secret again.
    Without the header, a second rotation inside a grace period ends the old
    secret at once. A key that rotates itself with no grace period cannot retry:
    its old secret stopped with the first call. Use a grace period, or another
    admin key.

    A key that rotates itself is checked again once the key is locked: a
    rotation sent with a secret that another rotation cut off meanwhile returns
    401 `api_key_invalid`, and one sent with the key's previous secret returns
    409 unless it is the retry above. So a rotation racing an owner's rotation
    with no grace period never leaves its own secret working, and two
    rotations sent together with one secret rotate the key once.

    Scope: `admin`. The new secret carries the key's authority, so a key can
    rotate itself and the keys minted from it at any depth, except when the
    calling key is under zero data retention (on the key or on its project)
    and the target key is not. A key with `zdr` set can rotate another key
    only when that key also has `zdr` on (directly or inherited). A key in a
    `zdr` project can rotate another key only when that key is in the same
    `zdr` project or has `zdr` on (directly or inherited). Outside its own
    descendants, a key can rotate another key only when it has no limit of
    its own (`max_requests`, `max_tokens`, `max_machines`, `limit`,
    `max_egress_gb`), because those count only its own tree, and when the
    other key holds no scope, model or provider the calling key lacks,
    expires no later, and is below every key with a limit above the calling
    key. Otherwise the call
    returns 403 `key_grant_exceeds_parent` and nothing changes. A signed-in
    person rotates by role: `owner` and `admin` any key, `member` the keys
    they minted.

    Args:
        key_id (str):
        idempotency_key (str | Unset):
        body (KeyRotate | Unset): How long the secret being replaced keeps working. Every field is
            optional.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RotatedKey]
    """

    kwargs = _get_kwargs(
        key_id=key_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    key_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeyRotate | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Error | RotatedKey | None:
    """Give a key a new secret

     Replaces the key's secret and returns the new one. Shown once. The key id, its
    project, scopes, limits, counters, `expires_at` and every key minted from it
    stay as they are, and usage records keep the same `key_id`.

    `grace_period_seconds` keeps the old secret working for that long, so you can
    deploy the new one first. Left out or 0, the old secret stops at once. The
    most is 604800 (7 days). The grace period never runs past the key's
    `expires_at`. While it runs, `previous_secret_expires_at` on the key says when
    the old secret stops.

    A key keeps one old secret. Rotating again inside a grace period ends the
    earlier old secret at once. Both secrets are the same key: a revoked, disabled
    or expired key is refused through either one, and both count against the same
    limits.

    Send `Idempotency-Key` so a lost response can be retried. A retry within one
    hour by the same caller with the same value and grace period gives the key
    another new secret and leaves the old secret as the first call left it: with a
    grace period it keeps working until the same end. The response carries
    `Idempotent-Replayed: true`, and the secret of the earlier response stops at
    once. Meadow stores only hashes, so it cannot return the first secret again.
    Without the header, a second rotation inside a grace period ends the old
    secret at once. A key that rotates itself with no grace period cannot retry:
    its old secret stopped with the first call. Use a grace period, or another
    admin key.

    A key that rotates itself is checked again once the key is locked: a
    rotation sent with a secret that another rotation cut off meanwhile returns
    401 `api_key_invalid`, and one sent with the key's previous secret returns
    409 unless it is the retry above. So a rotation racing an owner's rotation
    with no grace period never leaves its own secret working, and two
    rotations sent together with one secret rotate the key once.

    Scope: `admin`. The new secret carries the key's authority, so a key can
    rotate itself and the keys minted from it at any depth, except when the
    calling key is under zero data retention (on the key or on its project)
    and the target key is not. A key with `zdr` set can rotate another key
    only when that key also has `zdr` on (directly or inherited). A key in a
    `zdr` project can rotate another key only when that key is in the same
    `zdr` project or has `zdr` on (directly or inherited). Outside its own
    descendants, a key can rotate another key only when it has no limit of
    its own (`max_requests`, `max_tokens`, `max_machines`, `limit`,
    `max_egress_gb`), because those count only its own tree, and when the
    other key holds no scope, model or provider the calling key lacks,
    expires no later, and is below every key with a limit above the calling
    key. Otherwise the call
    returns 403 `key_grant_exceeds_parent` and nothing changes. A signed-in
    person rotates by role: `owner` and `admin` any key, `member` the keys
    they minted.

    Args:
        key_id (str):
        idempotency_key (str | Unset):
        body (KeyRotate | Unset): How long the secret being replaced keeps working. Every field is
            optional.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RotatedKey
    """

    return sync_detailed(
        key_id=key_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    key_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeyRotate | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | RotatedKey]:
    """Give a key a new secret

     Replaces the key's secret and returns the new one. Shown once. The key id, its
    project, scopes, limits, counters, `expires_at` and every key minted from it
    stay as they are, and usage records keep the same `key_id`.

    `grace_period_seconds` keeps the old secret working for that long, so you can
    deploy the new one first. Left out or 0, the old secret stops at once. The
    most is 604800 (7 days). The grace period never runs past the key's
    `expires_at`. While it runs, `previous_secret_expires_at` on the key says when
    the old secret stops.

    A key keeps one old secret. Rotating again inside a grace period ends the
    earlier old secret at once. Both secrets are the same key: a revoked, disabled
    or expired key is refused through either one, and both count against the same
    limits.

    Send `Idempotency-Key` so a lost response can be retried. A retry within one
    hour by the same caller with the same value and grace period gives the key
    another new secret and leaves the old secret as the first call left it: with a
    grace period it keeps working until the same end. The response carries
    `Idempotent-Replayed: true`, and the secret of the earlier response stops at
    once. Meadow stores only hashes, so it cannot return the first secret again.
    Without the header, a second rotation inside a grace period ends the old
    secret at once. A key that rotates itself with no grace period cannot retry:
    its old secret stopped with the first call. Use a grace period, or another
    admin key.

    A key that rotates itself is checked again once the key is locked: a
    rotation sent with a secret that another rotation cut off meanwhile returns
    401 `api_key_invalid`, and one sent with the key's previous secret returns
    409 unless it is the retry above. So a rotation racing an owner's rotation
    with no grace period never leaves its own secret working, and two
    rotations sent together with one secret rotate the key once.

    Scope: `admin`. The new secret carries the key's authority, so a key can
    rotate itself and the keys minted from it at any depth, except when the
    calling key is under zero data retention (on the key or on its project)
    and the target key is not. A key with `zdr` set can rotate another key
    only when that key also has `zdr` on (directly or inherited). A key in a
    `zdr` project can rotate another key only when that key is in the same
    `zdr` project or has `zdr` on (directly or inherited). Outside its own
    descendants, a key can rotate another key only when it has no limit of
    its own (`max_requests`, `max_tokens`, `max_machines`, `limit`,
    `max_egress_gb`), because those count only its own tree, and when the
    other key holds no scope, model or provider the calling key lacks,
    expires no later, and is below every key with a limit above the calling
    key. Otherwise the call
    returns 403 `key_grant_exceeds_parent` and nothing changes. A signed-in
    person rotates by role: `owner` and `admin` any key, `member` the keys
    they minted.

    Args:
        key_id (str):
        idempotency_key (str | Unset):
        body (KeyRotate | Unset): How long the secret being replaced keeps working. Every field is
            optional.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RotatedKey]
    """

    kwargs = _get_kwargs(
        key_id=key_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    key_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeyRotate | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Error | RotatedKey | None:
    """Give a key a new secret

     Replaces the key's secret and returns the new one. Shown once. The key id, its
    project, scopes, limits, counters, `expires_at` and every key minted from it
    stay as they are, and usage records keep the same `key_id`.

    `grace_period_seconds` keeps the old secret working for that long, so you can
    deploy the new one first. Left out or 0, the old secret stops at once. The
    most is 604800 (7 days). The grace period never runs past the key's
    `expires_at`. While it runs, `previous_secret_expires_at` on the key says when
    the old secret stops.

    A key keeps one old secret. Rotating again inside a grace period ends the
    earlier old secret at once. Both secrets are the same key: a revoked, disabled
    or expired key is refused through either one, and both count against the same
    limits.

    Send `Idempotency-Key` so a lost response can be retried. A retry within one
    hour by the same caller with the same value and grace period gives the key
    another new secret and leaves the old secret as the first call left it: with a
    grace period it keeps working until the same end. The response carries
    `Idempotent-Replayed: true`, and the secret of the earlier response stops at
    once. Meadow stores only hashes, so it cannot return the first secret again.
    Without the header, a second rotation inside a grace period ends the old
    secret at once. A key that rotates itself with no grace period cannot retry:
    its old secret stopped with the first call. Use a grace period, or another
    admin key.

    A key that rotates itself is checked again once the key is locked: a
    rotation sent with a secret that another rotation cut off meanwhile returns
    401 `api_key_invalid`, and one sent with the key's previous secret returns
    409 unless it is the retry above. So a rotation racing an owner's rotation
    with no grace period never leaves its own secret working, and two
    rotations sent together with one secret rotate the key once.

    Scope: `admin`. The new secret carries the key's authority, so a key can
    rotate itself and the keys minted from it at any depth, except when the
    calling key is under zero data retention (on the key or on its project)
    and the target key is not. A key with `zdr` set can rotate another key
    only when that key also has `zdr` on (directly or inherited). A key in a
    `zdr` project can rotate another key only when that key is in the same
    `zdr` project or has `zdr` on (directly or inherited). Outside its own
    descendants, a key can rotate another key only when it has no limit of
    its own (`max_requests`, `max_tokens`, `max_machines`, `limit`,
    `max_egress_gb`), because those count only its own tree, and when the
    other key holds no scope, model or provider the calling key lacks,
    expires no later, and is below every key with a limit above the calling
    key. Otherwise the call
    returns 403 `key_grant_exceeds_parent` and nothing changes. A signed-in
    person rotates by role: `owner` and `admin` any key, `member` the keys
    they minted.

    Args:
        key_id (str):
        idempotency_key (str | Unset):
        body (KeyRotate | Unset): How long the secret being replaced keeps working. Every field is
            optional.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RotatedKey
    """

    return (
        await asyncio_detailed(
            key_id=key_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
