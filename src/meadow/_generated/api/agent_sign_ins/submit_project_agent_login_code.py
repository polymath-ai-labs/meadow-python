from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.project_agent_login import ProjectAgentLogin
from ...models.submit_project_agent_login_code_request import SubmitProjectAgentLoginCodeRequest
from ...types import Response


def _get_kwargs(
    project_id: str,
    login_id: str,
    *,
    body: SubmitProjectAgentLoginCodeRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/projects/{project_id}/agent-logins/{login_id}/code".format(
            project_id=quote(str(project_id), safe=""),
            login_id=quote(str(login_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ProjectAgentLogin:
    if response.status_code == 200:
        response_200 = ProjectAgentLogin.from_dict(response.json())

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
    project_id: str,
    login_id: str,
    *,
    client: AuthenticatedClient,
    body: SubmitProjectAgentLoginCodeRequest,
) -> Response[Error | ProjectAgentLogin]:
    """Complete a Claude Code sign-in

     Submit the code once in the request body. Include the state suffix when supplied. If the reply is
    lost, check the sign-in status before taking another action.

    Requires a signed-in account member, admin or owner, `x-meadow-project` and the `agent-sign-ins`
    flag. API keys cannot call this route.

    Args:
        project_id (str):
        login_id (str):
        body (SubmitProjectAgentLoginCodeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProjectAgentLogin]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        login_id=login_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    login_id: str,
    *,
    client: AuthenticatedClient,
    body: SubmitProjectAgentLoginCodeRequest,
) -> Error | ProjectAgentLogin | None:
    """Complete a Claude Code sign-in

     Submit the code once in the request body. Include the state suffix when supplied. If the reply is
    lost, check the sign-in status before taking another action.

    Requires a signed-in account member, admin or owner, `x-meadow-project` and the `agent-sign-ins`
    flag. API keys cannot call this route.

    Args:
        project_id (str):
        login_id (str):
        body (SubmitProjectAgentLoginCodeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProjectAgentLogin
    """

    return sync_detailed(
        project_id=project_id,
        login_id=login_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_id: str,
    login_id: str,
    *,
    client: AuthenticatedClient,
    body: SubmitProjectAgentLoginCodeRequest,
) -> Response[Error | ProjectAgentLogin]:
    """Complete a Claude Code sign-in

     Submit the code once in the request body. Include the state suffix when supplied. If the reply is
    lost, check the sign-in status before taking another action.

    Requires a signed-in account member, admin or owner, `x-meadow-project` and the `agent-sign-ins`
    flag. API keys cannot call this route.

    Args:
        project_id (str):
        login_id (str):
        body (SubmitProjectAgentLoginCodeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProjectAgentLogin]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        login_id=login_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    login_id: str,
    *,
    client: AuthenticatedClient,
    body: SubmitProjectAgentLoginCodeRequest,
) -> Error | ProjectAgentLogin | None:
    """Complete a Claude Code sign-in

     Submit the code once in the request body. Include the state suffix when supplied. If the reply is
    lost, check the sign-in status before taking another action.

    Requires a signed-in account member, admin or owner, `x-meadow-project` and the `agent-sign-ins`
    flag. API keys cannot call this route.

    Args:
        project_id (str):
        login_id (str):
        body (SubmitProjectAgentLoginCodeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProjectAgentLogin
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            login_id=login_id,
            client=client,
            body=body,
        )
    ).parsed
