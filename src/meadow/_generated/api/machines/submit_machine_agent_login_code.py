from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_agent_login import MachineAgentLogin
from ...models.submit_machine_agent_login_code_request import SubmitMachineAgentLoginCodeRequest
from ...types import Response


def _get_kwargs(
    machine_id: str,
    login_id: str,
    *,
    body: SubmitMachineAgentLoginCodeRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/agent-logins/{login_id}/code".format(
            machine_id=quote(str(machine_id), safe=""),
            login_id=quote(str(login_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineAgentLogin:
    if response.status_code == 200:
        response_200 = MachineAgentLogin.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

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
    body: SubmitMachineAgentLoginCodeRequest,
) -> Response[Error | MachineAgentLogin]:
    """Submit an authorization code for a detached private agent sign-in

     Delivers a single-line authorization code returned by the official provider
    login page to the detached login attempt's private stdin FIFO inside the
    owner's machine. Strictly owner-only: rejects machine keys, non-owners,
    wrong-project callers, and terminal or cancelled attempts.

    The submitted code is never stored in Meadow databases or written to logs.

    Preview: behind the `private-agent-logins` feature flag, off by default (returns
    403 `feature_disabled` while off; never accepts a machine key).

    Scope: `machines` (owned by a person), or a signed-in `member` or higher in
    the dashboard (with `x-meadow-project`).

    Args:
        machine_id (str):
        login_id (str):
        body (SubmitMachineAgentLoginCodeRequest): Request body for `POST
            /v1/machines/{machine_id}/agent-logins/{login_id}/code`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineAgentLogin]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        login_id=login_id,
        body=body,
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
    body: SubmitMachineAgentLoginCodeRequest,
) -> Error | MachineAgentLogin | None:
    """Submit an authorization code for a detached private agent sign-in

     Delivers a single-line authorization code returned by the official provider
    login page to the detached login attempt's private stdin FIFO inside the
    owner's machine. Strictly owner-only: rejects machine keys, non-owners,
    wrong-project callers, and terminal or cancelled attempts.

    The submitted code is never stored in Meadow databases or written to logs.

    Preview: behind the `private-agent-logins` feature flag, off by default (returns
    403 `feature_disabled` while off; never accepts a machine key).

    Scope: `machines` (owned by a person), or a signed-in `member` or higher in
    the dashboard (with `x-meadow-project`).

    Args:
        machine_id (str):
        login_id (str):
        body (SubmitMachineAgentLoginCodeRequest): Request body for `POST
            /v1/machines/{machine_id}/agent-logins/{login_id}/code`.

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
        body=body,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    login_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitMachineAgentLoginCodeRequest,
) -> Response[Error | MachineAgentLogin]:
    """Submit an authorization code for a detached private agent sign-in

     Delivers a single-line authorization code returned by the official provider
    login page to the detached login attempt's private stdin FIFO inside the
    owner's machine. Strictly owner-only: rejects machine keys, non-owners,
    wrong-project callers, and terminal or cancelled attempts.

    The submitted code is never stored in Meadow databases or written to logs.

    Preview: behind the `private-agent-logins` feature flag, off by default (returns
    403 `feature_disabled` while off; never accepts a machine key).

    Scope: `machines` (owned by a person), or a signed-in `member` or higher in
    the dashboard (with `x-meadow-project`).

    Args:
        machine_id (str):
        login_id (str):
        body (SubmitMachineAgentLoginCodeRequest): Request body for `POST
            /v1/machines/{machine_id}/agent-logins/{login_id}/code`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineAgentLogin]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        login_id=login_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    login_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitMachineAgentLoginCodeRequest,
) -> Error | MachineAgentLogin | None:
    """Submit an authorization code for a detached private agent sign-in

     Delivers a single-line authorization code returned by the official provider
    login page to the detached login attempt's private stdin FIFO inside the
    owner's machine. Strictly owner-only: rejects machine keys, non-owners,
    wrong-project callers, and terminal or cancelled attempts.

    The submitted code is never stored in Meadow databases or written to logs.

    Preview: behind the `private-agent-logins` feature flag, off by default (returns
    403 `feature_disabled` while off; never accepts a machine key).

    Scope: `machines` (owned by a person), or a signed-in `member` or higher in
    the dashboard (with `x-meadow-project`).

    Args:
        machine_id (str):
        login_id (str):
        body (SubmitMachineAgentLoginCodeRequest): Request body for `POST
            /v1/machines/{machine_id}/agent-logins/{login_id}/code`.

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
            body=body,
        )
    ).parsed
