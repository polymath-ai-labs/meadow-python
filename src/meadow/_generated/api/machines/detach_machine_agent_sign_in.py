from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agent import Agent
from ...models.error import Error
from ...models.machine import Machine
from ...types import Response


def _get_kwargs(
    machine_id: str,
    agent: Agent,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/machines/{machine_id}/agent-sign-ins/{agent}".format(
            machine_id=quote(str(machine_id), safe=""),
            agent=quote(str(agent), safe=""),
        ),
    }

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
    agent: Agent,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Machine]:
    """Detach a coding agent sign-in from a running machine

     You must own the running machine and the attached sign-in. Finish or
    interrupt active turns first. The machine needs Python 3. Meadow checks
    the installed credential against the revision it wrote. For Claude Code
    it removes only `CLAUDE_CODE_OAUTH_TOKEN` from `~/.claude/settings.json`.

    An invalid agent returns 400. A missing attachment returns 404. Meadow
    returns 409 if the machine is stopped, the agent is busy, or Meadow
    cannot confirm the agent is idle or verify the file.

    Guest removal can finish before the database update. Retry an interrupted
    removal to confirm absence and finish the update. Pending removal blocks
    turns and replacement for that agent. Meadow records the attachment change
    and the `machine.agent_sign_in_detached` audit entry together.

    Restart running agents. Removal keeps your stored sign-in and cannot
    invalidate copies or revoke access at the provider. Snapshots, forks
    and persistent Mac copies stay blocked.

    Scope: `machines`, or a signed-in `member` or higher in the dashboard (with
    `x-meadow-project`).

    Args:
        machine_id (str):
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Machine]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        agent=agent,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    agent: Agent,
    *,
    client: AuthenticatedClient | Client,
) -> Error | Machine | None:
    """Detach a coding agent sign-in from a running machine

     You must own the running machine and the attached sign-in. Finish or
    interrupt active turns first. The machine needs Python 3. Meadow checks
    the installed credential against the revision it wrote. For Claude Code
    it removes only `CLAUDE_CODE_OAUTH_TOKEN` from `~/.claude/settings.json`.

    An invalid agent returns 400. A missing attachment returns 404. Meadow
    returns 409 if the machine is stopped, the agent is busy, or Meadow
    cannot confirm the agent is idle or verify the file.

    Guest removal can finish before the database update. Retry an interrupted
    removal to confirm absence and finish the update. Pending removal blocks
    turns and replacement for that agent. Meadow records the attachment change
    and the `machine.agent_sign_in_detached` audit entry together.

    Restart running agents. Removal keeps your stored sign-in and cannot
    invalidate copies or revoke access at the provider. Snapshots, forks
    and persistent Mac copies stay blocked.

    Scope: `machines`, or a signed-in `member` or higher in the dashboard (with
    `x-meadow-project`).

    Args:
        machine_id (str):
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Machine
    """

    return sync_detailed(
        machine_id=machine_id,
        agent=agent,
        client=client,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    agent: Agent,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Machine]:
    """Detach a coding agent sign-in from a running machine

     You must own the running machine and the attached sign-in. Finish or
    interrupt active turns first. The machine needs Python 3. Meadow checks
    the installed credential against the revision it wrote. For Claude Code
    it removes only `CLAUDE_CODE_OAUTH_TOKEN` from `~/.claude/settings.json`.

    An invalid agent returns 400. A missing attachment returns 404. Meadow
    returns 409 if the machine is stopped, the agent is busy, or Meadow
    cannot confirm the agent is idle or verify the file.

    Guest removal can finish before the database update. Retry an interrupted
    removal to confirm absence and finish the update. Pending removal blocks
    turns and replacement for that agent. Meadow records the attachment change
    and the `machine.agent_sign_in_detached` audit entry together.

    Restart running agents. Removal keeps your stored sign-in and cannot
    invalidate copies or revoke access at the provider. Snapshots, forks
    and persistent Mac copies stay blocked.

    Scope: `machines`, or a signed-in `member` or higher in the dashboard (with
    `x-meadow-project`).

    Args:
        machine_id (str):
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Machine]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        agent=agent,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    agent: Agent,
    *,
    client: AuthenticatedClient | Client,
) -> Error | Machine | None:
    """Detach a coding agent sign-in from a running machine

     You must own the running machine and the attached sign-in. Finish or
    interrupt active turns first. The machine needs Python 3. Meadow checks
    the installed credential against the revision it wrote. For Claude Code
    it removes only `CLAUDE_CODE_OAUTH_TOKEN` from `~/.claude/settings.json`.

    An invalid agent returns 400. A missing attachment returns 404. Meadow
    returns 409 if the machine is stopped, the agent is busy, or Meadow
    cannot confirm the agent is idle or verify the file.

    Guest removal can finish before the database update. Retry an interrupted
    removal to confirm absence and finish the update. Pending removal blocks
    turns and replacement for that agent. Meadow records the attachment change
    and the `machine.agent_sign_in_detached` audit entry together.

    Restart running agents. Removal keeps your stored sign-in and cannot
    invalidate copies or revoke access at the provider. Snapshots, forks
    and persistent Mac copies stay blocked.

    Scope: `machines`, or a signed-in `member` or higher in the dashboard (with
    `x-meadow-project`).

    Args:
        machine_id (str):
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Machine
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            agent=agent,
            client=client,
        )
    ).parsed
