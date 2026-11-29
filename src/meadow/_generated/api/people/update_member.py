from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.member import Member
from ...models.member_update import MemberUpdate
from ...types import Response


def _get_kwargs(
    user_id: str,
    *,
    body: MemberUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/members/{user_id}".format(
            user_id=quote(str(user_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Member:
    if response.status_code == 200:
        response_200 = Member.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Member]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MemberUpdate,
) -> Response[Error | Member]:
    """ Change a person's role

     Sets the person's role. The last owner cannot be given a lower role
    (409 `last_owner`): give another person `owner` first.

    A lower role revokes, in the same transaction, the keys the person minted that
    the new role could not mint: every key with the `admin` scope when they drop
    below `admin`, and every key when they become a `viewer`. Keys minted from a
    revoked key are revoked with it. A drop to `member` or `viewer` also revokes
    the keys they minted in restricted projects they were not added to. Each
    revoked key gets an `api_key.deleted` audit entry with `reason` `member.updated`.

    People: `owner`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/members/$USER_ID" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{"role": "admin"}'
    ```

    Args:
        user_id (str):
        body (MemberUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Member]
     """

    kwargs = _get_kwargs(
        user_id=user_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MemberUpdate,
) -> Error | Member | None:
    """ Change a person's role

     Sets the person's role. The last owner cannot be given a lower role
    (409 `last_owner`): give another person `owner` first.

    A lower role revokes, in the same transaction, the keys the person minted that
    the new role could not mint: every key with the `admin` scope when they drop
    below `admin`, and every key when they become a `viewer`. Keys minted from a
    revoked key are revoked with it. A drop to `member` or `viewer` also revokes
    the keys they minted in restricted projects they were not added to. Each
    revoked key gets an `api_key.deleted` audit entry with `reason` `member.updated`.

    People: `owner`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/members/$USER_ID" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{"role": "admin"}'
    ```

    Args:
        user_id (str):
        body (MemberUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Member
     """

    return sync_detailed(
        user_id=user_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MemberUpdate,
) -> Response[Error | Member]:
    """ Change a person's role

     Sets the person's role. The last owner cannot be given a lower role
    (409 `last_owner`): give another person `owner` first.

    A lower role revokes, in the same transaction, the keys the person minted that
    the new role could not mint: every key with the `admin` scope when they drop
    below `admin`, and every key when they become a `viewer`. Keys minted from a
    revoked key are revoked with it. A drop to `member` or `viewer` also revokes
    the keys they minted in restricted projects they were not added to. Each
    revoked key gets an `api_key.deleted` audit entry with `reason` `member.updated`.

    People: `owner`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/members/$USER_ID" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{"role": "admin"}'
    ```

    Args:
        user_id (str):
        body (MemberUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Member]
     """

    kwargs = _get_kwargs(
        user_id=user_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MemberUpdate,
) -> Error | Member | None:
    """ Change a person's role

     Sets the person's role. The last owner cannot be given a lower role
    (409 `last_owner`): give another person `owner` first.

    A lower role revokes, in the same transaction, the keys the person minted that
    the new role could not mint: every key with the `admin` scope when they drop
    below `admin`, and every key when they become a `viewer`. Keys minted from a
    revoked key are revoked with it. A drop to `member` or `viewer` also revokes
    the keys they minted in restricted projects they were not added to. Each
    revoked key gets an `api_key.deleted` audit entry with `reason` `member.updated`.

    People: `owner`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/members/$USER_ID" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{"role": "admin"}'
    ```

    Args:
        user_id (str):
        body (MemberUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Member
     """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            body=body,
        )
    ).parsed
