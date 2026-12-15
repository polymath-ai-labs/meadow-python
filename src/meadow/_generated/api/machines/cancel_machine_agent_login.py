from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_agent_login import MachineAgentLogin
from ...types import Response


def _get_kwargs(
    machine_id: str,
    login_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/machines/{machine_id}/agent-logins/{login_id}".format(
            machine_id=quote(str(machine_id), safe=""),
            login_id=quote(str(login_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineAgentLogin:
    if response.status_code == 200:
        response_200 = MachineAgentLogin.from_dict(response.json())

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
) -> Response[Error | MachineAgentLogin]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    machine_id: str,
    login_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | MachineAgentLogin]:
    """Cancel an in-flight private coding agent sign-in

     Cancels a pending or awaiting-browser private agent login attempt, invalidates
    its single-use channel ticket, stops any in-flight login process inside the
    machine, and preserves any previously connected account.

    Preview: behind the `private-agent-logins` feature flag, off by default (returns
    403 `feature_disabled` while off; never accepts a machine key).

    Scope: `machines` (owned by a person), or a signed-in `member` or higher in
    the dashboard (with `x-meadow-project`).

    Args:
        machine_id (str):
        login_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineAgentLogin]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        login_id=login_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    login_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | MachineAgentLogin | None:
    """Cancel an in-flight private coding agent sign-in

     Cancels a pending or awaiting-browser private agent login attempt, invalidates
    its single-use channel ticket, stops any in-flight login process inside the
    machine, and preserves any previously connected account.

    Preview: behind the `private-agent-logins` feature flag, off by default (returns
    403 `feature_disabled` while off; never accepts a machine key).

    Scope: `machines` (owned by a person), or a signed-in `member` or higher in
    the dashboard (with `x-meadow-project`).

    Args:
        machine_id (str):
        login_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineAgentLogin
    """

    return sync_detailed(
        machine_id=machine_id,
        login_id=login_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    login_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | MachineAgentLogin]:
    """Cancel an in-flight private coding agent sign-in

     Cancels a pending or awaiting-browser private agent login attempt, invalidates
    its single-use channel ticket, stops any in-flight login process inside the
    machine, and preserves any previously connected account.

    Preview: behind the `private-agent-logins` feature flag, off by default (returns
    403 `feature_disabled` while off; never accepts a machine key).

    Scope: `machines` (owned by a person), or a signed-in `member` or higher in
    the dashboard (with `x-meadow-project`).

    Args:
        machine_id (str):
        login_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineAgentLogin]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        login_id=login_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    login_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | MachineAgentLogin | None:
    """Cancel an in-flight private coding agent sign-in

     Cancels a pending or awaiting-browser private agent login attempt, invalidates
    its single-use channel ticket, stops any in-flight login process inside the
    machine, and preserves any previously connected account.

    Preview: behind the `private-agent-logins` feature flag, off by default (returns
    403 `feature_disabled` while off; never accepts a machine key).

    Scope: `machines` (owned by a person), or a signed-in `member` or higher in
    the dashboard (with `x-meadow-project`).

    Args:
        machine_id (str):
        login_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineAgentLogin
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            login_id=login_id,
            client=client,
        )
    ).parsed
