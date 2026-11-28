from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    invite_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/invites/{invite_id}".format(
            invite_id=quote(str(invite_id), safe=""),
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
    invite_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Revoke an open invite

     Revokes the invite, so nobody can accept it. 404 `invite_not_found` for an
    invite that is not open in this account.

    People: `owner`.

    ```bash
    curl -sS -X DELETE "$MEADOW_BASE_URL/v1/invites/$INVITE_ID" -H "Authorization: Bearer
    $SESSION_TOKEN"
    ```

    Args:
        invite_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        invite_id=invite_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invite_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Revoke an open invite

     Revokes the invite, so nobody can accept it. 404 `invite_not_found` for an
    invite that is not open in this account.

    People: `owner`.

    ```bash
    curl -sS -X DELETE "$MEADOW_BASE_URL/v1/invites/$INVITE_ID" -H "Authorization: Bearer
    $SESSION_TOKEN"
    ```

    Args:
        invite_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        invite_id=invite_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    invite_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Revoke an open invite

     Revokes the invite, so nobody can accept it. 404 `invite_not_found` for an
    invite that is not open in this account.

    People: `owner`.

    ```bash
    curl -sS -X DELETE "$MEADOW_BASE_URL/v1/invites/$INVITE_ID" -H "Authorization: Bearer
    $SESSION_TOKEN"
    ```

    Args:
        invite_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        invite_id=invite_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invite_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Revoke an open invite

     Revokes the invite, so nobody can accept it. 404 `invite_not_found` for an
    invite that is not open in this account.

    People: `owner`.

    ```bash
    curl -sS -X DELETE "$MEADOW_BASE_URL/v1/invites/$INVITE_ID" -H "Authorization: Bearer
    $SESSION_TOKEN"
    ```

    Args:
        invite_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            invite_id=invite_id,
            client=client,
        )
    ).parsed
