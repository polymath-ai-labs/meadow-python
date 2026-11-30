from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.key import Key
from ...types import Response


def _get_kwargs(
    key_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/keys/{key_id}".format(
            key_id=quote(str(key_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Key:
    if response.status_code == 200:
        response_200 = Key.from_dict(response.json())

        return response_200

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
) -> Response[Error | Key]:
    """Get one API key

     Returns one key of the account, from any project, with its limits and its usage
    in the current period. The secret is never returned. A revoked or expired key
    is still returned, and so is a key of a deleted project: it is revoked and
    its `project_id` names the deleted project.

    Scope: `admin`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/keys/$KEY_ID" -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Key]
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
) -> Error | Key | None:
    """Get one API key

     Returns one key of the account, from any project, with its limits and its usage
    in the current period. The secret is never returned. A revoked or expired key
    is still returned, and so is a key of a deleted project: it is revoked and
    its `project_id` names the deleted project.

    Scope: `admin`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/keys/$KEY_ID" -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Key
    """

    return sync_detailed(
        key_id=key_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    key_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Key]:
    """Get one API key

     Returns one key of the account, from any project, with its limits and its usage
    in the current period. The secret is never returned. A revoked or expired key
    is still returned, and so is a key of a deleted project: it is revoked and
    its `project_id` names the deleted project.

    Scope: `admin`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/keys/$KEY_ID" -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        key_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Key]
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
) -> Error | Key | None:
    """Get one API key

     Returns one key of the account, from any project, with its limits and its usage
    in the current period. The secret is never returned. A revoked or expired key
    is still returned, and so is a key of a deleted project: it is revoked and
    its `project_id` names the deleted project.

    Scope: `admin`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/keys/$KEY_ID" -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        key_id (str):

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
        )
    ).parsed
