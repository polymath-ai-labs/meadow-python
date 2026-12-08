from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.image_list import ImageList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    has_desktop: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params["has_desktop"] = has_desktop

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/images",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ImageList:
    if response.status_code == 200:
        response_200 = ImageList.from_dict(response.json())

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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ImageList]:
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
    has_desktop: bool | Unset = UNSET,
) -> Response[Error | ImageList]:
    """List images

     Returns the images of the key's project, newest first, each with its build
    status on every provider.

    Scope: `machines`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        has_desktop (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImageList]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        has_desktop=has_desktop,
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
    has_desktop: bool | Unset = UNSET,
) -> Error | ImageList | None:
    """List images

     Returns the images of the key's project, newest first, each with its build
    status on every provider.

    Scope: `machines`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        has_desktop (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImageList
    """

    return sync_detailed(
        client=client,
        limit=limit,
        cursor=cursor,
        has_desktop=has_desktop,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    has_desktop: bool | Unset = UNSET,
) -> Response[Error | ImageList]:
    """List images

     Returns the images of the key's project, newest first, each with its build
    status on every provider.

    Scope: `machines`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        has_desktop (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ImageList]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        has_desktop=has_desktop,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    has_desktop: bool | Unset = UNSET,
) -> Error | ImageList | None:
    """List images

     Returns the images of the key's project, newest first, each with its build
    status on every provider.

    Scope: `machines`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        has_desktop (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ImageList
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            cursor=cursor,
            has_desktop=has_desktop,
        )
    ).parsed
