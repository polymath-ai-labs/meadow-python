from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.key_list import KeyList
from ...models.list_keys_source import ListKeysSource
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    include_revoked: bool | Unset = True,
    include_expired: bool | Unset = True,
    source: ListKeysSource | Unset = UNSET,
    project_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params["include_revoked"] = include_revoked

    params["include_expired"] = include_expired

    json_source: str | Unset = UNSET
    if not isinstance(source, Unset):
        json_source = source.value

    params["source"] = json_source

    params["project_id"] = project_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/keys",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | KeyList:
    if response.status_code == 200:
        response_200 = KeyList.from_dict(response.json())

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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | KeyList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    include_revoked: bool | Unset = True,
    include_expired: bool | Unset = True,
    source: ListKeysSource | Unset = UNSET,
    project_id: str | Unset = UNSET,
) -> Response[Error | KeyList]:
    """List API keys

     Returns the keys of every project in the account, or only `project_id` when
    given, oldest first. Secrets are never returned. Use `last4` and `name` to
    tell keys apart. Revoked and expired keys are included unless you filter
    them out.

    Each key carries its usage in its current period (`requests_used`, `tokens_used`,
    `requests_remaining`, `tokens_remaining`, `last_used_at`) and the key that minted
    it (`parent_key_id`). A parent's counters include the use of every key minted
    from it, so do not add a parent and its children together.

    Scope: `admin`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        include_revoked (bool | Unset):  Default: True.
        include_expired (bool | Unset):  Default: True.
        source (ListKeysSource | Unset):
        project_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KeyList]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        include_revoked=include_revoked,
        include_expired=include_expired,
        source=source,
        project_id=project_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    include_revoked: bool | Unset = True,
    include_expired: bool | Unset = True,
    source: ListKeysSource | Unset = UNSET,
    project_id: str | Unset = UNSET,
) -> Error | KeyList | None:
    """List API keys

     Returns the keys of every project in the account, or only `project_id` when
    given, oldest first. Secrets are never returned. Use `last4` and `name` to
    tell keys apart. Revoked and expired keys are included unless you filter
    them out.

    Each key carries its usage in its current period (`requests_used`, `tokens_used`,
    `requests_remaining`, `tokens_remaining`, `last_used_at`) and the key that minted
    it (`parent_key_id`). A parent's counters include the use of every key minted
    from it, so do not add a parent and its children together.

    Scope: `admin`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        include_revoked (bool | Unset):  Default: True.
        include_expired (bool | Unset):  Default: True.
        source (ListKeysSource | Unset):
        project_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KeyList
    """

    return sync_detailed(
        client=client,
        limit=limit,
        cursor=cursor,
        include_revoked=include_revoked,
        include_expired=include_expired,
        source=source,
        project_id=project_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    include_revoked: bool | Unset = True,
    include_expired: bool | Unset = True,
    source: ListKeysSource | Unset = UNSET,
    project_id: str | Unset = UNSET,
) -> Response[Error | KeyList]:
    """List API keys

     Returns the keys of every project in the account, or only `project_id` when
    given, oldest first. Secrets are never returned. Use `last4` and `name` to
    tell keys apart. Revoked and expired keys are included unless you filter
    them out.

    Each key carries its usage in its current period (`requests_used`, `tokens_used`,
    `requests_remaining`, `tokens_remaining`, `last_used_at`) and the key that minted
    it (`parent_key_id`). A parent's counters include the use of every key minted
    from it, so do not add a parent and its children together.

    Scope: `admin`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        include_revoked (bool | Unset):  Default: True.
        include_expired (bool | Unset):  Default: True.
        source (ListKeysSource | Unset):
        project_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | KeyList]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        include_revoked=include_revoked,
        include_expired=include_expired,
        source=source,
        project_id=project_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    include_revoked: bool | Unset = True,
    include_expired: bool | Unset = True,
    source: ListKeysSource | Unset = UNSET,
    project_id: str | Unset = UNSET,
) -> Error | KeyList | None:
    """List API keys

     Returns the keys of every project in the account, or only `project_id` when
    given, oldest first. Secrets are never returned. Use `last4` and `name` to
    tell keys apart. Revoked and expired keys are included unless you filter
    them out.

    Each key carries its usage in its current period (`requests_used`, `tokens_used`,
    `requests_remaining`, `tokens_remaining`, `last_used_at`) and the key that minted
    it (`parent_key_id`). A parent's counters include the use of every key minted
    from it, so do not add a parent and its children together.

    Scope: `admin`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        include_revoked (bool | Unset):  Default: True.
        include_expired (bool | Unset):  Default: True.
        source (ListKeysSource | Unset):
        project_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | KeyList
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            cursor=cursor,
            include_revoked=include_revoked,
            include_expired=include_expired,
            source=source,
            project_id=project_id,
        )
    ).parsed
