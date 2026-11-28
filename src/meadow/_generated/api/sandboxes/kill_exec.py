from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.exec_ import Exec
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    exec_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/sandboxes/{sandbox_id}/execs/{exec_id}".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
            exec_id=quote(str(exec_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Exec:
    if response.status_code == 200:
        response_200 = Exec.from_dict(response.json())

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Exec]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sandbox_id: str,
    exec_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Exec]:
    """Kill a background command

     Ends a background command and the processes it left running, and returns its
    final state. Safe to call twice, and safe on a command that has already ended:
    the call then returns that command's final state unchanged and still ends what
    it left running.

    What is ended: every process that carries the command's environment variable
    `MEADOW_EXEC_ID`, which children inherit, and, while one of those is still in
    the command's session, every other process in that session. A child in the
    command's process group, one that started its own session with `setsid`, and
    one that cleared its environment but stayed in the session are all ended. A
    process that cleared its environment and also left the session cannot be told
    apart from others and is not ended. TERM is sent first, KILL after 2 seconds.

    The returned `stdout` and `stderr` are empty and the offsets are 0. Read the
    output with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}`.

    If Meadow cannot confirm that the command ended, the call returns 502. Call it
    again.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Exec]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        exec_id=exec_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    exec_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | Exec | None:
    """Kill a background command

     Ends a background command and the processes it left running, and returns its
    final state. Safe to call twice, and safe on a command that has already ended:
    the call then returns that command's final state unchanged and still ends what
    it left running.

    What is ended: every process that carries the command's environment variable
    `MEADOW_EXEC_ID`, which children inherit, and, while one of those is still in
    the command's session, every other process in that session. A child in the
    command's process group, one that started its own session with `setsid`, and
    one that cleared its environment but stayed in the session are all ended. A
    process that cleared its environment and also left the session cannot be told
    apart from others and is not ended. TERM is sent first, KILL after 2 seconds.

    The returned `stdout` and `stderr` are empty and the offsets are 0. Read the
    output with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}`.

    If Meadow cannot confirm that the command ended, the call returns 502. Call it
    again.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Exec
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        exec_id=exec_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    exec_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Exec]:
    """Kill a background command

     Ends a background command and the processes it left running, and returns its
    final state. Safe to call twice, and safe on a command that has already ended:
    the call then returns that command's final state unchanged and still ends what
    it left running.

    What is ended: every process that carries the command's environment variable
    `MEADOW_EXEC_ID`, which children inherit, and, while one of those is still in
    the command's session, every other process in that session. A child in the
    command's process group, one that started its own session with `setsid`, and
    one that cleared its environment but stayed in the session are all ended. A
    process that cleared its environment and also left the session cannot be told
    apart from others and is not ended. TERM is sent first, KILL after 2 seconds.

    The returned `stdout` and `stderr` are empty and the offsets are 0. Read the
    output with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}`.

    If Meadow cannot confirm that the command ended, the call returns 502. Call it
    again.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Exec]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        exec_id=exec_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    exec_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | Exec | None:
    """Kill a background command

     Ends a background command and the processes it left running, and returns its
    final state. Safe to call twice, and safe on a command that has already ended:
    the call then returns that command's final state unchanged and still ends what
    it left running.

    What is ended: every process that carries the command's environment variable
    `MEADOW_EXEC_ID`, which children inherit, and, while one of those is still in
    the command's session, every other process in that session. A child in the
    command's process group, one that started its own session with `setsid`, and
    one that cleared its environment but stayed in the session are all ended. A
    process that cleared its environment and also left the session cannot be told
    apart from others and is not ended. TERM is sent first, KILL after 2 seconds.

    The returned `stdout` and `stderr` are empty and the offsets are 0. Read the
    output with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}`.

    If Meadow cannot confirm that the command ended, the call returns 502. Call it
    again.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Exec
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            exec_id=exec_id,
            client=client,
        )
    ).parsed
