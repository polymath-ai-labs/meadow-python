from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.membership import Membership
from ...types import Response


def _get_kwargs(
    invite_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/invites/{invite_id}/accept".format(
            invite_id=quote(str(invite_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Membership:
    if response.status_code == 200:
        response_200 = Membership.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Membership]:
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
) -> Response[Error | Membership]:
    """Accept an invite and join its account

     Joins the signed-in person to the invite's account with the invite's role. In
    one transaction it adds the membership, marks the invite used and writes a
    `member.joined` audit entry. This is the only way into an account: no request
    joins by itself, and there is no membership before this call. The invite link
    carries the invite id, so the invite page accepts with the same id.

    The session's email must be the invite's, and verified (`user.email_verified` on
    `GET /v1/me`); an unverified email gets 403 `email_not_verified`. A person who
    already belongs to an account gets 409 `already_member`: one account per person.
    Both are answered before the invite is looked up, so neither says whether an
    invite exists. An unknown, used, revoked or expired invite, one of a disabled
    account, or one sent to another address gets the same 404 `invite_not_found`.

    People: any signed-in person, with or without an account. An API key gets 403
    `scope_missing`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/invites/$INVITE_ID/accept" -H "Authorization: Bearer
    $SESSION_TOKEN"
    ```

    Args:
        invite_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Membership]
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
) -> Error | Membership | None:
    """Accept an invite and join its account

     Joins the signed-in person to the invite's account with the invite's role. In
    one transaction it adds the membership, marks the invite used and writes a
    `member.joined` audit entry. This is the only way into an account: no request
    joins by itself, and there is no membership before this call. The invite link
    carries the invite id, so the invite page accepts with the same id.

    The session's email must be the invite's, and verified (`user.email_verified` on
    `GET /v1/me`); an unverified email gets 403 `email_not_verified`. A person who
    already belongs to an account gets 409 `already_member`: one account per person.
    Both are answered before the invite is looked up, so neither says whether an
    invite exists. An unknown, used, revoked or expired invite, one of a disabled
    account, or one sent to another address gets the same 404 `invite_not_found`.

    People: any signed-in person, with or without an account. An API key gets 403
    `scope_missing`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/invites/$INVITE_ID/accept" -H "Authorization: Bearer
    $SESSION_TOKEN"
    ```

    Args:
        invite_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Membership
    """

    return sync_detailed(
        invite_id=invite_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    invite_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Membership]:
    """Accept an invite and join its account

     Joins the signed-in person to the invite's account with the invite's role. In
    one transaction it adds the membership, marks the invite used and writes a
    `member.joined` audit entry. This is the only way into an account: no request
    joins by itself, and there is no membership before this call. The invite link
    carries the invite id, so the invite page accepts with the same id.

    The session's email must be the invite's, and verified (`user.email_verified` on
    `GET /v1/me`); an unverified email gets 403 `email_not_verified`. A person who
    already belongs to an account gets 409 `already_member`: one account per person.
    Both are answered before the invite is looked up, so neither says whether an
    invite exists. An unknown, used, revoked or expired invite, one of a disabled
    account, or one sent to another address gets the same 404 `invite_not_found`.

    People: any signed-in person, with or without an account. An API key gets 403
    `scope_missing`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/invites/$INVITE_ID/accept" -H "Authorization: Bearer
    $SESSION_TOKEN"
    ```

    Args:
        invite_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Membership]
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
) -> Error | Membership | None:
    """Accept an invite and join its account

     Joins the signed-in person to the invite's account with the invite's role. In
    one transaction it adds the membership, marks the invite used and writes a
    `member.joined` audit entry. This is the only way into an account: no request
    joins by itself, and there is no membership before this call. The invite link
    carries the invite id, so the invite page accepts with the same id.

    The session's email must be the invite's, and verified (`user.email_verified` on
    `GET /v1/me`); an unverified email gets 403 `email_not_verified`. A person who
    already belongs to an account gets 409 `already_member`: one account per person.
    Both are answered before the invite is looked up, so neither says whether an
    invite exists. An unknown, used, revoked or expired invite, one of a disabled
    account, or one sent to another address gets the same 404 `invite_not_found`.

    People: any signed-in person, with or without an account. An API key gets 403
    `scope_missing`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/invites/$INVITE_ID/accept" -H "Authorization: Bearer
    $SESSION_TOKEN"
    ```

    Args:
        invite_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Membership
    """

    return (
        await asyncio_detailed(
            invite_id=invite_id,
            client=client,
        )
    ).parsed
