from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.invite import Invite
from ...models.invite_create import InviteCreate
from ...types import Response


def _get_kwargs(
    *,
    body: InviteCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/invites",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Invite:
    if response.status_code == 201:
        response_201 = Invite.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Invite]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: InviteCreate,
) -> Response[Error | Invite]:
    """ Invite a person by email

     Invites an email address with a role. The invite lasts 7 days and is used once,
    when the person accepts it with `POST /v1/invites/{invite_id}/accept` from a
    session with that address, verified. Only accepting an invitation joins the
    account. To let an existing member of another account join, enable
    `people-multi-account-joins` on the inviting account. Supabase sends the
    sign-in link when the invited person asks for one.

    Meadow emails the invite after it is saved: the subject names the inviter and
    the account, and the one link opens the invite page. The email never makes the
    invite fail: `email_status` says what happened. `sent` means the mail provider
    took it; `pending` means it is tried again with backoff, up to 5 times; `failed`
    and `not_sent` come with `email_error`. Read the invite again with
    `GET /v1/invites` to see a later result. Send it again with
    `POST /v1/invites/{invite_id}/resend`.

    One address gets at most 5 invite emails a day from all accounts together, and
    an account sends at most 100 a day. Past either, the invite is made and its
    email is not sent (`email_error` `send_failed` or `account_limit`). An address on
    a test domain, such as `example.com`, is never emailed (`send_failed`).

    Each account can have one open invite per address. A second returns 409
    `invite_exists` without email. An existing member gets 409 `already_member`. An account may
    send 20 invites an hour (429 `invite_rate_limited`).

    People: `owner`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/invites" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{"email": "grace@example.com", "role": "member"}'
    ```

    Args:
        body (InviteCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Invite]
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
    client: AuthenticatedClient,
    body: InviteCreate,
) -> Error | Invite | None:
    """ Invite a person by email

     Invites an email address with a role. The invite lasts 7 days and is used once,
    when the person accepts it with `POST /v1/invites/{invite_id}/accept` from a
    session with that address, verified. Only accepting an invitation joins the
    account. To let an existing member of another account join, enable
    `people-multi-account-joins` on the inviting account. Supabase sends the
    sign-in link when the invited person asks for one.

    Meadow emails the invite after it is saved: the subject names the inviter and
    the account, and the one link opens the invite page. The email never makes the
    invite fail: `email_status` says what happened. `sent` means the mail provider
    took it; `pending` means it is tried again with backoff, up to 5 times; `failed`
    and `not_sent` come with `email_error`. Read the invite again with
    `GET /v1/invites` to see a later result. Send it again with
    `POST /v1/invites/{invite_id}/resend`.

    One address gets at most 5 invite emails a day from all accounts together, and
    an account sends at most 100 a day. Past either, the invite is made and its
    email is not sent (`email_error` `send_failed` or `account_limit`). An address on
    a test domain, such as `example.com`, is never emailed (`send_failed`).

    Each account can have one open invite per address. A second returns 409
    `invite_exists` without email. An existing member gets 409 `already_member`. An account may
    send 20 invites an hour (429 `invite_rate_limited`).

    People: `owner`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/invites" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{"email": "grace@example.com", "role": "member"}'
    ```

    Args:
        body (InviteCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Invite
     """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: InviteCreate,
) -> Response[Error | Invite]:
    """ Invite a person by email

     Invites an email address with a role. The invite lasts 7 days and is used once,
    when the person accepts it with `POST /v1/invites/{invite_id}/accept` from a
    session with that address, verified. Only accepting an invitation joins the
    account. To let an existing member of another account join, enable
    `people-multi-account-joins` on the inviting account. Supabase sends the
    sign-in link when the invited person asks for one.

    Meadow emails the invite after it is saved: the subject names the inviter and
    the account, and the one link opens the invite page. The email never makes the
    invite fail: `email_status` says what happened. `sent` means the mail provider
    took it; `pending` means it is tried again with backoff, up to 5 times; `failed`
    and `not_sent` come with `email_error`. Read the invite again with
    `GET /v1/invites` to see a later result. Send it again with
    `POST /v1/invites/{invite_id}/resend`.

    One address gets at most 5 invite emails a day from all accounts together, and
    an account sends at most 100 a day. Past either, the invite is made and its
    email is not sent (`email_error` `send_failed` or `account_limit`). An address on
    a test domain, such as `example.com`, is never emailed (`send_failed`).

    Each account can have one open invite per address. A second returns 409
    `invite_exists` without email. An existing member gets 409 `already_member`. An account may
    send 20 invites an hour (429 `invite_rate_limited`).

    People: `owner`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/invites" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{"email": "grace@example.com", "role": "member"}'
    ```

    Args:
        body (InviteCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Invite]
     """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: InviteCreate,
) -> Error | Invite | None:
    """ Invite a person by email

     Invites an email address with a role. The invite lasts 7 days and is used once,
    when the person accepts it with `POST /v1/invites/{invite_id}/accept` from a
    session with that address, verified. Only accepting an invitation joins the
    account. To let an existing member of another account join, enable
    `people-multi-account-joins` on the inviting account. Supabase sends the
    sign-in link when the invited person asks for one.

    Meadow emails the invite after it is saved: the subject names the inviter and
    the account, and the one link opens the invite page. The email never makes the
    invite fail: `email_status` says what happened. `sent` means the mail provider
    took it; `pending` means it is tried again with backoff, up to 5 times; `failed`
    and `not_sent` come with `email_error`. Read the invite again with
    `GET /v1/invites` to see a later result. Send it again with
    `POST /v1/invites/{invite_id}/resend`.

    One address gets at most 5 invite emails a day from all accounts together, and
    an account sends at most 100 a day. Past either, the invite is made and its
    email is not sent (`email_error` `send_failed` or `account_limit`). An address on
    a test domain, such as `example.com`, is never emailed (`send_failed`).

    Each account can have one open invite per address. A second returns 409
    `invite_exists` without email. An existing member gets 409 `already_member`. An account may
    send 20 invites an hour (429 `invite_rate_limited`).

    People: `owner`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/invites" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{"email": "grace@example.com", "role": "member"}'
    ```

    Args:
        body (InviteCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Invite
     """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
