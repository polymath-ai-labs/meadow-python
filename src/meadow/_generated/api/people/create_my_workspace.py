from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.self_serve_workspace import SelfServeWorkspace
from ...models.self_serve_workspace_create import SelfServeWorkspaceCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SelfServeWorkspaceCreate | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/me/workspace",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SelfServeWorkspace:
    if response.status_code == 200:
        response_200 = SelfServeWorkspace.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = SelfServeWorkspace.from_dict(response.json())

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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | SelfServeWorkspace]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SelfServeWorkspaceCreate | Unset = UNSET,
) -> Response[Error | SelfServeWorkspace]:
    """ Provision a personal workspace for the signed-in person

     Creates a personal Meadow account, an `owner` membership for the caller,
    a starter `default` project, and a `workspace.provisioned` audit entry in
    one database transaction when self-serve signup is enabled on the server.
    Requires a verified email (`user.email_verified: true`); an unverified
    session gets 403 `email_not_verified`.

    When self-serve signup is disabled on the server (the default), every
    session call gets 403 `self_serve_disabled` and nothing is created.

    A retry returns the selected account and its first visible project with
    `created: false`. Meadow never creates an extra workspace for an existing
    member. With multiple memberships, send `X-Meadow-Account` or receive
    403 `no_account_access`.

    Each API instance accepts five attempts per verified user per hour.

    People: any signed-in person with a verified email. An API key gets 403
    `scope_missing`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/me/workspace" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{}'
    ```

    Args:
        body (SelfServeWorkspaceCreate | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SelfServeWorkspace]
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
    body: SelfServeWorkspaceCreate | Unset = UNSET,
) -> Error | SelfServeWorkspace | None:
    """ Provision a personal workspace for the signed-in person

     Creates a personal Meadow account, an `owner` membership for the caller,
    a starter `default` project, and a `workspace.provisioned` audit entry in
    one database transaction when self-serve signup is enabled on the server.
    Requires a verified email (`user.email_verified: true`); an unverified
    session gets 403 `email_not_verified`.

    When self-serve signup is disabled on the server (the default), every
    session call gets 403 `self_serve_disabled` and nothing is created.

    A retry returns the selected account and its first visible project with
    `created: false`. Meadow never creates an extra workspace for an existing
    member. With multiple memberships, send `X-Meadow-Account` or receive
    403 `no_account_access`.

    Each API instance accepts five attempts per verified user per hour.

    People: any signed-in person with a verified email. An API key gets 403
    `scope_missing`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/me/workspace" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{}'
    ```

    Args:
        body (SelfServeWorkspaceCreate | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SelfServeWorkspace
     """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SelfServeWorkspaceCreate | Unset = UNSET,
) -> Response[Error | SelfServeWorkspace]:
    """ Provision a personal workspace for the signed-in person

     Creates a personal Meadow account, an `owner` membership for the caller,
    a starter `default` project, and a `workspace.provisioned` audit entry in
    one database transaction when self-serve signup is enabled on the server.
    Requires a verified email (`user.email_verified: true`); an unverified
    session gets 403 `email_not_verified`.

    When self-serve signup is disabled on the server (the default), every
    session call gets 403 `self_serve_disabled` and nothing is created.

    A retry returns the selected account and its first visible project with
    `created: false`. Meadow never creates an extra workspace for an existing
    member. With multiple memberships, send `X-Meadow-Account` or receive
    403 `no_account_access`.

    Each API instance accepts five attempts per verified user per hour.

    People: any signed-in person with a verified email. An API key gets 403
    `scope_missing`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/me/workspace" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{}'
    ```

    Args:
        body (SelfServeWorkspaceCreate | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SelfServeWorkspace]
     """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SelfServeWorkspaceCreate | Unset = UNSET,
) -> Error | SelfServeWorkspace | None:
    """ Provision a personal workspace for the signed-in person

     Creates a personal Meadow account, an `owner` membership for the caller,
    a starter `default` project, and a `workspace.provisioned` audit entry in
    one database transaction when self-serve signup is enabled on the server.
    Requires a verified email (`user.email_verified: true`); an unverified
    session gets 403 `email_not_verified`.

    When self-serve signup is disabled on the server (the default), every
    session call gets 403 `self_serve_disabled` and nothing is created.

    A retry returns the selected account and its first visible project with
    `created: false`. Meadow never creates an extra workspace for an existing
    member. With multiple memberships, send `X-Meadow-Account` or receive
    403 `no_account_access`.

    Each API instance accepts five attempts per verified user per hour.

    People: any signed-in person with a verified email. An API key gets 403
    `scope_missing`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/me/workspace" \\
      -H "Authorization: Bearer $SESSION_TOKEN" -H "Content-Type: application/json" \\
      -d '{}'
    ```

    Args:
        body (SelfServeWorkspaceCreate | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SelfServeWorkspace
     """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
