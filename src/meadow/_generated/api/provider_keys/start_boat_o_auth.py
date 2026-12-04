from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.boat_o_auth_start import BoatOAuthStart
from ...models.error import Error
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/oauth/boat/start",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BoatOAuthStart | Error:
    if response.status_code == 200:
        response_200 = BoatOAuthStart.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BoatOAuthStart | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[BoatOAuthStart | Error]:
    """ Start "Sign in with boat"

     Starts Boat's OAuth sign-in for the project in `x-meadow-project`, as the way to
    give Meadow a Boat account without pasting a Boat key. It returns the link to
    Boat's consent page. Open it in the browser. Boat sends the browser back to the
    dashboard with `code` and `state`, and the dashboard passes both to
    `GET /v1/oauth/boat/callback`.

    - The sign-in is bound to the person, the project and the account that started
      it, and is open for 10 minutes. Meadow stores the `state` only as a hash, and
      the PKCE code verifier (S256) encrypted. Neither appears in a log or a reply.
    - The link holds `state` and `code_challenge`. Do not share it.
    - Returns 503 while Meadow has no Boat OAuth client set up on this server.

    For a signed-in person only, with the `owner` or `admin` role and
    `x-meadow-project`. An API key gets 403 `scope_missing`. Flag: `boat-oauth`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/oauth/boat/start" \\
      -H "Authorization: Bearer $MEADOW_SESSION_TOKEN" \\
      -H "x-meadow-project: $MEADOW_PROJECT_ID"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BoatOAuthStart | Error]
     """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> BoatOAuthStart | Error | None:
    """ Start "Sign in with boat"

     Starts Boat's OAuth sign-in for the project in `x-meadow-project`, as the way to
    give Meadow a Boat account without pasting a Boat key. It returns the link to
    Boat's consent page. Open it in the browser. Boat sends the browser back to the
    dashboard with `code` and `state`, and the dashboard passes both to
    `GET /v1/oauth/boat/callback`.

    - The sign-in is bound to the person, the project and the account that started
      it, and is open for 10 minutes. Meadow stores the `state` only as a hash, and
      the PKCE code verifier (S256) encrypted. Neither appears in a log or a reply.
    - The link holds `state` and `code_challenge`. Do not share it.
    - Returns 503 while Meadow has no Boat OAuth client set up on this server.

    For a signed-in person only, with the `owner` or `admin` role and
    `x-meadow-project`. An API key gets 403 `scope_missing`. Flag: `boat-oauth`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/oauth/boat/start" \\
      -H "Authorization: Bearer $MEADOW_SESSION_TOKEN" \\
      -H "x-meadow-project: $MEADOW_PROJECT_ID"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BoatOAuthStart | Error
     """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[BoatOAuthStart | Error]:
    """ Start "Sign in with boat"

     Starts Boat's OAuth sign-in for the project in `x-meadow-project`, as the way to
    give Meadow a Boat account without pasting a Boat key. It returns the link to
    Boat's consent page. Open it in the browser. Boat sends the browser back to the
    dashboard with `code` and `state`, and the dashboard passes both to
    `GET /v1/oauth/boat/callback`.

    - The sign-in is bound to the person, the project and the account that started
      it, and is open for 10 minutes. Meadow stores the `state` only as a hash, and
      the PKCE code verifier (S256) encrypted. Neither appears in a log or a reply.
    - The link holds `state` and `code_challenge`. Do not share it.
    - Returns 503 while Meadow has no Boat OAuth client set up on this server.

    For a signed-in person only, with the `owner` or `admin` role and
    `x-meadow-project`. An API key gets 403 `scope_missing`. Flag: `boat-oauth`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/oauth/boat/start" \\
      -H "Authorization: Bearer $MEADOW_SESSION_TOKEN" \\
      -H "x-meadow-project: $MEADOW_PROJECT_ID"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BoatOAuthStart | Error]
     """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> BoatOAuthStart | Error | None:
    """ Start "Sign in with boat"

     Starts Boat's OAuth sign-in for the project in `x-meadow-project`, as the way to
    give Meadow a Boat account without pasting a Boat key. It returns the link to
    Boat's consent page. Open it in the browser. Boat sends the browser back to the
    dashboard with `code` and `state`, and the dashboard passes both to
    `GET /v1/oauth/boat/callback`.

    - The sign-in is bound to the person, the project and the account that started
      it, and is open for 10 minutes. Meadow stores the `state` only as a hash, and
      the PKCE code verifier (S256) encrypted. Neither appears in a log or a reply.
    - The link holds `state` and `code_challenge`. Do not share it.
    - Returns 503 while Meadow has no Boat OAuth client set up on this server.

    For a signed-in person only, with the `owner` or `admin` role and
    `x-meadow-project`. An API key gets 403 `scope_missing`. Flag: `boat-oauth`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/oauth/boat/start" \\
      -H "Authorization: Bearer $MEADOW_SESSION_TOKEN" \\
      -H "x-meadow-project: $MEADOW_PROJECT_ID"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BoatOAuthStart | Error
     """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
