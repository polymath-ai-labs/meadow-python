from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.project_agent_login import ProjectAgentLogin
from ...models.start_project_agent_login_request import StartProjectAgentLoginRequest
from ...types import Response


def _get_kwargs(
    *,
    body: StartProjectAgentLoginRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/agent-logins",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ProjectAgentLogin:
    if response.status_code == 201:
        response_201 = ProjectAgentLogin.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ProjectAgentLogin]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: StartProjectAgentLoginRequest,
) -> Response[Error | ProjectAgentLogin]:
    """Start a user-level coding agent sign-in without a running machine

     Start one short-lived personal sign-in for your user profile in this account.
    Once connected, the sign-in works across every project you belong to in this
    account without copying. Open the link in a new tab and never share a sign-in
    code. The provider must have enabled this integration.

    Requires a signed-in account member, admin or owner and the `agent-sign-ins` flag. API keys cannot
    call this route.

    Args:
        body (StartProjectAgentLoginRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProjectAgentLogin]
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
    body: StartProjectAgentLoginRequest,
) -> Error | ProjectAgentLogin | None:
    """Start a user-level coding agent sign-in without a running machine

     Start one short-lived personal sign-in for your user profile in this account.
    Once connected, the sign-in works across every project you belong to in this
    account without copying. Open the link in a new tab and never share a sign-in
    code. The provider must have enabled this integration.

    Requires a signed-in account member, admin or owner and the `agent-sign-ins` flag. API keys cannot
    call this route.

    Args:
        body (StartProjectAgentLoginRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProjectAgentLogin
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: StartProjectAgentLoginRequest,
) -> Response[Error | ProjectAgentLogin]:
    """Start a user-level coding agent sign-in without a running machine

     Start one short-lived personal sign-in for your user profile in this account.
    Once connected, the sign-in works across every project you belong to in this
    account without copying. Open the link in a new tab and never share a sign-in
    code. The provider must have enabled this integration.

    Requires a signed-in account member, admin or owner and the `agent-sign-ins` flag. API keys cannot
    call this route.

    Args:
        body (StartProjectAgentLoginRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProjectAgentLogin]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: StartProjectAgentLoginRequest,
) -> Error | ProjectAgentLogin | None:
    """Start a user-level coding agent sign-in without a running machine

     Start one short-lived personal sign-in for your user profile in this account.
    Once connected, the sign-in works across every project you belong to in this
    account without copying. Open the link in a new tab and never share a sign-in
    code. The provider must have enabled this integration.

    Requires a signed-in account member, admin or owner and the `agent-sign-ins` flag. API keys cannot
    call this route.

    Args:
        body (StartProjectAgentLoginRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProjectAgentLogin
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
