from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.invite_link import InviteLink
from ...types import Response


def _get_kwargs(
    token: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/invite-links/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | InviteLink:
    if response.status_code == 200:
        response_200 = InviteLink.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | InviteLink]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | InviteLink]:
    """Read an open invite from its link

     Shows the invite page before the person signs in: the account's name, the role,
    the invited address with all but its first letter hidden, and when the invite
    expires. It needs no credential and grants nothing: joining still needs
    `POST /v1/invites/{invite_id}/accept`, with the same id, from a session whose
    verified email is the invited address.

    Unknown, used, withdrawn or expired tokens and invitations to disabled
    accounts all get 404 `invite_not_found`. More than 600 reads per sender per
    hour per instance get 429 `rate_limited`. The dashboard can sign a visitor ID
    so visitors behind the same server have separate limits. The token carries 130
    random bits, so guessing gains nothing within it.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/invite-links/$INVITE_ID"
    ```

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InviteLink]
    """

    kwargs = _get_kwargs(
        token=token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | InviteLink | None:
    """Read an open invite from its link

     Shows the invite page before the person signs in: the account's name, the role,
    the invited address with all but its first letter hidden, and when the invite
    expires. It needs no credential and grants nothing: joining still needs
    `POST /v1/invites/{invite_id}/accept`, with the same id, from a session whose
    verified email is the invited address.

    Unknown, used, withdrawn or expired tokens and invitations to disabled
    accounts all get 404 `invite_not_found`. More than 600 reads per sender per
    hour per instance get 429 `rate_limited`. The dashboard can sign a visitor ID
    so visitors behind the same server have separate limits. The token carries 130
    random bits, so guessing gains nothing within it.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/invite-links/$INVITE_ID"
    ```

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InviteLink
    """

    return sync_detailed(
        token=token,
        client=client,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | InviteLink]:
    """Read an open invite from its link

     Shows the invite page before the person signs in: the account's name, the role,
    the invited address with all but its first letter hidden, and when the invite
    expires. It needs no credential and grants nothing: joining still needs
    `POST /v1/invites/{invite_id}/accept`, with the same id, from a session whose
    verified email is the invited address.

    Unknown, used, withdrawn or expired tokens and invitations to disabled
    accounts all get 404 `invite_not_found`. More than 600 reads per sender per
    hour per instance get 429 `rate_limited`. The dashboard can sign a visitor ID
    so visitors behind the same server have separate limits. The token carries 130
    random bits, so guessing gains nothing within it.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/invite-links/$INVITE_ID"
    ```

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InviteLink]
    """

    kwargs = _get_kwargs(
        token=token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | InviteLink | None:
    """Read an open invite from its link

     Shows the invite page before the person signs in: the account's name, the role,
    the invited address with all but its first letter hidden, and when the invite
    expires. It needs no credential and grants nothing: joining still needs
    `POST /v1/invites/{invite_id}/accept`, with the same id, from a session whose
    verified email is the invited address.

    Unknown, used, withdrawn or expired tokens and invitations to disabled
    accounts all get 404 `invite_not_found`. More than 600 reads per sender per
    hour per instance get 429 `rate_limited`. The dashboard can sign a visitor ID
    so visitors behind the same server have separate limits. The token carries 130
    random bits, so guessing gains nothing within it.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/invite-links/$INVITE_ID"
    ```

    Args:
        token (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InviteLink
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
        )
    ).parsed
