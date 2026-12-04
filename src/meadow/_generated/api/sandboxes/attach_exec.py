from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.attach_exec_mode import AttachExecMode
from ...models.error import Error
from ...models.exec_attach import ExecAttach
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    exec_id: str,
    *,
    mode: AttachExecMode | Unset = AttachExecMode.WRITE,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_mode: str | Unset = UNSET
    if not isinstance(mode, Unset):
        json_mode = mode.value

    params["mode"] = json_mode

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/execs/{exec_id}/attach".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
            exec_id=quote(str(exec_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ExecAttach:
    if response.status_code == 200:
        response_200 = ExecAttach.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | ExecAttach]:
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
    mode: AttachExecMode | Unset = AttachExecMode.WRITE,
) -> Response[Error | ExecAttach]:
    """Get a ticket to attach to an interactive terminal

     Returns a single-use ticket and the WebSocket address to attach to a command
    started with `tty: true`. Open a WebSocket to `websocket_url`, then send
    `ticket` as the first message, a text message, within 5 seconds. The ticket is
    never part of a URL.

    After the ticket, Meadow sends one text message, `{"type":"attached","writer":true}`.
    Then:

    - Meadow sends what the terminal prints as binary messages.
    - A writer sends what is typed as binary messages, at most 64 KiB each.
    - A writer resizes the terminal with a text message
      `{"type":"resize","cols":120,"rows":40}`: `cols` from 1 to 500, `rows` from 1
      to 200, at most 10 a second.
    - A reader (`mode=read`) sends nothing. Any message from a reader closes its
      socket with code 4016 `read_only`.

    When the command exits, Meadow closes the socket with code 1000 and the reason
    `exited:<code>`, such as `exited:0`, or `exited` when the provider did not
    report the code. The exec then reads `exited` with that `exit_code`.

    Limits:

    - The ticket works once. An unused ticket dies after 60 seconds. It is bound
      to the sandbox, the exec and the key that asked for it.
    - One writer per exec, 2 sockets per exec, and 10 sockets in a project. Past
      a limit the socket closes with code 4012 `writer_in_use` or 4005
      `too_many_sockets`. At most 30 tickets a minute per key (429 past that).
    - A session lasts at most 3300 seconds (55 minutes): `expires_at` says when it
      ends, with code 4000 `expired`. Attach again for more.
    - A session with nothing typed and nothing printed for 15 minutes closes with
      code 4003 `idle`. Meadow pings every 30 seconds and closes with 4008
      `no_pong` after 90 seconds without a pong.
    - Output is sent at up to 2 Mbit/s and input taken at up to 256 KiB/s; Meadow
      slows down past that.
    - Meadow closes the socket when the key that asked for the ticket (or a key
      above it) is revoked, expires or is disabled (4002 `access_revoked`), and
      when the sandbox stops, pauses or is deleted (4001 `sandbox_not_running`),
      and when the command is killed (4017 `exec_ended`), each checked every 5
      seconds.

    Closing the socket leaves the command running. Stop it with
    `DELETE /v1/sandboxes/{sandbox_id}/execs/{exec_id}`. Output printed while no
    socket is attached is not kept: Meadow stores nothing typed or printed in a
    terminal. Each session writes the audit log entries `sandbox.exec.attached` and
    `sandbox.exec.detached`.

    The socket is served on the live desktop host (`websocket_url` names it). The
    provider's own address and token never leave Meadow.

    Off by default, behind the `sandbox-pty` feature flag: while it is off this
    returns 403 `feature_disabled`, `tty: true` on a start returns the same 403,
    and an open socket closes with code 4011.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):
        mode (AttachExecMode | Unset):  Default: AttachExecMode.WRITE.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ExecAttach]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        exec_id=exec_id,
        mode=mode,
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
    mode: AttachExecMode | Unset = AttachExecMode.WRITE,
) -> Error | ExecAttach | None:
    """Get a ticket to attach to an interactive terminal

     Returns a single-use ticket and the WebSocket address to attach to a command
    started with `tty: true`. Open a WebSocket to `websocket_url`, then send
    `ticket` as the first message, a text message, within 5 seconds. The ticket is
    never part of a URL.

    After the ticket, Meadow sends one text message, `{"type":"attached","writer":true}`.
    Then:

    - Meadow sends what the terminal prints as binary messages.
    - A writer sends what is typed as binary messages, at most 64 KiB each.
    - A writer resizes the terminal with a text message
      `{"type":"resize","cols":120,"rows":40}`: `cols` from 1 to 500, `rows` from 1
      to 200, at most 10 a second.
    - A reader (`mode=read`) sends nothing. Any message from a reader closes its
      socket with code 4016 `read_only`.

    When the command exits, Meadow closes the socket with code 1000 and the reason
    `exited:<code>`, such as `exited:0`, or `exited` when the provider did not
    report the code. The exec then reads `exited` with that `exit_code`.

    Limits:

    - The ticket works once. An unused ticket dies after 60 seconds. It is bound
      to the sandbox, the exec and the key that asked for it.
    - One writer per exec, 2 sockets per exec, and 10 sockets in a project. Past
      a limit the socket closes with code 4012 `writer_in_use` or 4005
      `too_many_sockets`. At most 30 tickets a minute per key (429 past that).
    - A session lasts at most 3300 seconds (55 minutes): `expires_at` says when it
      ends, with code 4000 `expired`. Attach again for more.
    - A session with nothing typed and nothing printed for 15 minutes closes with
      code 4003 `idle`. Meadow pings every 30 seconds and closes with 4008
      `no_pong` after 90 seconds without a pong.
    - Output is sent at up to 2 Mbit/s and input taken at up to 256 KiB/s; Meadow
      slows down past that.
    - Meadow closes the socket when the key that asked for the ticket (or a key
      above it) is revoked, expires or is disabled (4002 `access_revoked`), and
      when the sandbox stops, pauses or is deleted (4001 `sandbox_not_running`),
      and when the command is killed (4017 `exec_ended`), each checked every 5
      seconds.

    Closing the socket leaves the command running. Stop it with
    `DELETE /v1/sandboxes/{sandbox_id}/execs/{exec_id}`. Output printed while no
    socket is attached is not kept: Meadow stores nothing typed or printed in a
    terminal. Each session writes the audit log entries `sandbox.exec.attached` and
    `sandbox.exec.detached`.

    The socket is served on the live desktop host (`websocket_url` names it). The
    provider's own address and token never leave Meadow.

    Off by default, behind the `sandbox-pty` feature flag: while it is off this
    returns 403 `feature_disabled`, `tty: true` on a start returns the same 403,
    and an open socket closes with code 4011.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):
        mode (AttachExecMode | Unset):  Default: AttachExecMode.WRITE.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ExecAttach
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        exec_id=exec_id,
        client=client,
        mode=mode,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    exec_id: str,
    *,
    client: AuthenticatedClient | Client,
    mode: AttachExecMode | Unset = AttachExecMode.WRITE,
) -> Response[Error | ExecAttach]:
    """Get a ticket to attach to an interactive terminal

     Returns a single-use ticket and the WebSocket address to attach to a command
    started with `tty: true`. Open a WebSocket to `websocket_url`, then send
    `ticket` as the first message, a text message, within 5 seconds. The ticket is
    never part of a URL.

    After the ticket, Meadow sends one text message, `{"type":"attached","writer":true}`.
    Then:

    - Meadow sends what the terminal prints as binary messages.
    - A writer sends what is typed as binary messages, at most 64 KiB each.
    - A writer resizes the terminal with a text message
      `{"type":"resize","cols":120,"rows":40}`: `cols` from 1 to 500, `rows` from 1
      to 200, at most 10 a second.
    - A reader (`mode=read`) sends nothing. Any message from a reader closes its
      socket with code 4016 `read_only`.

    When the command exits, Meadow closes the socket with code 1000 and the reason
    `exited:<code>`, such as `exited:0`, or `exited` when the provider did not
    report the code. The exec then reads `exited` with that `exit_code`.

    Limits:

    - The ticket works once. An unused ticket dies after 60 seconds. It is bound
      to the sandbox, the exec and the key that asked for it.
    - One writer per exec, 2 sockets per exec, and 10 sockets in a project. Past
      a limit the socket closes with code 4012 `writer_in_use` or 4005
      `too_many_sockets`. At most 30 tickets a minute per key (429 past that).
    - A session lasts at most 3300 seconds (55 minutes): `expires_at` says when it
      ends, with code 4000 `expired`. Attach again for more.
    - A session with nothing typed and nothing printed for 15 minutes closes with
      code 4003 `idle`. Meadow pings every 30 seconds and closes with 4008
      `no_pong` after 90 seconds without a pong.
    - Output is sent at up to 2 Mbit/s and input taken at up to 256 KiB/s; Meadow
      slows down past that.
    - Meadow closes the socket when the key that asked for the ticket (or a key
      above it) is revoked, expires or is disabled (4002 `access_revoked`), and
      when the sandbox stops, pauses or is deleted (4001 `sandbox_not_running`),
      and when the command is killed (4017 `exec_ended`), each checked every 5
      seconds.

    Closing the socket leaves the command running. Stop it with
    `DELETE /v1/sandboxes/{sandbox_id}/execs/{exec_id}`. Output printed while no
    socket is attached is not kept: Meadow stores nothing typed or printed in a
    terminal. Each session writes the audit log entries `sandbox.exec.attached` and
    `sandbox.exec.detached`.

    The socket is served on the live desktop host (`websocket_url` names it). The
    provider's own address and token never leave Meadow.

    Off by default, behind the `sandbox-pty` feature flag: while it is off this
    returns 403 `feature_disabled`, `tty: true` on a start returns the same 403,
    and an open socket closes with code 4011.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):
        mode (AttachExecMode | Unset):  Default: AttachExecMode.WRITE.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ExecAttach]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        exec_id=exec_id,
        mode=mode,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    exec_id: str,
    *,
    client: AuthenticatedClient | Client,
    mode: AttachExecMode | Unset = AttachExecMode.WRITE,
) -> Error | ExecAttach | None:
    """Get a ticket to attach to an interactive terminal

     Returns a single-use ticket and the WebSocket address to attach to a command
    started with `tty: true`. Open a WebSocket to `websocket_url`, then send
    `ticket` as the first message, a text message, within 5 seconds. The ticket is
    never part of a URL.

    After the ticket, Meadow sends one text message, `{"type":"attached","writer":true}`.
    Then:

    - Meadow sends what the terminal prints as binary messages.
    - A writer sends what is typed as binary messages, at most 64 KiB each.
    - A writer resizes the terminal with a text message
      `{"type":"resize","cols":120,"rows":40}`: `cols` from 1 to 500, `rows` from 1
      to 200, at most 10 a second.
    - A reader (`mode=read`) sends nothing. Any message from a reader closes its
      socket with code 4016 `read_only`.

    When the command exits, Meadow closes the socket with code 1000 and the reason
    `exited:<code>`, such as `exited:0`, or `exited` when the provider did not
    report the code. The exec then reads `exited` with that `exit_code`.

    Limits:

    - The ticket works once. An unused ticket dies after 60 seconds. It is bound
      to the sandbox, the exec and the key that asked for it.
    - One writer per exec, 2 sockets per exec, and 10 sockets in a project. Past
      a limit the socket closes with code 4012 `writer_in_use` or 4005
      `too_many_sockets`. At most 30 tickets a minute per key (429 past that).
    - A session lasts at most 3300 seconds (55 minutes): `expires_at` says when it
      ends, with code 4000 `expired`. Attach again for more.
    - A session with nothing typed and nothing printed for 15 minutes closes with
      code 4003 `idle`. Meadow pings every 30 seconds and closes with 4008
      `no_pong` after 90 seconds without a pong.
    - Output is sent at up to 2 Mbit/s and input taken at up to 256 KiB/s; Meadow
      slows down past that.
    - Meadow closes the socket when the key that asked for the ticket (or a key
      above it) is revoked, expires or is disabled (4002 `access_revoked`), and
      when the sandbox stops, pauses or is deleted (4001 `sandbox_not_running`),
      and when the command is killed (4017 `exec_ended`), each checked every 5
      seconds.

    Closing the socket leaves the command running. Stop it with
    `DELETE /v1/sandboxes/{sandbox_id}/execs/{exec_id}`. Output printed while no
    socket is attached is not kept: Meadow stores nothing typed or printed in a
    terminal. Each session writes the audit log entries `sandbox.exec.attached` and
    `sandbox.exec.detached`.

    The socket is served on the live desktop host (`websocket_url` names it). The
    provider's own address and token never leave Meadow.

    Off by default, behind the `sandbox-pty` feature flag: while it is off this
    returns 403 `feature_disabled`, `tty: true` on a start returns the same 403,
    and an open socket closes with code 4011.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):
        mode (AttachExecMode | Unset):  Default: AttachExecMode.WRITE.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ExecAttach
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            exec_id=exec_id,
            client=client,
            mode=mode,
        )
    ).parsed
