from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.me import Me
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/me",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Me:
    if response.status_code == 200:
        response_200 = Me.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Me]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Error | Me]:
    """Get the signed-in person, their account and the invites they can accept

     Returns the person the session token names, their memberships, each with the
    account name and the person's role, the invites they can accept, and which
    features are on for them (`features`). `setup_needed` tells the dashboard
    whether to offer setup in the selected account. Without a header, `account_id`
    is null for zero or multiple enabled memberships. Use `X-Meadow-Account` to select
    a membership by ID. People with several accounts can still discover them,
    sign out and accept invitations without selecting an account.
    Every other route except `POST /v1/me/sign-out`,
    `POST /v1/me/workspace`, and
    `POST /v1/invites/{invite_id}/accept` answers a person in no account with
    403 `no_account_access` (`POST /v1/me/sign-out` also accepts a member of a
    disabled account).

    No request joins or creates an account by itself: the person accepts one of
    `open_invites` with `POST /v1/invites/{invite_id}/accept`, or creates a
    personal workspace with `POST /v1/me/workspace` when `self_serve_eligible`
    is true. `open_invites` lists invitations for the verified email even when
    the person already belongs to another account. It is empty for an unverified email.
    With only disabled memberships, a verified person can still discover and
    accept an open invitation to an enabled account. Omit the account header.

    People: any signed-in person, with or without an account. An API key gets 403
    `scope_missing`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/me" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Me]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> Error | Me | None:
    """Get the signed-in person, their account and the invites they can accept

     Returns the person the session token names, their memberships, each with the
    account name and the person's role, the invites they can accept, and which
    features are on for them (`features`). `setup_needed` tells the dashboard
    whether to offer setup in the selected account. Without a header, `account_id`
    is null for zero or multiple enabled memberships. Use `X-Meadow-Account` to select
    a membership by ID. People with several accounts can still discover them,
    sign out and accept invitations without selecting an account.
    Every other route except `POST /v1/me/sign-out`,
    `POST /v1/me/workspace`, and
    `POST /v1/invites/{invite_id}/accept` answers a person in no account with
    403 `no_account_access` (`POST /v1/me/sign-out` also accepts a member of a
    disabled account).

    No request joins or creates an account by itself: the person accepts one of
    `open_invites` with `POST /v1/invites/{invite_id}/accept`, or creates a
    personal workspace with `POST /v1/me/workspace` when `self_serve_eligible`
    is true. `open_invites` lists invitations for the verified email even when
    the person already belongs to another account. It is empty for an unverified email.
    With only disabled memberships, a verified person can still discover and
    accept an open invitation to an enabled account. Omit the account header.

    People: any signed-in person, with or without an account. An API key gets 403
    `scope_missing`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/me" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Me
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Error | Me]:
    """Get the signed-in person, their account and the invites they can accept

     Returns the person the session token names, their memberships, each with the
    account name and the person's role, the invites they can accept, and which
    features are on for them (`features`). `setup_needed` tells the dashboard
    whether to offer setup in the selected account. Without a header, `account_id`
    is null for zero or multiple enabled memberships. Use `X-Meadow-Account` to select
    a membership by ID. People with several accounts can still discover them,
    sign out and accept invitations without selecting an account.
    Every other route except `POST /v1/me/sign-out`,
    `POST /v1/me/workspace`, and
    `POST /v1/invites/{invite_id}/accept` answers a person in no account with
    403 `no_account_access` (`POST /v1/me/sign-out` also accepts a member of a
    disabled account).

    No request joins or creates an account by itself: the person accepts one of
    `open_invites` with `POST /v1/invites/{invite_id}/accept`, or creates a
    personal workspace with `POST /v1/me/workspace` when `self_serve_eligible`
    is true. `open_invites` lists invitations for the verified email even when
    the person already belongs to another account. It is empty for an unverified email.
    With only disabled memberships, a verified person can still discover and
    accept an open invitation to an enabled account. Omit the account header.

    People: any signed-in person, with or without an account. An API key gets 403
    `scope_missing`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/me" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Me]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> Error | Me | None:
    """Get the signed-in person, their account and the invites they can accept

     Returns the person the session token names, their memberships, each with the
    account name and the person's role, the invites they can accept, and which
    features are on for them (`features`). `setup_needed` tells the dashboard
    whether to offer setup in the selected account. Without a header, `account_id`
    is null for zero or multiple enabled memberships. Use `X-Meadow-Account` to select
    a membership by ID. People with several accounts can still discover them,
    sign out and accept invitations without selecting an account.
    Every other route except `POST /v1/me/sign-out`,
    `POST /v1/me/workspace`, and
    `POST /v1/invites/{invite_id}/accept` answers a person in no account with
    403 `no_account_access` (`POST /v1/me/sign-out` also accepts a member of a
    disabled account).

    No request joins or creates an account by itself: the person accepts one of
    `open_invites` with `POST /v1/invites/{invite_id}/accept`, or creates a
    personal workspace with `POST /v1/me/workspace` when `self_serve_eligible`
    is true. `open_invites` lists invitations for the verified email even when
    the person already belongs to another account. It is empty for an unverified email.
    With only disabled memberships, a verified person can still discover and
    accept an open invitation to an enabled account. Omit the account header.

    People: any signed-in person, with or without an account. An API key gets 403
    `scope_missing`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/me" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Me
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
