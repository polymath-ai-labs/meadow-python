from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.exec_ import Exec
from ...models.exec_request import ExecRequest
from ...models.exec_result import ExecResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    body: ExecRequest,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/exec".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Exec | ExecResult:
    if response.status_code == 200:
        response_200 = ExecResult.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = Exec.from_dict(response.json())

        return response_202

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

    if response.status_code == 507:
        response_507 = Error.from_dict(response.json())

        return response_507

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | Exec | ExecResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ExecRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Exec | ExecResult]:
    """ Run a command

     Runs a command in a running sandbox. There are three modes. Pick by how long the
    command runs and whether you need its output live.

    | Mode | Request | Response | Use for |
    | --- | --- | --- | --- |
    | Foreground | default | 200 JSON when the command exits | Short commands. |
    | Stream | `stream: true` | 200 `text/event-stream` | Watching output as it is written. |
    | Background | `background: true` | 202 with an exec `id` | Anything long, such as an agent run. |

    A command that exits with a code other than 0 is still a 200. Read `exit_code`.

    **Foreground.** The response holds `exit_code`, `stdout`, and `stderr`. The
    command is killed after `timeout_seconds` (default 600), and the response then
    has `timed_out: true`. Each of `stdout` and `stderr` is cut at 4 MiB: the call
    still returns 200, with `stdout_truncated` or `stderr_truncated` set and the
    response headers `X-Meadow-Stdout-Truncated: true` or
    `X-Meadow-Stderr-Truncated: true`. Write large output to a file and download it.

    **Stream.** The response is server-sent events. The same 600 second default
    timeout applies. When the command writes nothing for 15 seconds, the stream
    carries the comment line `: keepalive`, so a client can set a read timeout
    that tells a quiet command from a dead connection. Skip lines that start
    with `:`.

    A foreground command keeps running when the client disconnects, until it exits
    or reaches `timeout_seconds`. A streamed command on a provider whose stream
    Meadow reads by polling (Daytona, E2B, Blaxel, Vercel, InstaBox, Boat and
    Prime Intellect) is killed when its stream ends early: the client disconnects,
    or Meadow restarts. Neither has an exec `id`, so it cannot be read again or
    killed, and sending the call again runs the command a second time. Run a
    command you may need to stop with `background: true`.

    With the `exec-detach-on-disconnect` flag on for the project, a streamed
    command runs as a background command and the stream follows it. The response
    has the header `X-Meadow-Exec-Id`, and the first event is `exec`, before any
    output. When the stream ends early the command keeps running: read the rest
    with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}` from the offsets of the
    output you already have, and stop it with `DELETE`. A running command keeps
    the sandbox from going idle until it ends. A disconnect no longer cancels the
    command: to cancel it, call `DELETE`. A stream cut by a Meadow restart ends with
    an `error` event whose `error.exec_id` names the exec. A command with
    `provider_secrets` streams as before.

    | Event | `data` | When |
    | --- | --- | --- |
    | `exec` | `{"exec_id": "exec_..."}` | Once, first, with `exec-detach-on-disconnect` on. |
    | `stdout` | A JSON string with a chunk of output | Zero or more times. |
    | `stderr` | A JSON string with a chunk of output | Zero or more times. |
    | `exit` | `{"exit_code": 2}`, plus `"timed_out": true` when the command was killed at its timeout |
    Once, last. |
    | `error` | An `Error` object | Once, in place of `exit`, if the stream breaks. |

    Decode each `stdout` and `stderr` `data` value as JSON to get the text. A chunk
    is not always one line. A stream of a command that printed three lines,
    wrote one line to stderr and exited with code 2:

    ```text
    event: stdout
    data: "line 1\\n"

    event: stdout
    data: "line 2\\n"

    event: stdout
    data: "line 3\\n"

    event: stderr
    data: "warn\\n"

    event: exit
    data: {"exit_code":2}
    ```

    A stream that ends with neither `exit` nor `error` was cut. Treat the outcome as
    unknown.

    **Background.** The call returns at once. The command keeps running in the
    sandbox whether or not you stay connected, so a dropped connection loses
    nothing. Read it with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}`, send it
    input with the stdin call, and stop it with `DELETE`. A background command has
    no default timeout: it runs until it exits, is killed, or the sandbox ends. Give
    it a `timeout_seconds`, because a running background command also keeps the
    sandbox from going idle. Send `Idempotency-Key` on every background start you
    may retry. Without it each start runs the command again.

    **Rules.**

    - A string `command` runs through `sh -c`. An array runs as given, with no shell.
    - To detect a timeout read `timed_out` (or the status `timed_out`), never the
      exit code. The code differs by provider: 143 was seen on Daytona and 124 on
      Modal.
    - A command that exits by itself leaves the processes it started in the
      background running, in every mode and on both providers. They run until they
      exit, the sandbox ends, or you `DELETE` that background command. A timeout
      ends the command's whole process group. A `DELETE` also ends what the command
      left, as `DELETE /v1/sandboxes/{sandbox_id}/execs/{exec_id}` describes. The
      command and its children get the environment variable `MEADOW_EXEC_ID`. For a
      background command it is the exec id. A foreground or streamed command has no
      exec id, so it gets an id that starts with `fg_` and that no other running
      command in the sandbox has. On Modal, foreground and streamed commands do not
      get `MEADOW_EXEC_ID`.
    - A command is finished when the command itself exits, also when a process it
      left behind still holds its `stdout` or `stderr` open. Meadow waits up to
      about one second for that output and then stops recording. What such a
      process writes later is discarded: its writes succeed, and nothing is added
      to `stdout` or `stderr`. Redirect the output of a process you leave running
      to a file.
    - On Modal, foreground and stream commands need `sh` in the image, also when
      `command` is an array.
    - Background commands keep their state in `/tmp/.meadow-exec` inside the
      sandbox. Leave that directory alone. If another user in the sandbox creates
      that path first, background starts return 400 and name the directory.
    - On Modal, a command that cannot be started, for example because `cwd` does not
      exist, returns exit code 128 with the reason on stderr.
    - On Modal, ending the whole process group at a timeout needs `mkdir`, `mkfifo`,
      a writable `/tmp` and one of `setsid`, `python3`, or `perl` in the image.
      Without them a timeout ends only the first process.
    - With `user` set, do not use the names `_mr`, `_mu_name`, or `_mu_mode` in `env`.
    - Unknown fields return 400, and so does a known field set to `null`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/exec" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"command":["python3","-c","print(6*7)"],"timeout_seconds":30}'
    ```

    Args:
        sandbox_id (str):
        idempotency_key (str | Unset):
        body (ExecRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Exec | ExecResult]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ExecRequest,
    idempotency_key: str | Unset = UNSET,
) -> Error | Exec | ExecResult | None:
    """ Run a command

     Runs a command in a running sandbox. There are three modes. Pick by how long the
    command runs and whether you need its output live.

    | Mode | Request | Response | Use for |
    | --- | --- | --- | --- |
    | Foreground | default | 200 JSON when the command exits | Short commands. |
    | Stream | `stream: true` | 200 `text/event-stream` | Watching output as it is written. |
    | Background | `background: true` | 202 with an exec `id` | Anything long, such as an agent run. |

    A command that exits with a code other than 0 is still a 200. Read `exit_code`.

    **Foreground.** The response holds `exit_code`, `stdout`, and `stderr`. The
    command is killed after `timeout_seconds` (default 600), and the response then
    has `timed_out: true`. Each of `stdout` and `stderr` is cut at 4 MiB: the call
    still returns 200, with `stdout_truncated` or `stderr_truncated` set and the
    response headers `X-Meadow-Stdout-Truncated: true` or
    `X-Meadow-Stderr-Truncated: true`. Write large output to a file and download it.

    **Stream.** The response is server-sent events. The same 600 second default
    timeout applies. When the command writes nothing for 15 seconds, the stream
    carries the comment line `: keepalive`, so a client can set a read timeout
    that tells a quiet command from a dead connection. Skip lines that start
    with `:`.

    A foreground command keeps running when the client disconnects, until it exits
    or reaches `timeout_seconds`. A streamed command on a provider whose stream
    Meadow reads by polling (Daytona, E2B, Blaxel, Vercel, InstaBox, Boat and
    Prime Intellect) is killed when its stream ends early: the client disconnects,
    or Meadow restarts. Neither has an exec `id`, so it cannot be read again or
    killed, and sending the call again runs the command a second time. Run a
    command you may need to stop with `background: true`.

    With the `exec-detach-on-disconnect` flag on for the project, a streamed
    command runs as a background command and the stream follows it. The response
    has the header `X-Meadow-Exec-Id`, and the first event is `exec`, before any
    output. When the stream ends early the command keeps running: read the rest
    with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}` from the offsets of the
    output you already have, and stop it with `DELETE`. A running command keeps
    the sandbox from going idle until it ends. A disconnect no longer cancels the
    command: to cancel it, call `DELETE`. A stream cut by a Meadow restart ends with
    an `error` event whose `error.exec_id` names the exec. A command with
    `provider_secrets` streams as before.

    | Event | `data` | When |
    | --- | --- | --- |
    | `exec` | `{"exec_id": "exec_..."}` | Once, first, with `exec-detach-on-disconnect` on. |
    | `stdout` | A JSON string with a chunk of output | Zero or more times. |
    | `stderr` | A JSON string with a chunk of output | Zero or more times. |
    | `exit` | `{"exit_code": 2}`, plus `"timed_out": true` when the command was killed at its timeout |
    Once, last. |
    | `error` | An `Error` object | Once, in place of `exit`, if the stream breaks. |

    Decode each `stdout` and `stderr` `data` value as JSON to get the text. A chunk
    is not always one line. A stream of a command that printed three lines,
    wrote one line to stderr and exited with code 2:

    ```text
    event: stdout
    data: "line 1\\n"

    event: stdout
    data: "line 2\\n"

    event: stdout
    data: "line 3\\n"

    event: stderr
    data: "warn\\n"

    event: exit
    data: {"exit_code":2}
    ```

    A stream that ends with neither `exit` nor `error` was cut. Treat the outcome as
    unknown.

    **Background.** The call returns at once. The command keeps running in the
    sandbox whether or not you stay connected, so a dropped connection loses
    nothing. Read it with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}`, send it
    input with the stdin call, and stop it with `DELETE`. A background command has
    no default timeout: it runs until it exits, is killed, or the sandbox ends. Give
    it a `timeout_seconds`, because a running background command also keeps the
    sandbox from going idle. Send `Idempotency-Key` on every background start you
    may retry. Without it each start runs the command again.

    **Rules.**

    - A string `command` runs through `sh -c`. An array runs as given, with no shell.
    - To detect a timeout read `timed_out` (or the status `timed_out`), never the
      exit code. The code differs by provider: 143 was seen on Daytona and 124 on
      Modal.
    - A command that exits by itself leaves the processes it started in the
      background running, in every mode and on both providers. They run until they
      exit, the sandbox ends, or you `DELETE` that background command. A timeout
      ends the command's whole process group. A `DELETE` also ends what the command
      left, as `DELETE /v1/sandboxes/{sandbox_id}/execs/{exec_id}` describes. The
      command and its children get the environment variable `MEADOW_EXEC_ID`. For a
      background command it is the exec id. A foreground or streamed command has no
      exec id, so it gets an id that starts with `fg_` and that no other running
      command in the sandbox has. On Modal, foreground and streamed commands do not
      get `MEADOW_EXEC_ID`.
    - A command is finished when the command itself exits, also when a process it
      left behind still holds its `stdout` or `stderr` open. Meadow waits up to
      about one second for that output and then stops recording. What such a
      process writes later is discarded: its writes succeed, and nothing is added
      to `stdout` or `stderr`. Redirect the output of a process you leave running
      to a file.
    - On Modal, foreground and stream commands need `sh` in the image, also when
      `command` is an array.
    - Background commands keep their state in `/tmp/.meadow-exec` inside the
      sandbox. Leave that directory alone. If another user in the sandbox creates
      that path first, background starts return 400 and name the directory.
    - On Modal, a command that cannot be started, for example because `cwd` does not
      exist, returns exit code 128 with the reason on stderr.
    - On Modal, ending the whole process group at a timeout needs `mkdir`, `mkfifo`,
      a writable `/tmp` and one of `setsid`, `python3`, or `perl` in the image.
      Without them a timeout ends only the first process.
    - With `user` set, do not use the names `_mr`, `_mu_name`, or `_mu_mode` in `env`.
    - Unknown fields return 400, and so does a known field set to `null`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/exec" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"command":["python3","-c","print(6*7)"],"timeout_seconds":30}'
    ```

    Args:
        sandbox_id (str):
        idempotency_key (str | Unset):
        body (ExecRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Exec | ExecResult
     """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ExecRequest,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Exec | ExecResult]:
    """ Run a command

     Runs a command in a running sandbox. There are three modes. Pick by how long the
    command runs and whether you need its output live.

    | Mode | Request | Response | Use for |
    | --- | --- | --- | --- |
    | Foreground | default | 200 JSON when the command exits | Short commands. |
    | Stream | `stream: true` | 200 `text/event-stream` | Watching output as it is written. |
    | Background | `background: true` | 202 with an exec `id` | Anything long, such as an agent run. |

    A command that exits with a code other than 0 is still a 200. Read `exit_code`.

    **Foreground.** The response holds `exit_code`, `stdout`, and `stderr`. The
    command is killed after `timeout_seconds` (default 600), and the response then
    has `timed_out: true`. Each of `stdout` and `stderr` is cut at 4 MiB: the call
    still returns 200, with `stdout_truncated` or `stderr_truncated` set and the
    response headers `X-Meadow-Stdout-Truncated: true` or
    `X-Meadow-Stderr-Truncated: true`. Write large output to a file and download it.

    **Stream.** The response is server-sent events. The same 600 second default
    timeout applies. When the command writes nothing for 15 seconds, the stream
    carries the comment line `: keepalive`, so a client can set a read timeout
    that tells a quiet command from a dead connection. Skip lines that start
    with `:`.

    A foreground command keeps running when the client disconnects, until it exits
    or reaches `timeout_seconds`. A streamed command on a provider whose stream
    Meadow reads by polling (Daytona, E2B, Blaxel, Vercel, InstaBox, Boat and
    Prime Intellect) is killed when its stream ends early: the client disconnects,
    or Meadow restarts. Neither has an exec `id`, so it cannot be read again or
    killed, and sending the call again runs the command a second time. Run a
    command you may need to stop with `background: true`.

    With the `exec-detach-on-disconnect` flag on for the project, a streamed
    command runs as a background command and the stream follows it. The response
    has the header `X-Meadow-Exec-Id`, and the first event is `exec`, before any
    output. When the stream ends early the command keeps running: read the rest
    with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}` from the offsets of the
    output you already have, and stop it with `DELETE`. A running command keeps
    the sandbox from going idle until it ends. A disconnect no longer cancels the
    command: to cancel it, call `DELETE`. A stream cut by a Meadow restart ends with
    an `error` event whose `error.exec_id` names the exec. A command with
    `provider_secrets` streams as before.

    | Event | `data` | When |
    | --- | --- | --- |
    | `exec` | `{"exec_id": "exec_..."}` | Once, first, with `exec-detach-on-disconnect` on. |
    | `stdout` | A JSON string with a chunk of output | Zero or more times. |
    | `stderr` | A JSON string with a chunk of output | Zero or more times. |
    | `exit` | `{"exit_code": 2}`, plus `"timed_out": true` when the command was killed at its timeout |
    Once, last. |
    | `error` | An `Error` object | Once, in place of `exit`, if the stream breaks. |

    Decode each `stdout` and `stderr` `data` value as JSON to get the text. A chunk
    is not always one line. A stream of a command that printed three lines,
    wrote one line to stderr and exited with code 2:

    ```text
    event: stdout
    data: "line 1\\n"

    event: stdout
    data: "line 2\\n"

    event: stdout
    data: "line 3\\n"

    event: stderr
    data: "warn\\n"

    event: exit
    data: {"exit_code":2}
    ```

    A stream that ends with neither `exit` nor `error` was cut. Treat the outcome as
    unknown.

    **Background.** The call returns at once. The command keeps running in the
    sandbox whether or not you stay connected, so a dropped connection loses
    nothing. Read it with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}`, send it
    input with the stdin call, and stop it with `DELETE`. A background command has
    no default timeout: it runs until it exits, is killed, or the sandbox ends. Give
    it a `timeout_seconds`, because a running background command also keeps the
    sandbox from going idle. Send `Idempotency-Key` on every background start you
    may retry. Without it each start runs the command again.

    **Rules.**

    - A string `command` runs through `sh -c`. An array runs as given, with no shell.
    - To detect a timeout read `timed_out` (or the status `timed_out`), never the
      exit code. The code differs by provider: 143 was seen on Daytona and 124 on
      Modal.
    - A command that exits by itself leaves the processes it started in the
      background running, in every mode and on both providers. They run until they
      exit, the sandbox ends, or you `DELETE` that background command. A timeout
      ends the command's whole process group. A `DELETE` also ends what the command
      left, as `DELETE /v1/sandboxes/{sandbox_id}/execs/{exec_id}` describes. The
      command and its children get the environment variable `MEADOW_EXEC_ID`. For a
      background command it is the exec id. A foreground or streamed command has no
      exec id, so it gets an id that starts with `fg_` and that no other running
      command in the sandbox has. On Modal, foreground and streamed commands do not
      get `MEADOW_EXEC_ID`.
    - A command is finished when the command itself exits, also when a process it
      left behind still holds its `stdout` or `stderr` open. Meadow waits up to
      about one second for that output and then stops recording. What such a
      process writes later is discarded: its writes succeed, and nothing is added
      to `stdout` or `stderr`. Redirect the output of a process you leave running
      to a file.
    - On Modal, foreground and stream commands need `sh` in the image, also when
      `command` is an array.
    - Background commands keep their state in `/tmp/.meadow-exec` inside the
      sandbox. Leave that directory alone. If another user in the sandbox creates
      that path first, background starts return 400 and name the directory.
    - On Modal, a command that cannot be started, for example because `cwd` does not
      exist, returns exit code 128 with the reason on stderr.
    - On Modal, ending the whole process group at a timeout needs `mkdir`, `mkfifo`,
      a writable `/tmp` and one of `setsid`, `python3`, or `perl` in the image.
      Without them a timeout ends only the first process.
    - With `user` set, do not use the names `_mr`, `_mu_name`, or `_mu_mode` in `env`.
    - Unknown fields return 400, and so does a known field set to `null`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/exec" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"command":["python3","-c","print(6*7)"],"timeout_seconds":30}'
    ```

    Args:
        sandbox_id (str):
        idempotency_key (str | Unset):
        body (ExecRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Exec | ExecResult]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ExecRequest,
    idempotency_key: str | Unset = UNSET,
) -> Error | Exec | ExecResult | None:
    """ Run a command

     Runs a command in a running sandbox. There are three modes. Pick by how long the
    command runs and whether you need its output live.

    | Mode | Request | Response | Use for |
    | --- | --- | --- | --- |
    | Foreground | default | 200 JSON when the command exits | Short commands. |
    | Stream | `stream: true` | 200 `text/event-stream` | Watching output as it is written. |
    | Background | `background: true` | 202 with an exec `id` | Anything long, such as an agent run. |

    A command that exits with a code other than 0 is still a 200. Read `exit_code`.

    **Foreground.** The response holds `exit_code`, `stdout`, and `stderr`. The
    command is killed after `timeout_seconds` (default 600), and the response then
    has `timed_out: true`. Each of `stdout` and `stderr` is cut at 4 MiB: the call
    still returns 200, with `stdout_truncated` or `stderr_truncated` set and the
    response headers `X-Meadow-Stdout-Truncated: true` or
    `X-Meadow-Stderr-Truncated: true`. Write large output to a file and download it.

    **Stream.** The response is server-sent events. The same 600 second default
    timeout applies. When the command writes nothing for 15 seconds, the stream
    carries the comment line `: keepalive`, so a client can set a read timeout
    that tells a quiet command from a dead connection. Skip lines that start
    with `:`.

    A foreground command keeps running when the client disconnects, until it exits
    or reaches `timeout_seconds`. A streamed command on a provider whose stream
    Meadow reads by polling (Daytona, E2B, Blaxel, Vercel, InstaBox, Boat and
    Prime Intellect) is killed when its stream ends early: the client disconnects,
    or Meadow restarts. Neither has an exec `id`, so it cannot be read again or
    killed, and sending the call again runs the command a second time. Run a
    command you may need to stop with `background: true`.

    With the `exec-detach-on-disconnect` flag on for the project, a streamed
    command runs as a background command and the stream follows it. The response
    has the header `X-Meadow-Exec-Id`, and the first event is `exec`, before any
    output. When the stream ends early the command keeps running: read the rest
    with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}` from the offsets of the
    output you already have, and stop it with `DELETE`. A running command keeps
    the sandbox from going idle until it ends. A disconnect no longer cancels the
    command: to cancel it, call `DELETE`. A stream cut by a Meadow restart ends with
    an `error` event whose `error.exec_id` names the exec. A command with
    `provider_secrets` streams as before.

    | Event | `data` | When |
    | --- | --- | --- |
    | `exec` | `{"exec_id": "exec_..."}` | Once, first, with `exec-detach-on-disconnect` on. |
    | `stdout` | A JSON string with a chunk of output | Zero or more times. |
    | `stderr` | A JSON string with a chunk of output | Zero or more times. |
    | `exit` | `{"exit_code": 2}`, plus `"timed_out": true` when the command was killed at its timeout |
    Once, last. |
    | `error` | An `Error` object | Once, in place of `exit`, if the stream breaks. |

    Decode each `stdout` and `stderr` `data` value as JSON to get the text. A chunk
    is not always one line. A stream of a command that printed three lines,
    wrote one line to stderr and exited with code 2:

    ```text
    event: stdout
    data: "line 1\\n"

    event: stdout
    data: "line 2\\n"

    event: stdout
    data: "line 3\\n"

    event: stderr
    data: "warn\\n"

    event: exit
    data: {"exit_code":2}
    ```

    A stream that ends with neither `exit` nor `error` was cut. Treat the outcome as
    unknown.

    **Background.** The call returns at once. The command keeps running in the
    sandbox whether or not you stay connected, so a dropped connection loses
    nothing. Read it with `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}`, send it
    input with the stdin call, and stop it with `DELETE`. A background command has
    no default timeout: it runs until it exits, is killed, or the sandbox ends. Give
    it a `timeout_seconds`, because a running background command also keeps the
    sandbox from going idle. Send `Idempotency-Key` on every background start you
    may retry. Without it each start runs the command again.

    **Rules.**

    - A string `command` runs through `sh -c`. An array runs as given, with no shell.
    - To detect a timeout read `timed_out` (or the status `timed_out`), never the
      exit code. The code differs by provider: 143 was seen on Daytona and 124 on
      Modal.
    - A command that exits by itself leaves the processes it started in the
      background running, in every mode and on both providers. They run until they
      exit, the sandbox ends, or you `DELETE` that background command. A timeout
      ends the command's whole process group. A `DELETE` also ends what the command
      left, as `DELETE /v1/sandboxes/{sandbox_id}/execs/{exec_id}` describes. The
      command and its children get the environment variable `MEADOW_EXEC_ID`. For a
      background command it is the exec id. A foreground or streamed command has no
      exec id, so it gets an id that starts with `fg_` and that no other running
      command in the sandbox has. On Modal, foreground and streamed commands do not
      get `MEADOW_EXEC_ID`.
    - A command is finished when the command itself exits, also when a process it
      left behind still holds its `stdout` or `stderr` open. Meadow waits up to
      about one second for that output and then stops recording. What such a
      process writes later is discarded: its writes succeed, and nothing is added
      to `stdout` or `stderr`. Redirect the output of a process you leave running
      to a file.
    - On Modal, foreground and stream commands need `sh` in the image, also when
      `command` is an array.
    - Background commands keep their state in `/tmp/.meadow-exec` inside the
      sandbox. Leave that directory alone. If another user in the sandbox creates
      that path first, background starts return 400 and name the directory.
    - On Modal, a command that cannot be started, for example because `cwd` does not
      exist, returns exit code 128 with the reason on stderr.
    - On Modal, ending the whole process group at a timeout needs `mkdir`, `mkfifo`,
      a writable `/tmp` and one of `setsid`, `python3`, or `perl` in the image.
      Without them a timeout ends only the first process.
    - With `user` set, do not use the names `_mr`, `_mu_name`, or `_mu_mode` in `env`.
    - Unknown fields return 400, and so does a known field set to `null`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/exec" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"command":["python3","-c","print(6*7)"],"timeout_seconds":30}'
    ```

    Args:
        sandbox_id (str):
        idempotency_key (str | Unset):
        body (ExecRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Exec | ExecResult
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
