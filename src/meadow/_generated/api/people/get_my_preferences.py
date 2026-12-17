from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.user_preferences import UserPreferences
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/me/preferences",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UserPreferences:
    if response.status_code == 200:
        response_200 = UserPreferences.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | UserPreferences]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Error | UserPreferences]:
    """Get the signed-in person's dashboard preferences

     Returns the person's saved dashboard layout for this account. A person who saved nothing gets an
    empty `home_layout` and a null `updated_at`.

    People: any role.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/me/preferences" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UserPreferences]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> Error | UserPreferences | None:
    """Get the signed-in person's dashboard preferences

     Returns the person's saved dashboard layout for this account. A person who saved nothing gets an
    empty `home_layout` and a null `updated_at`.

    People: any role.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/me/preferences" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UserPreferences
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Error | UserPreferences]:
    """Get the signed-in person's dashboard preferences

     Returns the person's saved dashboard layout for this account. A person who saved nothing gets an
    empty `home_layout` and a null `updated_at`.

    People: any role.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/me/preferences" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UserPreferences]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> Error | UserPreferences | None:
    """Get the signed-in person's dashboard preferences

     Returns the person's saved dashboard layout for this account. A person who saved nothing gets an
    empty `home_layout` and a null `updated_at`.

    People: any role.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/me/preferences" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UserPreferences
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
