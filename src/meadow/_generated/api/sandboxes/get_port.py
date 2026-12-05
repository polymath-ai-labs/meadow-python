from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.port_access import PortAccess
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    port: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/ports/{port}".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
            port=quote(str(port), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PortAccess:
    if response.status_code == 200:
        response_200 = PortAccess.from_dict(response.json())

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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PortAccess]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sandbox_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | PortAccess]:
    """ Get the address of an exposed port

     Returns a URL on the provider's network for a port inside the sandbox, and the
    headers you must send with every request to it. The port must have been listed
    in `ports` at create. Start your server in the sandbox first, for example with a
    background exec.

    Traffic goes straight from you to the provider. Meadow is not in the path, so the
    port stays reachable while Meadow is down. HTTP only. WebSocket has not been
    checked on either provider.

    The URL and headers together are a credential: anyone holding them can reach
    the port until `expires_at`. Do not log them. Call this again for a fresh one.

    The URL and headers open this one port only. The providers differ. Daytona
    returns a signed link with the token in the URL, no headers, and an
    `expires_at` 24 hours ahead. Modal returns an `Authorization` bearer header and
    an `expires_at` about 24 hours ahead.

    Scope: `sandboxes`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/ports/8000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        port (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PortAccess]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        port=port,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
) -> Error | PortAccess | None:
    """ Get the address of an exposed port

     Returns a URL on the provider's network for a port inside the sandbox, and the
    headers you must send with every request to it. The port must have been listed
    in `ports` at create. Start your server in the sandbox first, for example with a
    background exec.

    Traffic goes straight from you to the provider. Meadow is not in the path, so the
    port stays reachable while Meadow is down. HTTP only. WebSocket has not been
    checked on either provider.

    The URL and headers together are a credential: anyone holding them can reach
    the port until `expires_at`. Do not log them. Call this again for a fresh one.

    The URL and headers open this one port only. The providers differ. Daytona
    returns a signed link with the token in the URL, no headers, and an
    `expires_at` 24 hours ahead. Modal returns an `Authorization` bearer header and
    an `expires_at` about 24 hours ahead.

    Scope: `sandboxes`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/ports/8000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        port (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PortAccess
     """

    return sync_detailed(
        sandbox_id=sandbox_id,
        port=port,
        client=client,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | PortAccess]:
    """ Get the address of an exposed port

     Returns a URL on the provider's network for a port inside the sandbox, and the
    headers you must send with every request to it. The port must have been listed
    in `ports` at create. Start your server in the sandbox first, for example with a
    background exec.

    Traffic goes straight from you to the provider. Meadow is not in the path, so the
    port stays reachable while Meadow is down. HTTP only. WebSocket has not been
    checked on either provider.

    The URL and headers together are a credential: anyone holding them can reach
    the port until `expires_at`. Do not log them. Call this again for a fresh one.

    The URL and headers open this one port only. The providers differ. Daytona
    returns a signed link with the token in the URL, no headers, and an
    `expires_at` 24 hours ahead. Modal returns an `Authorization` bearer header and
    an `expires_at` about 24 hours ahead.

    Scope: `sandboxes`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/ports/8000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        port (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PortAccess]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        port=port,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
) -> Error | PortAccess | None:
    """ Get the address of an exposed port

     Returns a URL on the provider's network for a port inside the sandbox, and the
    headers you must send with every request to it. The port must have been listed
    in `ports` at create. Start your server in the sandbox first, for example with a
    background exec.

    Traffic goes straight from you to the provider. Meadow is not in the path, so the
    port stays reachable while Meadow is down. HTTP only. WebSocket has not been
    checked on either provider.

    The URL and headers together are a credential: anyone holding them can reach
    the port until `expires_at`. Do not log them. Call this again for a fresh one.

    The URL and headers open this one port only. The providers differ. Daytona
    returns a signed link with the token in the URL, no headers, and an
    `expires_at` 24 hours ahead. Modal returns an `Authorization` bearer header and
    an `expires_at` about 24 hours ahead.

    Scope: `sandboxes`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/ports/8000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        port (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PortAccess
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            port=port,
            client=client,
        )
    ).parsed
