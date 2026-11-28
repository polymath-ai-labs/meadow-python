from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_members_response_200 import ListMembersResponse200
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/members",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListMembersResponse200:
    if response.status_code == 200:
        response_200 = ListMembersResponse200.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ListMembersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ListMembersResponse200]:
    """List the people in the account

     Every person in the account with their role, newest last.

    People: any role. An API key gets 403 `scope_missing`: no key manages people.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/members" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListMembersResponse200]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | ListMembersResponse200 | None:
    """List the people in the account

     Every person in the account with their role, newest last.

    People: any role. An API key gets 403 `scope_missing`: no key manages people.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/members" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListMembersResponse200
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ListMembersResponse200]:
    """List the people in the account

     Every person in the account with their role, newest last.

    People: any role. An API key gets 403 `scope_missing`: no key manages people.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/members" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListMembersResponse200]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | ListMembersResponse200 | None:
    """List the people in the account

     Every person in the account with their role, newest last.

    People: any role. An API key gets 403 `scope_missing`: no key manages people.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/members" -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListMembersResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
