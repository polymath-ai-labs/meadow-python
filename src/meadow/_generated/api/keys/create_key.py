from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.create_key_response_201 import CreateKeyResponse201
from ...models.error import Error
from ...models.key_create import KeyCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: KeyCreate,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/keys",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreateKeyResponse201 | Error:
    if response.status_code == 201:
        response_201 = CreateKeyResponse201.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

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
) -> Response[CreateKeyResponse201 | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: KeyCreate,
    idempotency_key: str | Unset = UNSET,
) -> Response[CreateKeyResponse201 | Error]:
    """ Mint an API key

     Creates a key in the project named by `project_id`. The `secret` is returned
    once. Store it: Meadow keeps only a hash and cannot show it again.

    A key can only mint keys that are equal or narrower. The new key's scopes,
    `allowed_models`, limits, and expiry cannot exceed those of the key that makes
    this call, or the call returns 403. The new key's requests and tokens also count
    against the key that minted it and every key above that, so size a parent's
    limits for all of its children together.

    Rules:

    - Left out, `scopes` gives the new key the minting key's scopes among `models`
      and `sandboxes`. A key gets `admin` only when `scopes` names it. An empty
      `scopes` list returns 400.
    - `expires_at` must be in the future. Set it for a key that should end on its
      own, such as one passed into a sandbox in `env`.
    - `max_requests` and `max_tokens` are totals for the life of the key unless you
      set `limit_reset`. With `limit_reset` (`daily`, `weekly` or `monthly`) both
      counters go back to zero at the start of each period in UTC. Neither limit
      may be negative. A new key does not inherit `limit_reset` from the key that
      mints it.
    - A key with `max_tokens` changes what a model request must contain. See the
      Models section.
    - `max_sandboxes` caps how many sandboxes made by this key, and by keys minted
      from it, may be alive at once. It may not be negative, and a minted key's cap
      cannot be above the minting key's. A create past it returns 403
      `key_sandbox_limit_exceeded`. It is not reset by `limit_reset`.
    - Unknown fields return 400.
    - Revoking a key later revokes every key minted from it, at any depth. A
      revoked or disabled key cannot mint.
    - Send `Idempotency-Key` so a retry cannot mint a second key. A retry by the
      same API key with the same `Idempotency-Key` and body returns the first
      response with `Idempotent-Replayed: true` and **without `secret`**: Meadow
      keeps only a hash of a key and cannot show the secret again. If you lost the
      first response, revoke that key by its `id` and mint a new one with a new
      `Idempotency-Key`. The minting rules are checked again before a replay, so a
      key that may no longer mint this key gets 403 and no replay.

    Scope: `admin`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/keys" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"project_id":"'"$PROJECT_ID"'","name":"worker","scopes":["models","sandboxes"]}'
    ```

    Args:
        idempotency_key (str | Unset):
        body (KeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateKeyResponse201 | Error]
     """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: KeyCreate,
    idempotency_key: str | Unset = UNSET,
) -> CreateKeyResponse201 | Error | None:
    """ Mint an API key

     Creates a key in the project named by `project_id`. The `secret` is returned
    once. Store it: Meadow keeps only a hash and cannot show it again.

    A key can only mint keys that are equal or narrower. The new key's scopes,
    `allowed_models`, limits, and expiry cannot exceed those of the key that makes
    this call, or the call returns 403. The new key's requests and tokens also count
    against the key that minted it and every key above that, so size a parent's
    limits for all of its children together.

    Rules:

    - Left out, `scopes` gives the new key the minting key's scopes among `models`
      and `sandboxes`. A key gets `admin` only when `scopes` names it. An empty
      `scopes` list returns 400.
    - `expires_at` must be in the future. Set it for a key that should end on its
      own, such as one passed into a sandbox in `env`.
    - `max_requests` and `max_tokens` are totals for the life of the key unless you
      set `limit_reset`. With `limit_reset` (`daily`, `weekly` or `monthly`) both
      counters go back to zero at the start of each period in UTC. Neither limit
      may be negative. A new key does not inherit `limit_reset` from the key that
      mints it.
    - A key with `max_tokens` changes what a model request must contain. See the
      Models section.
    - `max_sandboxes` caps how many sandboxes made by this key, and by keys minted
      from it, may be alive at once. It may not be negative, and a minted key's cap
      cannot be above the minting key's. A create past it returns 403
      `key_sandbox_limit_exceeded`. It is not reset by `limit_reset`.
    - Unknown fields return 400.
    - Revoking a key later revokes every key minted from it, at any depth. A
      revoked or disabled key cannot mint.
    - Send `Idempotency-Key` so a retry cannot mint a second key. A retry by the
      same API key with the same `Idempotency-Key` and body returns the first
      response with `Idempotent-Replayed: true` and **without `secret`**: Meadow
      keeps only a hash of a key and cannot show the secret again. If you lost the
      first response, revoke that key by its `id` and mint a new one with a new
      `Idempotency-Key`. The minting rules are checked again before a replay, so a
      key that may no longer mint this key gets 403 and no replay.

    Scope: `admin`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/keys" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"project_id":"'"$PROJECT_ID"'","name":"worker","scopes":["models","sandboxes"]}'
    ```

    Args:
        idempotency_key (str | Unset):
        body (KeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateKeyResponse201 | Error
     """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: KeyCreate,
    idempotency_key: str | Unset = UNSET,
) -> Response[CreateKeyResponse201 | Error]:
    """ Mint an API key

     Creates a key in the project named by `project_id`. The `secret` is returned
    once. Store it: Meadow keeps only a hash and cannot show it again.

    A key can only mint keys that are equal or narrower. The new key's scopes,
    `allowed_models`, limits, and expiry cannot exceed those of the key that makes
    this call, or the call returns 403. The new key's requests and tokens also count
    against the key that minted it and every key above that, so size a parent's
    limits for all of its children together.

    Rules:

    - Left out, `scopes` gives the new key the minting key's scopes among `models`
      and `sandboxes`. A key gets `admin` only when `scopes` names it. An empty
      `scopes` list returns 400.
    - `expires_at` must be in the future. Set it for a key that should end on its
      own, such as one passed into a sandbox in `env`.
    - `max_requests` and `max_tokens` are totals for the life of the key unless you
      set `limit_reset`. With `limit_reset` (`daily`, `weekly` or `monthly`) both
      counters go back to zero at the start of each period in UTC. Neither limit
      may be negative. A new key does not inherit `limit_reset` from the key that
      mints it.
    - A key with `max_tokens` changes what a model request must contain. See the
      Models section.
    - `max_sandboxes` caps how many sandboxes made by this key, and by keys minted
      from it, may be alive at once. It may not be negative, and a minted key's cap
      cannot be above the minting key's. A create past it returns 403
      `key_sandbox_limit_exceeded`. It is not reset by `limit_reset`.
    - Unknown fields return 400.
    - Revoking a key later revokes every key minted from it, at any depth. A
      revoked or disabled key cannot mint.
    - Send `Idempotency-Key` so a retry cannot mint a second key. A retry by the
      same API key with the same `Idempotency-Key` and body returns the first
      response with `Idempotent-Replayed: true` and **without `secret`**: Meadow
      keeps only a hash of a key and cannot show the secret again. If you lost the
      first response, revoke that key by its `id` and mint a new one with a new
      `Idempotency-Key`. The minting rules are checked again before a replay, so a
      key that may no longer mint this key gets 403 and no replay.

    Scope: `admin`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/keys" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"project_id":"'"$PROJECT_ID"'","name":"worker","scopes":["models","sandboxes"]}'
    ```

    Args:
        idempotency_key (str | Unset):
        body (KeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateKeyResponse201 | Error]
     """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: KeyCreate,
    idempotency_key: str | Unset = UNSET,
) -> CreateKeyResponse201 | Error | None:
    """ Mint an API key

     Creates a key in the project named by `project_id`. The `secret` is returned
    once. Store it: Meadow keeps only a hash and cannot show it again.

    A key can only mint keys that are equal or narrower. The new key's scopes,
    `allowed_models`, limits, and expiry cannot exceed those of the key that makes
    this call, or the call returns 403. The new key's requests and tokens also count
    against the key that minted it and every key above that, so size a parent's
    limits for all of its children together.

    Rules:

    - Left out, `scopes` gives the new key the minting key's scopes among `models`
      and `sandboxes`. A key gets `admin` only when `scopes` names it. An empty
      `scopes` list returns 400.
    - `expires_at` must be in the future. Set it for a key that should end on its
      own, such as one passed into a sandbox in `env`.
    - `max_requests` and `max_tokens` are totals for the life of the key unless you
      set `limit_reset`. With `limit_reset` (`daily`, `weekly` or `monthly`) both
      counters go back to zero at the start of each period in UTC. Neither limit
      may be negative. A new key does not inherit `limit_reset` from the key that
      mints it.
    - A key with `max_tokens` changes what a model request must contain. See the
      Models section.
    - `max_sandboxes` caps how many sandboxes made by this key, and by keys minted
      from it, may be alive at once. It may not be negative, and a minted key's cap
      cannot be above the minting key's. A create past it returns 403
      `key_sandbox_limit_exceeded`. It is not reset by `limit_reset`.
    - Unknown fields return 400.
    - Revoking a key later revokes every key minted from it, at any depth. A
      revoked or disabled key cannot mint.
    - Send `Idempotency-Key` so a retry cannot mint a second key. A retry by the
      same API key with the same `Idempotency-Key` and body returns the first
      response with `Idempotent-Replayed: true` and **without `secret`**: Meadow
      keeps only a hash of a key and cannot show the secret again. If you lost the
      first response, revoke that key by its `id` and mint a new one with a new
      `Idempotency-Key`. The minting rules are checked again before a replay, so a
      key that may no longer mint this key gets 403 and no replay.

    Scope: `admin`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/keys" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"project_id":"'"$PROJECT_ID"'","name":"worker","scopes":["models","sandboxes"]}'
    ```

    Args:
        idempotency_key (str | Unset):
        body (KeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateKeyResponse201 | Error
     """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
