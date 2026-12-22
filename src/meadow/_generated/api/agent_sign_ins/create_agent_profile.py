from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agent_profile import AgentProfile
from ...models.agent_profile_create import AgentProfileCreate
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: AgentProfileCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/agent-profiles",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AgentProfile | Error:
    if response.status_code == 201:
        response_201 = AgentProfile.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AgentProfile | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AgentProfileCreate,
) -> Response[AgentProfile | Error]:
    """Create a personal agent harness profile

     Creates a named multi-harness agent profile owned strictly by you across all
    projects you can access in this account. No `x-meadow-project` header is
    required. Setting `is_default: true` atomically clears any previous default
    profile in the same transaction. Every `personal_api_key` harness must reference
    an existing key in your personal `user-api-keys` store. Each person can store
    up to 50 profiles per account.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        body (AgentProfileCreate): Create a personal agent harness profile. Unknown fields return
            400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProfile | Error]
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
    client: AuthenticatedClient | Client,
    body: AgentProfileCreate,
) -> AgentProfile | Error | None:
    """Create a personal agent harness profile

     Creates a named multi-harness agent profile owned strictly by you across all
    projects you can access in this account. No `x-meadow-project` header is
    required. Setting `is_default: true` atomically clears any previous default
    profile in the same transaction. Every `personal_api_key` harness must reference
    an existing key in your personal `user-api-keys` store. Each person can store
    up to 50 profiles per account.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        body (AgentProfileCreate): Create a personal agent harness profile. Unknown fields return
            400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProfile | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AgentProfileCreate,
) -> Response[AgentProfile | Error]:
    """Create a personal agent harness profile

     Creates a named multi-harness agent profile owned strictly by you across all
    projects you can access in this account. No `x-meadow-project` header is
    required. Setting `is_default: true` atomically clears any previous default
    profile in the same transaction. Every `personal_api_key` harness must reference
    an existing key in your personal `user-api-keys` store. Each person can store
    up to 50 profiles per account.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        body (AgentProfileCreate): Create a personal agent harness profile. Unknown fields return
            400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentProfile | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AgentProfileCreate,
) -> AgentProfile | Error | None:
    """Create a personal agent harness profile

     Creates a named multi-harness agent profile owned strictly by you across all
    projects you can access in this account. No `x-meadow-project` header is
    required. Setting `is_default: true` atomically clears any previous default
    profile in the same transaction. Every `personal_api_key` harness must reference
    an existing key in your personal `user-api-keys` store. Each person can store
    up to 50 profiles per account.

    Scope: `admin` (for human-created API keys), or a signed-in account member, admin or owner.

    Args:
        body (AgentProfileCreate): Create a personal agent harness profile. Unknown fields return
            400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentProfile | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
