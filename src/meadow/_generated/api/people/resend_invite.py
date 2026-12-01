from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.invite import Invite
from ...types import Response


def _get_kwargs(
    invite_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/invites/{invite_id}/resend".format(
            invite_id=quote(str(invite_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Invite:
    if response.status_code == 200:
        response_200 = Invite.from_dict(response.json())

        return response_200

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
    invite_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Invite]:
    """Email an open invite again

     Emails the invite to its address again and returns the invite with the new
    `email_status`. The link and the expiry stay the same. It writes an
    `invite.resent` audit entry.

    One invite may be emailed again 3 times, at least 10 minutes after its last
    email. An account may resend 10 times an hour. Past any of these, or past the
    account's 100 invite emails a day, it is 429 `invite_email_rate_limited`. Past
    the address's 5 emails a day from all accounts, the answer is 200 with
    `email_status` `failed` and `email_error` `send_failed`. A repeat of this request
    inside 10 minutes is 429 and sends nothing. While an email for the invite is
    pending it is 409 `invite_email_pending`. A server that sends no email answers
    409 `email_not_configured`. An invite that is not open in the account is 404
    `invite_not_found`.

    People: `owner`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/invites/$INVITE_ID/resend" -H "Authorization: Bearer
    $SESSION_TOKEN"
    ```

    Args:
        invite_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Invite]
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
) -> Error | Invite | None:
    """Email an open invite again

     Emails the invite to its address again and returns the invite with the new
    `email_status`. The link and the expiry stay the same. It writes an
    `invite.resent` audit entry.

    One invite may be emailed again 3 times, at least 10 minutes after its last
    email. An account may resend 10 times an hour. Past any of these, or past the
    account's 100 invite emails a day, it is 429 `invite_email_rate_limited`. Past
    the address's 5 emails a day from all accounts, the answer is 200 with
    `email_status` `failed` and `email_error` `send_failed`. A repeat of this request
    inside 10 minutes is 429 and sends nothing. While an email for the invite is
    pending it is 409 `invite_email_pending`. A server that sends no email answers
    409 `email_not_configured`. An invite that is not open in the account is 404
    `invite_not_found`.

    People: `owner`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/invites/$INVITE_ID/resend" -H "Authorization: Bearer
    $SESSION_TOKEN"
    ```

    Args:
        invite_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Invite
    """

    return sync_detailed(
        invite_id=invite_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    invite_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Invite]:
    """Email an open invite again

     Emails the invite to its address again and returns the invite with the new
    `email_status`. The link and the expiry stay the same. It writes an
    `invite.resent` audit entry.

    One invite may be emailed again 3 times, at least 10 minutes after its last
    email. An account may resend 10 times an hour. Past any of these, or past the
    account's 100 invite emails a day, it is 429 `invite_email_rate_limited`. Past
    the address's 5 emails a day from all accounts, the answer is 200 with
    `email_status` `failed` and `email_error` `send_failed`. A repeat of this request
    inside 10 minutes is 429 and sends nothing. While an email for the invite is
    pending it is 409 `invite_email_pending`. A server that sends no email answers
    409 `email_not_configured`. An invite that is not open in the account is 404
    `invite_not_found`.

    People: `owner`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/invites/$INVITE_ID/resend" -H "Authorization: Bearer
    $SESSION_TOKEN"
    ```

    Args:
        invite_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Invite]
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
) -> Error | Invite | None:
    """Email an open invite again

     Emails the invite to its address again and returns the invite with the new
    `email_status`. The link and the expiry stay the same. It writes an
    `invite.resent` audit entry.

    One invite may be emailed again 3 times, at least 10 minutes after its last
    email. An account may resend 10 times an hour. Past any of these, or past the
    account's 100 invite emails a day, it is 429 `invite_email_rate_limited`. Past
    the address's 5 emails a day from all accounts, the answer is 200 with
    `email_status` `failed` and `email_error` `send_failed`. A repeat of this request
    inside 10 minutes is 429 and sends nothing. While an email for the invite is
    pending it is 409 `invite_email_pending`. A server that sends no email answers
    409 `email_not_configured`. An invite that is not open in the account is 404
    `invite_not_found`.

    People: `owner`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/invites/$INVITE_ID/resend" -H "Authorization: Bearer
    $SESSION_TOKEN"
    ```

    Args:
        invite_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Invite
    """

    return (
        await asyncio_detailed(
            invite_id=invite_id,
            client=client,
        )
    ).parsed
