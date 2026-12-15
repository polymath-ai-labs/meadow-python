from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_environment import MachineEnvironment
from ...models.machine_environment_update import MachineEnvironmentUpdate
from ...types import Response


def _get_kwargs(
    project_id: str,
    env_id: str,
    *,
    body: MachineEnvironmentUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/projects/{project_id}/environments/{env_id}".format(
            project_id=quote(str(project_id), safe=""),
            env_id=quote(str(env_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineEnvironment:
    if response.status_code == 200:
        response_200 = MachineEnvironment.from_dict(response.json())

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
) -> Response[Error | MachineEnvironment]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str,
    env_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineEnvironmentUpdate,
) -> Response[Error | MachineEnvironment]:
    """Update a project machine environment preset

     Updates a machine environment preset. When `safe_for_third_parties` is true,
    all owner env vars, secret files, GitHub access, agent sign-ins, and repo
    setup scripts are withheld regardless of individual toggles.

    Off by default, behind the `sandbox-machine-environments` feature flag.

    Scope: `admin`. People: `owner` or `admin`.

    Args:
        project_id (str):
        env_id (str):
        body (MachineEnvironmentUpdate): Request body for updating a project machine environment
            preset.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineEnvironment]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        env_id=env_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    env_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineEnvironmentUpdate,
) -> Error | MachineEnvironment | None:
    """Update a project machine environment preset

     Updates a machine environment preset. When `safe_for_third_parties` is true,
    all owner env vars, secret files, GitHub access, agent sign-ins, and repo
    setup scripts are withheld regardless of individual toggles.

    Off by default, behind the `sandbox-machine-environments` feature flag.

    Scope: `admin`. People: `owner` or `admin`.

    Args:
        project_id (str):
        env_id (str):
        body (MachineEnvironmentUpdate): Request body for updating a project machine environment
            preset.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineEnvironment
    """

    return sync_detailed(
        project_id=project_id,
        env_id=env_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_id: str,
    env_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineEnvironmentUpdate,
) -> Response[Error | MachineEnvironment]:
    """Update a project machine environment preset

     Updates a machine environment preset. When `safe_for_third_parties` is true,
    all owner env vars, secret files, GitHub access, agent sign-ins, and repo
    setup scripts are withheld regardless of individual toggles.

    Off by default, behind the `sandbox-machine-environments` feature flag.

    Scope: `admin`. People: `owner` or `admin`.

    Args:
        project_id (str):
        env_id (str):
        body (MachineEnvironmentUpdate): Request body for updating a project machine environment
            preset.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineEnvironment]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        env_id=env_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    env_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineEnvironmentUpdate,
) -> Error | MachineEnvironment | None:
    """Update a project machine environment preset

     Updates a machine environment preset. When `safe_for_third_parties` is true,
    all owner env vars, secret files, GitHub access, agent sign-ins, and repo
    setup scripts are withheld regardless of individual toggles.

    Off by default, behind the `sandbox-machine-environments` feature flag.

    Scope: `admin`. People: `owner` or `admin`.

    Args:
        project_id (str):
        env_id (str):
        body (MachineEnvironmentUpdate): Request body for updating a project machine environment
            preset.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineEnvironment
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            env_id=env_id,
            client=client,
            body=body,
        )
    ).parsed
