from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.key import Key
from ...models.key_update import KeyUpdate
from ...types import Response


def _get_kwargs(
    key_id: str,
    *,
    body: KeyUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/keys/{key_id}".format(
            key_id=quote(str(key_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Key:
    if response.status_code == 200:
        response_200 = Key.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Key]:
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
    body: KeyUpdate,
) -> Response[Error | Key]:
    """ Update an API key

     Changes a key's name, its limits, its reset period, its model and provider
    lists, or switches it off and on.
    Only the fields you send change. Send `null` for `name`, `max_requests`,
    `max_tokens`, `max_sandboxes` or `limit_reset` to clear it. OpenRouter's key update takes the same
    kind of fields (`name`, `disabled`, `limit`, `limit_reset`).

    Rules:

    - `disabled: true` switches the key off. Every call made with it, or with a key
      minted from it at any depth, returns 401 `api key is disabled` until you send
      `disabled: false`. Nothing is deleted and the counters stay. It returns 409
      when it would leave the account with no usable admin key.
    - `max_requests`, `max_tokens` and `max_sandboxes` follow the rule for minting. When the key
      that minted this one has a limit, this key must keep one that is no larger, or
      the call returns 403. Keys minted from this one keep their own numbers. Their
      use still counts against this key, so a lowered limit holds for them too.
    - The usage counters do not change. A limit set below what is already used
      refuses the next call.
    - Scopes, `expires_at` and the project cannot be changed. Mint a new key for
      those. Sending one of them returns 400, as any unknown field does.
    - `allowed_models`, `allowed_providers` and `allowed_sandbox_providers` can be
      changed. A new list must stay within the lists of the keys above this key and
      of the calling key. Send `null` to remove a list, which those lists must also
      allow.
    - A revoked key cannot be updated. The call returns 409.
    - A key can change itself and the keys minted from it at any depth. It can
      change another key only when it has no limit of its own (`max_requests`,
      `max_tokens`, `max_sandboxes`, `limit`), because those count only its own
      tree, and when the other key, as it is after the change, holds no scope,
      model or provider the calling key lacks, expires no later, and is below
      every key with a limit above the calling key. Narrowing another key into the
      calling key's own lists is allowed. Every limit the request sends must also
      be within the calling key's own, so a key cannot raise or remove its own
      limit or give itself a `limit_reset` its own limits do not have. The call
      returns 403 `key_grant_exceeds_parent`. A signed-in person is not held by
      this rule: their role decides, as for minting.

    Scope: `admin`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/keys/$KEY_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"max_tokens":500000,"limit_reset":"monthly"}'
    ```

    Args:
        key_id (str):
        body (KeyUpdate): The fields of a key that can be changed. Every field is optional. A
            field left out is not changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Key]
     """

    kwargs = _get_kwargs(
        key_id=key_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    key_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeyUpdate,
) -> Error | Key | None:
    """ Update an API key

     Changes a key's name, its limits, its reset period, its model and provider
    lists, or switches it off and on.
    Only the fields you send change. Send `null` for `name`, `max_requests`,
    `max_tokens`, `max_sandboxes` or `limit_reset` to clear it. OpenRouter's key update takes the same
    kind of fields (`name`, `disabled`, `limit`, `limit_reset`).

    Rules:

    - `disabled: true` switches the key off. Every call made with it, or with a key
      minted from it at any depth, returns 401 `api key is disabled` until you send
      `disabled: false`. Nothing is deleted and the counters stay. It returns 409
      when it would leave the account with no usable admin key.
    - `max_requests`, `max_tokens` and `max_sandboxes` follow the rule for minting. When the key
      that minted this one has a limit, this key must keep one that is no larger, or
      the call returns 403. Keys minted from this one keep their own numbers. Their
      use still counts against this key, so a lowered limit holds for them too.
    - The usage counters do not change. A limit set below what is already used
      refuses the next call.
    - Scopes, `expires_at` and the project cannot be changed. Mint a new key for
      those. Sending one of them returns 400, as any unknown field does.
    - `allowed_models`, `allowed_providers` and `allowed_sandbox_providers` can be
      changed. A new list must stay within the lists of the keys above this key and
      of the calling key. Send `null` to remove a list, which those lists must also
      allow.
    - A revoked key cannot be updated. The call returns 409.
    - A key can change itself and the keys minted from it at any depth. It can
      change another key only when it has no limit of its own (`max_requests`,
      `max_tokens`, `max_sandboxes`, `limit`), because those count only its own
      tree, and when the other key, as it is after the change, holds no scope,
      model or provider the calling key lacks, expires no later, and is below
      every key with a limit above the calling key. Narrowing another key into the
      calling key's own lists is allowed. Every limit the request sends must also
      be within the calling key's own, so a key cannot raise or remove its own
      limit or give itself a `limit_reset` its own limits do not have. The call
      returns 403 `key_grant_exceeds_parent`. A signed-in person is not held by
      this rule: their role decides, as for minting.

    Scope: `admin`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/keys/$KEY_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"max_tokens":500000,"limit_reset":"monthly"}'
    ```

    Args:
        key_id (str):
        body (KeyUpdate): The fields of a key that can be changed. Every field is optional. A
            field left out is not changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Key
     """

    return sync_detailed(
        key_id=key_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    key_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeyUpdate,
) -> Response[Error | Key]:
    """ Update an API key

     Changes a key's name, its limits, its reset period, its model and provider
    lists, or switches it off and on.
    Only the fields you send change. Send `null` for `name`, `max_requests`,
    `max_tokens`, `max_sandboxes` or `limit_reset` to clear it. OpenRouter's key update takes the same
    kind of fields (`name`, `disabled`, `limit`, `limit_reset`).

    Rules:

    - `disabled: true` switches the key off. Every call made with it, or with a key
      minted from it at any depth, returns 401 `api key is disabled` until you send
      `disabled: false`. Nothing is deleted and the counters stay. It returns 409
      when it would leave the account with no usable admin key.
    - `max_requests`, `max_tokens` and `max_sandboxes` follow the rule for minting. When the key
      that minted this one has a limit, this key must keep one that is no larger, or
      the call returns 403. Keys minted from this one keep their own numbers. Their
      use still counts against this key, so a lowered limit holds for them too.
    - The usage counters do not change. A limit set below what is already used
      refuses the next call.
    - Scopes, `expires_at` and the project cannot be changed. Mint a new key for
      those. Sending one of them returns 400, as any unknown field does.
    - `allowed_models`, `allowed_providers` and `allowed_sandbox_providers` can be
      changed. A new list must stay within the lists of the keys above this key and
      of the calling key. Send `null` to remove a list, which those lists must also
      allow.
    - A revoked key cannot be updated. The call returns 409.
    - A key can change itself and the keys minted from it at any depth. It can
      change another key only when it has no limit of its own (`max_requests`,
      `max_tokens`, `max_sandboxes`, `limit`), because those count only its own
      tree, and when the other key, as it is after the change, holds no scope,
      model or provider the calling key lacks, expires no later, and is below
      every key with a limit above the calling key. Narrowing another key into the
      calling key's own lists is allowed. Every limit the request sends must also
      be within the calling key's own, so a key cannot raise or remove its own
      limit or give itself a `limit_reset` its own limits do not have. The call
      returns 403 `key_grant_exceeds_parent`. A signed-in person is not held by
      this rule: their role decides, as for minting.

    Scope: `admin`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/keys/$KEY_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"max_tokens":500000,"limit_reset":"monthly"}'
    ```

    Args:
        key_id (str):
        body (KeyUpdate): The fields of a key that can be changed. Every field is optional. A
            field left out is not changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Key]
     """

    kwargs = _get_kwargs(
        key_id=key_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    key_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: KeyUpdate,
) -> Error | Key | None:
    """ Update an API key

     Changes a key's name, its limits, its reset period, its model and provider
    lists, or switches it off and on.
    Only the fields you send change. Send `null` for `name`, `max_requests`,
    `max_tokens`, `max_sandboxes` or `limit_reset` to clear it. OpenRouter's key update takes the same
    kind of fields (`name`, `disabled`, `limit`, `limit_reset`).

    Rules:

    - `disabled: true` switches the key off. Every call made with it, or with a key
      minted from it at any depth, returns 401 `api key is disabled` until you send
      `disabled: false`. Nothing is deleted and the counters stay. It returns 409
      when it would leave the account with no usable admin key.
    - `max_requests`, `max_tokens` and `max_sandboxes` follow the rule for minting. When the key
      that minted this one has a limit, this key must keep one that is no larger, or
      the call returns 403. Keys minted from this one keep their own numbers. Their
      use still counts against this key, so a lowered limit holds for them too.
    - The usage counters do not change. A limit set below what is already used
      refuses the next call.
    - Scopes, `expires_at` and the project cannot be changed. Mint a new key for
      those. Sending one of them returns 400, as any unknown field does.
    - `allowed_models`, `allowed_providers` and `allowed_sandbox_providers` can be
      changed. A new list must stay within the lists of the keys above this key and
      of the calling key. Send `null` to remove a list, which those lists must also
      allow.
    - A revoked key cannot be updated. The call returns 409.
    - A key can change itself and the keys minted from it at any depth. It can
      change another key only when it has no limit of its own (`max_requests`,
      `max_tokens`, `max_sandboxes`, `limit`), because those count only its own
      tree, and when the other key, as it is after the change, holds no scope,
      model or provider the calling key lacks, expires no later, and is below
      every key with a limit above the calling key. Narrowing another key into the
      calling key's own lists is allowed. Every limit the request sends must also
      be within the calling key's own, so a key cannot raise or remove its own
      limit or give itself a `limit_reset` its own limits do not have. The call
      returns 403 `key_grant_exceeds_parent`. A signed-in person is not held by
      this rule: their role decides, as for minting.

    Scope: `admin`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/keys/$KEY_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"max_tokens":500000,"limit_reset":"monthly"}'
    ```

    Args:
        key_id (str):
        body (KeyUpdate): The fields of a key that can be changed. Every field is optional. A
            field left out is not changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Key
     """

    return (
        await asyncio_detailed(
            key_id=key_id,
            client=client,
            body=body,
        )
    ).parsed
