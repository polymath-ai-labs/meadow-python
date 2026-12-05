from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    key_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/keys/{key_id}".format(
            key_id=quote(str(key_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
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
) -> Response[Any | Error]:
    """Revoke an API key and every key minted from it

     Revokes the key at once. Requests that use it afterwards return 401. The key
    stays in `GET /v1/keys` with `revoked_at` set. Safe to call twice.

    Every key minted from it is revoked in the same step, at any depth: the keys it
    minted, the keys those minted, and so on. `parent_key_id` on a key shows the
    tree. Before 2026-11-24 the minted keys stayed alive. A minted key that was live
    under a key revoked before that date is still live: revoke it by its own id.

    Sandboxes the key made keep running. A sandbox belongs to its project, so it
    runs until its timeout or a delete, and any other key of the project with the
    `sandboxes` scope can still run commands in it or delete it. After revoking a
    leaked key, list the project's sandboxes with `GET /v1/sandboxes?status=running`
    and delete the ones you do not expect. Switching a key off with `disabled` leaves
    its sandboxes running too. Only `limit_action: stop_sandboxes` stops them, and
    only when a limit is spent.

    Returns 409 when the revoke would leave the account with no admin key that is
    neither revoked nor expired. That counts the admin keys below this one, which
    would be revoked with it. Mint another admin key from a key that stays first.
    An account owner signed in to the dashboard may revoke the last admin key
    while at least one active owner remains on the account.

    Scope: `admin`. A key can revoke only keys it may rotate (see `rotateKey`):
    itself, the keys minted from it at any depth, and another key only when the
    calling key has no limit of its own and the other key holds no scope, model
    or provider the calling key lacks, expires no later, and is below every key
    with a limit above the calling key. Otherwise the call returns 403
    `key_grant_exceeds_parent` and nothing is revoked. A signed-in person revokes
    by role.

    Args:
        key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        key_id=key_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    key_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Revoke an API key and every key minted from it

     Revokes the key at once. Requests that use it afterwards return 401. The key
    stays in `GET /v1/keys` with `revoked_at` set. Safe to call twice.

    Every key minted from it is revoked in the same step, at any depth: the keys it
    minted, the keys those minted, and so on. `parent_key_id` on a key shows the
    tree. Before 2026-11-24 the minted keys stayed alive. A minted key that was live
    under a key revoked before that date is still live: revoke it by its own id.

    Sandboxes the key made keep running. A sandbox belongs to its project, so it
    runs until its timeout or a delete, and any other key of the project with the
    `sandboxes` scope can still run commands in it or delete it. After revoking a
    leaked key, list the project's sandboxes with `GET /v1/sandboxes?status=running`
    and delete the ones you do not expect. Switching a key off with `disabled` leaves
    its sandboxes running too. Only `limit_action: stop_sandboxes` stops them, and
    only when a limit is spent.

    Returns 409 when the revoke would leave the account with no admin key that is
    neither revoked nor expired. That counts the admin keys below this one, which
    would be revoked with it. Mint another admin key from a key that stays first.
    An account owner signed in to the dashboard may revoke the last admin key
    while at least one active owner remains on the account.

    Scope: `admin`. A key can revoke only keys it may rotate (see `rotateKey`):
    itself, the keys minted from it at any depth, and another key only when the
    calling key has no limit of its own and the other key holds no scope, model
    or provider the calling key lacks, expires no later, and is below every key
    with a limit above the calling key. Otherwise the call returns 403
    `key_grant_exceeds_parent` and nothing is revoked. A signed-in person revokes
    by role.

    Args:
        key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        key_id=key_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    key_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Revoke an API key and every key minted from it

     Revokes the key at once. Requests that use it afterwards return 401. The key
    stays in `GET /v1/keys` with `revoked_at` set. Safe to call twice.

    Every key minted from it is revoked in the same step, at any depth: the keys it
    minted, the keys those minted, and so on. `parent_key_id` on a key shows the
    tree. Before 2026-11-24 the minted keys stayed alive. A minted key that was live
    under a key revoked before that date is still live: revoke it by its own id.

    Sandboxes the key made keep running. A sandbox belongs to its project, so it
    runs until its timeout or a delete, and any other key of the project with the
    `sandboxes` scope can still run commands in it or delete it. After revoking a
    leaked key, list the project's sandboxes with `GET /v1/sandboxes?status=running`
    and delete the ones you do not expect. Switching a key off with `disabled` leaves
    its sandboxes running too. Only `limit_action: stop_sandboxes` stops them, and
    only when a limit is spent.

    Returns 409 when the revoke would leave the account with no admin key that is
    neither revoked nor expired. That counts the admin keys below this one, which
    would be revoked with it. Mint another admin key from a key that stays first.
    An account owner signed in to the dashboard may revoke the last admin key
    while at least one active owner remains on the account.

    Scope: `admin`. A key can revoke only keys it may rotate (see `rotateKey`):
    itself, the keys minted from it at any depth, and another key only when the
    calling key has no limit of its own and the other key holds no scope, model
    or provider the calling key lacks, expires no later, and is below every key
    with a limit above the calling key. Otherwise the call returns 403
    `key_grant_exceeds_parent` and nothing is revoked. A signed-in person revokes
    by role.

    Args:
        key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        key_id=key_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    key_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Revoke an API key and every key minted from it

     Revokes the key at once. Requests that use it afterwards return 401. The key
    stays in `GET /v1/keys` with `revoked_at` set. Safe to call twice.

    Every key minted from it is revoked in the same step, at any depth: the keys it
    minted, the keys those minted, and so on. `parent_key_id` on a key shows the
    tree. Before 2026-11-24 the minted keys stayed alive. A minted key that was live
    under a key revoked before that date is still live: revoke it by its own id.

    Sandboxes the key made keep running. A sandbox belongs to its project, so it
    runs until its timeout or a delete, and any other key of the project with the
    `sandboxes` scope can still run commands in it or delete it. After revoking a
    leaked key, list the project's sandboxes with `GET /v1/sandboxes?status=running`
    and delete the ones you do not expect. Switching a key off with `disabled` leaves
    its sandboxes running too. Only `limit_action: stop_sandboxes` stops them, and
    only when a limit is spent.

    Returns 409 when the revoke would leave the account with no admin key that is
    neither revoked nor expired. That counts the admin keys below this one, which
    would be revoked with it. Mint another admin key from a key that stays first.
    An account owner signed in to the dashboard may revoke the last admin key
    while at least one active owner remains on the account.

    Scope: `admin`. A key can revoke only keys it may rotate (see `rotateKey`):
    itself, the keys minted from it at any depth, and another key only when the
    calling key has no limit of its own and the other key holds no scope, model
    or provider the calling key lacks, expires no later, and is below every key
    with a limit above the calling key. Otherwise the call returns 403
    `key_grant_exceeds_parent` and nothing is revoked. A signed-in person revokes
    by role.

    Args:
        key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            key_id=key_id,
            client=client,
        )
    ).parsed
