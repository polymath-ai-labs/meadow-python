from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.key import Key
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/key",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Key:
    if response.status_code == 200:
        response_200 = Key.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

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
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Key]:
    """Get the key that made this call

     Returns the key you sent, with its limits and how much of them is used. Any key
    can call this, whatever its scopes, so a key you passed into a machine or an
    agent can check its own budget before a call is refused. OpenRouter has the same
    call (`GET /api/v1/key`).

    The secret is never returned. `requests_remaining` and `tokens_remaining` look
    only at this key's own limits. A limit on a key above it can still refuse a
    call first.

    `features` lists every feature flag and whether it is on for this key's account
    and project, so an SDK or the CLI can check a feature before calling it.

    Scope: any.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/key" -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Key]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | Key | None:
    """Get the key that made this call

     Returns the key you sent, with its limits and how much of them is used. Any key
    can call this, whatever its scopes, so a key you passed into a machine or an
    agent can check its own budget before a call is refused. OpenRouter has the same
    call (`GET /api/v1/key`).

    The secret is never returned. `requests_remaining` and `tokens_remaining` look
    only at this key's own limits. A limit on a key above it can still refuse a
    call first.

    `features` lists every feature flag and whether it is on for this key's account
    and project, so an SDK or the CLI can check a feature before calling it.

    Scope: any.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/key" -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Key
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Key]:
    """Get the key that made this call

     Returns the key you sent, with its limits and how much of them is used. Any key
    can call this, whatever its scopes, so a key you passed into a machine or an
    agent can check its own budget before a call is refused. OpenRouter has the same
    call (`GET /api/v1/key`).

    The secret is never returned. `requests_remaining` and `tokens_remaining` look
    only at this key's own limits. A limit on a key above it can still refuse a
    call first.

    `features` lists every feature flag and whether it is on for this key's account
    and project, so an SDK or the CLI can check a feature before calling it.

    Scope: any.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/key" -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Key]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | Key | None:
    """Get the key that made this call

     Returns the key you sent, with its limits and how much of them is used. Any key
    can call this, whatever its scopes, so a key you passed into a machine or an
    agent can check its own budget before a call is refused. OpenRouter has the same
    call (`GET /api/v1/key`).

    The secret is never returned. `requests_remaining` and `tokens_remaining` look
    only at this key's own limits. A limit on a key above it can still refuse a
    call first.

    `features` lists every feature flag and whether it is on for this key's account
    and project, so an SDK or the CLI can check a feature before calling it.

    Scope: any.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/key" -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Key
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
