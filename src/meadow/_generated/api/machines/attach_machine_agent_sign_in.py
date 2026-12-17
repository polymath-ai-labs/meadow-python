from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.attach_machine_agent_sign_in_request import AttachMachineAgentSignInRequest
from ...models.error import Error
from ...models.machine import Machine
from ...types import Response


def _get_kwargs(
    machine_id: str,
    *,
    body: AttachMachineAgentSignInRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/agent-sign-ins".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Machine:
    if response.status_code == 200:
        response_200 = Machine.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Machine]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AttachMachineAgentSignInRequest,
) -> Response[Error | Machine]:
    """Attach a coding agent sign-in to a running machine

     Writes a stored coding agent sign-in into a `running` machine of the project
    without recreating it. Use this to add another agent (such as `claude-code`,
    `codex` or `antigravity`) to a machine that started with one agent or with none.

    The same ownership and env-conflict rules apply as at machine create:
    `claude-code`, `codex` and `antigravity` sign-ins belong to the person who stored them
    (403 `agent_sign_in_not_yours` for another person or an unowned key), and
    conflicting variables set in the machine's create `env` or `model_access`
    SDK aliases return 400 `parameter_invalid`. Machines created with
    `model_access` accept post-create attach when their injected environment
    variables do not conflict with the agent.

    Returns 409 `conflict` if the machine is not `running`, or if that `agent` is
    already attached and `replace` is not `true`. Attaching a sign-in marks the
    machine as holding Meadow credentials, so snapshots and forks are refused
    afterward.

    For `antigravity`, if `antigravity` was not requested at create time, the
    container's initial environment does not include
    `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1`. Meadow updates the default environment
    on providers that support runtime env updates (Daytona) and adds an export to
    `$HOME/.profile` and `$HOME/.bashrc` when writable; for non-login `exec`
    shells on other providers, pass `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1` in the
    command's `env`.

    Records a `machine.agent_sign_in_attached` audit log entry and updates
    `last_used_at` on the picked sign-in.

    A pick never takes a sign-in that is cooling down after a reported rate limit
    (`POST /v1/machines/{machine_id}/agent-sign-in/rotate`). A named one that is
    cooling, or a pick that finds only cooling sign-ins, returns 429
    `agent_sign_in_cooling` with `details.retry_at`.

    On a `private_owner_only` machine, `claude-code` can take a `pool` of the
    owner's own sign-ins: 2 to 20 `names`, or `all_owned`. Meadow installs one of
    them at a time, so the machine never holds the whole set. Replacing an existing
    owner-only assignment, by a pool or a single sign-in, needs `replace: true` and
    `expected_generation`. A native login of the same agent on the machine returns
    409. Pools, and the owner-only record of a single `claude-code` sign-in on a
    private machine, are behind the `agent-sign-in-pools` feature flag, off by
    default: while it is off, `pool` returns 403 `feature_disabled`. Records a
    `machine.agent_sign_in_switched` audit log entry instead.

    Scope: `machines`, or a signed-in `member` or higher in the dashboard (with
    `x-meadow-project`).

    Args:
        machine_id (str):
        body (AttachMachineAgentSignInRequest): Request body for `POST
            /v1/machines/{machine_id}/agent-sign-ins`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Machine]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AttachMachineAgentSignInRequest,
) -> Error | Machine | None:
    """Attach a coding agent sign-in to a running machine

     Writes a stored coding agent sign-in into a `running` machine of the project
    without recreating it. Use this to add another agent (such as `claude-code`,
    `codex` or `antigravity`) to a machine that started with one agent or with none.

    The same ownership and env-conflict rules apply as at machine create:
    `claude-code`, `codex` and `antigravity` sign-ins belong to the person who stored them
    (403 `agent_sign_in_not_yours` for another person or an unowned key), and
    conflicting variables set in the machine's create `env` or `model_access`
    SDK aliases return 400 `parameter_invalid`. Machines created with
    `model_access` accept post-create attach when their injected environment
    variables do not conflict with the agent.

    Returns 409 `conflict` if the machine is not `running`, or if that `agent` is
    already attached and `replace` is not `true`. Attaching a sign-in marks the
    machine as holding Meadow credentials, so snapshots and forks are refused
    afterward.

    For `antigravity`, if `antigravity` was not requested at create time, the
    container's initial environment does not include
    `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1`. Meadow updates the default environment
    on providers that support runtime env updates (Daytona) and adds an export to
    `$HOME/.profile` and `$HOME/.bashrc` when writable; for non-login `exec`
    shells on other providers, pass `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1` in the
    command's `env`.

    Records a `machine.agent_sign_in_attached` audit log entry and updates
    `last_used_at` on the picked sign-in.

    A pick never takes a sign-in that is cooling down after a reported rate limit
    (`POST /v1/machines/{machine_id}/agent-sign-in/rotate`). A named one that is
    cooling, or a pick that finds only cooling sign-ins, returns 429
    `agent_sign_in_cooling` with `details.retry_at`.

    On a `private_owner_only` machine, `claude-code` can take a `pool` of the
    owner's own sign-ins: 2 to 20 `names`, or `all_owned`. Meadow installs one of
    them at a time, so the machine never holds the whole set. Replacing an existing
    owner-only assignment, by a pool or a single sign-in, needs `replace: true` and
    `expected_generation`. A native login of the same agent on the machine returns
    409. Pools, and the owner-only record of a single `claude-code` sign-in on a
    private machine, are behind the `agent-sign-in-pools` feature flag, off by
    default: while it is off, `pool` returns 403 `feature_disabled`. Records a
    `machine.agent_sign_in_switched` audit log entry instead.

    Scope: `machines`, or a signed-in `member` or higher in the dashboard (with
    `x-meadow-project`).

    Args:
        machine_id (str):
        body (AttachMachineAgentSignInRequest): Request body for `POST
            /v1/machines/{machine_id}/agent-sign-ins`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Machine
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AttachMachineAgentSignInRequest,
) -> Response[Error | Machine]:
    """Attach a coding agent sign-in to a running machine

     Writes a stored coding agent sign-in into a `running` machine of the project
    without recreating it. Use this to add another agent (such as `claude-code`,
    `codex` or `antigravity`) to a machine that started with one agent or with none.

    The same ownership and env-conflict rules apply as at machine create:
    `claude-code`, `codex` and `antigravity` sign-ins belong to the person who stored them
    (403 `agent_sign_in_not_yours` for another person or an unowned key), and
    conflicting variables set in the machine's create `env` or `model_access`
    SDK aliases return 400 `parameter_invalid`. Machines created with
    `model_access` accept post-create attach when their injected environment
    variables do not conflict with the agent.

    Returns 409 `conflict` if the machine is not `running`, or if that `agent` is
    already attached and `replace` is not `true`. Attaching a sign-in marks the
    machine as holding Meadow credentials, so snapshots and forks are refused
    afterward.

    For `antigravity`, if `antigravity` was not requested at create time, the
    container's initial environment does not include
    `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1`. Meadow updates the default environment
    on providers that support runtime env updates (Daytona) and adds an export to
    `$HOME/.profile` and `$HOME/.bashrc` when writable; for non-login `exec`
    shells on other providers, pass `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1` in the
    command's `env`.

    Records a `machine.agent_sign_in_attached` audit log entry and updates
    `last_used_at` on the picked sign-in.

    A pick never takes a sign-in that is cooling down after a reported rate limit
    (`POST /v1/machines/{machine_id}/agent-sign-in/rotate`). A named one that is
    cooling, or a pick that finds only cooling sign-ins, returns 429
    `agent_sign_in_cooling` with `details.retry_at`.

    On a `private_owner_only` machine, `claude-code` can take a `pool` of the
    owner's own sign-ins: 2 to 20 `names`, or `all_owned`. Meadow installs one of
    them at a time, so the machine never holds the whole set. Replacing an existing
    owner-only assignment, by a pool or a single sign-in, needs `replace: true` and
    `expected_generation`. A native login of the same agent on the machine returns
    409. Pools, and the owner-only record of a single `claude-code` sign-in on a
    private machine, are behind the `agent-sign-in-pools` feature flag, off by
    default: while it is off, `pool` returns 403 `feature_disabled`. Records a
    `machine.agent_sign_in_switched` audit log entry instead.

    Scope: `machines`, or a signed-in `member` or higher in the dashboard (with
    `x-meadow-project`).

    Args:
        machine_id (str):
        body (AttachMachineAgentSignInRequest): Request body for `POST
            /v1/machines/{machine_id}/agent-sign-ins`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Machine]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AttachMachineAgentSignInRequest,
) -> Error | Machine | None:
    """Attach a coding agent sign-in to a running machine

     Writes a stored coding agent sign-in into a `running` machine of the project
    without recreating it. Use this to add another agent (such as `claude-code`,
    `codex` or `antigravity`) to a machine that started with one agent or with none.

    The same ownership and env-conflict rules apply as at machine create:
    `claude-code`, `codex` and `antigravity` sign-ins belong to the person who stored them
    (403 `agent_sign_in_not_yours` for another person or an unowned key), and
    conflicting variables set in the machine's create `env` or `model_access`
    SDK aliases return 400 `parameter_invalid`. Machines created with
    `model_access` accept post-create attach when their injected environment
    variables do not conflict with the agent.

    Returns 409 `conflict` if the machine is not `running`, or if that `agent` is
    already attached and `replace` is not `true`. Attaching a sign-in marks the
    machine as holding Meadow credentials, so snapshots and forks are refused
    afterward.

    For `antigravity`, if `antigravity` was not requested at create time, the
    container's initial environment does not include
    `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1`. Meadow updates the default environment
    on providers that support runtime env updates (Daytona) and adds an export to
    `$HOME/.profile` and `$HOME/.bashrc` when writable; for non-login `exec`
    shells on other providers, pass `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1` in the
    command's `env`.

    Records a `machine.agent_sign_in_attached` audit log entry and updates
    `last_used_at` on the picked sign-in.

    A pick never takes a sign-in that is cooling down after a reported rate limit
    (`POST /v1/machines/{machine_id}/agent-sign-in/rotate`). A named one that is
    cooling, or a pick that finds only cooling sign-ins, returns 429
    `agent_sign_in_cooling` with `details.retry_at`.

    On a `private_owner_only` machine, `claude-code` can take a `pool` of the
    owner's own sign-ins: 2 to 20 `names`, or `all_owned`. Meadow installs one of
    them at a time, so the machine never holds the whole set. Replacing an existing
    owner-only assignment, by a pool or a single sign-in, needs `replace: true` and
    `expected_generation`. A native login of the same agent on the machine returns
    409. Pools, and the owner-only record of a single `claude-code` sign-in on a
    private machine, are behind the `agent-sign-in-pools` feature flag, off by
    default: while it is off, `pool` returns 403 `feature_disabled`. Records a
    `machine.agent_sign_in_switched` audit log entry instead.

    Scope: `machines`, or a signed-in `member` or higher in the dashboard (with
    `x-meadow-project`).

    Args:
        machine_id (str):
        body (AttachMachineAgentSignInRequest): Request body for `POST
            /v1/machines/{machine_id}/agent-sign-ins`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Machine
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            body=body,
        )
    ).parsed
