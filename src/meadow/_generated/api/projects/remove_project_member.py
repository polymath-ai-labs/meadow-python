from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    project_id: str,
    user_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/projects/{project_id}/members/{user_id}".format(
            project_id=quote(str(project_id), safe=""),
            user_id=quote(str(user_id), safe=""),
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
    project_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Remove a person from a project

     Removes the person from the project. While it is restricted they stop seeing
    it from their next request, and the same transaction revokes every live key
    they minted in it while they are a `member` or `viewer`, with the keys minted
    from them. Each gets an `api_key.deleted` audit entry with `reason`
    `project_member.removed`. A person who was not added returns 404
    `member_not_found`.

    Scope: `admin`. People: `owner` or `admin`.

    Args:
        project_id (str):
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        user_id=user_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Remove a person from a project

     Removes the person from the project. While it is restricted they stop seeing
    it from their next request, and the same transaction revokes every live key
    they minted in it while they are a `member` or `viewer`, with the keys minted
    from them. Each gets an `api_key.deleted` audit entry with `reason`
    `project_member.removed`. A person who was not added returns 404
    `member_not_found`.

    Scope: `admin`. People: `owner` or `admin`.

    Args:
        project_id (str):
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        project_id=project_id,
        user_id=user_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    project_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Remove a person from a project

     Removes the person from the project. While it is restricted they stop seeing
    it from their next request, and the same transaction revokes every live key
    they minted in it while they are a `member` or `viewer`, with the keys minted
    from them. Each gets an `api_key.deleted` audit entry with `reason`
    `project_member.removed`. A person who was not added returns 404
    `member_not_found`.

    Scope: `admin`. People: `owner` or `admin`.

    Args:
        project_id (str):
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        user_id=user_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Remove a person from a project

     Removes the person from the project. While it is restricted they stop seeing
    it from their next request, and the same transaction revokes every live key
    they minted in it while they are a `member` or `viewer`, with the keys minted
    from them. Each gets an `api_key.deleted` audit entry with `reason`
    `project_member.removed`. A person who was not added returns 404
    `member_not_found`.

    Scope: `admin`. People: `owner` or `admin`.

    Args:
        project_id (str):
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            user_id=user_id,
            client=client,
        )
    ).parsed
