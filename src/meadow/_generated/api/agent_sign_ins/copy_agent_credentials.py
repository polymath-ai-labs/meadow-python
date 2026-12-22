from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agent_credential_copy import AgentCredentialCopy
from ...models.copy_agent_credentials_request import CopyAgentCredentialsRequest
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    project_id: str,
    *,
    body: CopyAgentCredentialsRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/projects/{project_id}/agent-credentials/copy".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AgentCredentialCopy | Error:
    if response.status_code == 200:
        response_200 = AgentCredentialCopy.from_dict(response.json())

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
) -> Response[AgentCredentialCopy | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str,
    *,
    client: AuthenticatedClient,
    body: CopyAgentCredentialsRequest,
) -> Response[AgentCredentialCopy | Error]:
    """Legacy no-op copy of agent sign-ins between projects

     User-level coding agent sign-ins are now automatically available across every
    project you belong to in the account, so copying between projects is no longer
    needed. This route remains for backwards compatibility and returns a 200 result
    with `copied: 0` and an empty `sign_ins` list.

    Requires a signed-in account member, admin or owner, `x-meadow-project` and the `agent-sign-ins`
    flag. API keys cannot call this route.

    Args:
        project_id (str):
        body (CopyAgentCredentialsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCredentialCopy | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    *,
    client: AuthenticatedClient,
    body: CopyAgentCredentialsRequest,
) -> AgentCredentialCopy | Error | None:
    """Legacy no-op copy of agent sign-ins between projects

     User-level coding agent sign-ins are now automatically available across every
    project you belong to in the account, so copying between projects is no longer
    needed. This route remains for backwards compatibility and returns a 200 result
    with `copied: 0` and an empty `sign_ins` list.

    Requires a signed-in account member, admin or owner, `x-meadow-project` and the `agent-sign-ins`
    flag. API keys cannot call this route.

    Args:
        project_id (str):
        body (CopyAgentCredentialsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCredentialCopy | Error
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_id: str,
    *,
    client: AuthenticatedClient,
    body: CopyAgentCredentialsRequest,
) -> Response[AgentCredentialCopy | Error]:
    """Legacy no-op copy of agent sign-ins between projects

     User-level coding agent sign-ins are now automatically available across every
    project you belong to in the account, so copying between projects is no longer
    needed. This route remains for backwards compatibility and returns a 200 result
    with `copied: 0` and an empty `sign_ins` list.

    Requires a signed-in account member, admin or owner, `x-meadow-project` and the `agent-sign-ins`
    flag. API keys cannot call this route.

    Args:
        project_id (str):
        body (CopyAgentCredentialsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCredentialCopy | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    *,
    client: AuthenticatedClient,
    body: CopyAgentCredentialsRequest,
) -> AgentCredentialCopy | Error | None:
    """Legacy no-op copy of agent sign-ins between projects

     User-level coding agent sign-ins are now automatically available across every
    project you belong to in the account, so copying between projects is no longer
    needed. This route remains for backwards compatibility and returns a 200 result
    with `copied: 0` and an empty `sign_ins` list.

    Requires a signed-in account member, admin or owner, `x-meadow-project` and the `agent-sign-ins`
    flag. API keys cannot call this route.

    Args:
        project_id (str):
        body (CopyAgentCredentialsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCredentialCopy | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
        )
    ).parsed
