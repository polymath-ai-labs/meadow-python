from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    user_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/members/{user_id}".format(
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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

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
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Remove a person from the account

     Removes the person. An owner can remove anyone; any person can remove
    themselves, which is how they leave. The last owner cannot be removed and
    cannot leave (409 `last_owner`). In the same transaction every key the person
    minted is revoked, with the keys minted from it, and each gets an
    `api_key.deleted` audit entry with `reason` `member.removed`.

    People: `owner`, or the person themselves.

    ```bash
    curl -sS -X DELETE "$MEADOW_BASE_URL/v1/members/$USER_ID" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Args:
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Remove a person from the account

     Removes the person. An owner can remove anyone; any person can remove
    themselves, which is how they leave. The last owner cannot be removed and
    cannot leave (409 `last_owner`). In the same transaction every key the person
    minted is revoked, with the keys minted from it, and each gets an
    `api_key.deleted` audit entry with `reason` `member.removed`.

    People: `owner`, or the person themselves.

    ```bash
    curl -sS -X DELETE "$MEADOW_BASE_URL/v1/members/$USER_ID" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Args:
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Remove a person from the account

     Removes the person. An owner can remove anyone; any person can remove
    themselves, which is how they leave. The last owner cannot be removed and
    cannot leave (409 `last_owner`). In the same transaction every key the person
    minted is revoked, with the keys minted from it, and each gets an
    `api_key.deleted` audit entry with `reason` `member.removed`.

    People: `owner`, or the person themselves.

    ```bash
    curl -sS -X DELETE "$MEADOW_BASE_URL/v1/members/$USER_ID" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Args:
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Remove a person from the account

     Removes the person. An owner can remove anyone; any person can remove
    themselves, which is how they leave. The last owner cannot be removed and
    cannot leave (409 `last_owner`). In the same transaction every key the person
    minted is revoked, with the keys minted from it, and each gets an
    `api_key.deleted` audit entry with `reason` `member.removed`.

    People: `owner`, or the person themselves.

    ```bash
    curl -sS -X DELETE "$MEADOW_BASE_URL/v1/members/$USER_ID" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Args:
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
        )
    ).parsed
