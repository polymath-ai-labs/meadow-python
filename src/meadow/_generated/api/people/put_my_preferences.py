from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.user_preferences import UserPreferences
from ...models.user_preferences_write import UserPreferencesWrite
from ...types import Response


def _get_kwargs(
    *,
    body: UserPreferencesWrite,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/me/preferences",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UserPreferences:
    if response.status_code == 200:
        response_200 = UserPreferences.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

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
    client: AuthenticatedClient | Client,
    body: UserPreferencesWrite,
) -> Response[Error | UserPreferences]:
    """ Replace the signed-in person's dashboard preferences

     Replaces the whole document. `home_layout` is any JSON object; the body is at
    most 16 KiB. Each person has their own; no one else can read or change it.

    People: any role.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/me/preferences" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{"home_layout": {"modules": []}}'
    ```

    Args:
        body (UserPreferencesWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UserPreferences]
     """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: UserPreferencesWrite,
) -> Error | UserPreferences | None:
    """ Replace the signed-in person's dashboard preferences

     Replaces the whole document. `home_layout` is any JSON object; the body is at
    most 16 KiB. Each person has their own; no one else can read or change it.

    People: any role.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/me/preferences" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{"home_layout": {"modules": []}}'
    ```

    Args:
        body (UserPreferencesWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UserPreferences
     """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UserPreferencesWrite,
) -> Response[Error | UserPreferences]:
    """ Replace the signed-in person's dashboard preferences

     Replaces the whole document. `home_layout` is any JSON object; the body is at
    most 16 KiB. Each person has their own; no one else can read or change it.

    People: any role.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/me/preferences" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{"home_layout": {"modules": []}}'
    ```

    Args:
        body (UserPreferencesWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UserPreferences]
     """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UserPreferencesWrite,
) -> Error | UserPreferences | None:
    """ Replace the signed-in person's dashboard preferences

     Replaces the whole document. `home_layout` is any JSON object; the body is at
    most 16 KiB. Each person has their own; no one else can read or change it.

    People: any role.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/me/preferences" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{"home_layout": {"modules": []}}'
    ```

    Args:
        body (UserPreferencesWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UserPreferences
     """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
