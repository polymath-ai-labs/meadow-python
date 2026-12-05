from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.exec_ import Exec
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    exec_id: str,
    *,
    stdout_offset: int | Unset = 0,
    stderr_offset: int | Unset = 0,
    wait_seconds: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["stdout_offset"] = stdout_offset

    params["stderr_offset"] = stderr_offset

    params["wait_seconds"] = wait_seconds

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/execs/{exec_id}".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
            exec_id=quote(str(exec_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Exec:
    if response.status_code == 200:
        response_200 = Exec.from_dict(response.json())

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

    if response.status_code == 507:
        response_507 = Error.from_dict(response.json())

        return response_507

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
    stdout_offset: int | Unset = 0,
    stderr_offset: int | Unset = 0,
    wait_seconds: int | Unset = 0,
) -> Response[Error | Exec]:
    """Read a background command

     Returns the status of a background command and its output from the given offsets
    onward. To follow a command, call this in a loop: pass the `stdout_offset` and
    `stderr_offset` from the last response, and set `wait_seconds` so the call holds
    until there is new output, the command ends, or the time passes. Stop when
    `status` is no longer `running`.

    Offsets are byte counts. With both offsets at 0 you get the output from the
    start. One call returns at most 1 MiB of each stream, so keep reading until the
    offset stops growing.

    Limits:

    - Meadow keeps the first 16 MiB of each stream. Output past that is dropped, the
      offset stops growing, and `stdout_truncated` or `stderr_truncated` is true
      (also sent as `X-Meadow-Stdout-Truncated` and `X-Meadow-Stderr-Truncated`
      response headers). A command that writes more should write to a file.
    - The full output (up to the 16 MiB above) can be read for one hour after the
      command ends, while the sandbox is running.
    - Meadow also keeps the last 256 KiB of each stream for 24 hours. It takes
      that copy when the command ends, when the command is killed, and for a
      command that is still running when the sandbox is deleted or times out.
      After the hour above, and after the sandbox has ended, this call returns
      the status, the exit code and that kept part. It does the same for a
      command that has ended when the provider cannot find the sandbox for the
      moment. A command that ended on its own before the sandbox was deleted
      keeps its real status and exit code, also when it was never read, for
      up to 8 commands of the sandbox, newest first. Offsets stay byte positions
      in the whole stream: a read from before the kept part starts at the kept
      part and sets `stdout_truncated` or `stderr_truncated`, and
      `stdout_offset` and `stderr_offset` are the full length of each stream.
      After the 24 hours the output is empty. The copy is encrypted at rest.
    - Nothing is kept when the provider lost the sandbox before Meadow could read
      it, or when a command's files inside the sandbox were removed. Write
      results you need to your own storage.
    - If the command's state inside the sandbox is lost, this call returns 502 for 2
      minutes and then reports `failed` with `failure_reason` `state_lost` and a
      null `exit_code`. Treat that as an unknown outcome: the command itself may
      have finished. `failed` is a new status (2026-11-24). Treat any status other
      than `running` as final.
    - If the provider loses the sandbox while the command runs, the command reads
      `failed` with `failure_reason` `sandbox_lost` and a null `exit_code`, and the
      sandbox reads `failed` with `failure_reason` `provider_lost`. Meadow asks the
      provider three times over about 6 seconds before it decides that, so one wrong
      "not found" from a provider does not end a command. While the provider's answers
      disagree, this call returns 502 with the code `sandbox_unreachable` and
      `Retry-After`, and the command stays `running`: call again.
    - If that goes on for 10 minutes for one command, with the provider still
      reporting the sandbox as running, the command reads `failed` with
      `failure_reason` `provider_unreachable`. Its siblings and the sandbox are
      left alone.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):
        stdout_offset (int | Unset):  Default: 0.
        stderr_offset (int | Unset):  Default: 0.
        wait_seconds (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Exec]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        exec_id=exec_id,
        stdout_offset=stdout_offset,
        stderr_offset=stderr_offset,
        wait_seconds=wait_seconds,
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
    stdout_offset: int | Unset = 0,
    stderr_offset: int | Unset = 0,
    wait_seconds: int | Unset = 0,
) -> Error | Exec | None:
    """Read a background command

     Returns the status of a background command and its output from the given offsets
    onward. To follow a command, call this in a loop: pass the `stdout_offset` and
    `stderr_offset` from the last response, and set `wait_seconds` so the call holds
    until there is new output, the command ends, or the time passes. Stop when
    `status` is no longer `running`.

    Offsets are byte counts. With both offsets at 0 you get the output from the
    start. One call returns at most 1 MiB of each stream, so keep reading until the
    offset stops growing.

    Limits:

    - Meadow keeps the first 16 MiB of each stream. Output past that is dropped, the
      offset stops growing, and `stdout_truncated` or `stderr_truncated` is true
      (also sent as `X-Meadow-Stdout-Truncated` and `X-Meadow-Stderr-Truncated`
      response headers). A command that writes more should write to a file.
    - The full output (up to the 16 MiB above) can be read for one hour after the
      command ends, while the sandbox is running.
    - Meadow also keeps the last 256 KiB of each stream for 24 hours. It takes
      that copy when the command ends, when the command is killed, and for a
      command that is still running when the sandbox is deleted or times out.
      After the hour above, and after the sandbox has ended, this call returns
      the status, the exit code and that kept part. It does the same for a
      command that has ended when the provider cannot find the sandbox for the
      moment. A command that ended on its own before the sandbox was deleted
      keeps its real status and exit code, also when it was never read, for
      up to 8 commands of the sandbox, newest first. Offsets stay byte positions
      in the whole stream: a read from before the kept part starts at the kept
      part and sets `stdout_truncated` or `stderr_truncated`, and
      `stdout_offset` and `stderr_offset` are the full length of each stream.
      After the 24 hours the output is empty. The copy is encrypted at rest.
    - Nothing is kept when the provider lost the sandbox before Meadow could read
      it, or when a command's files inside the sandbox were removed. Write
      results you need to your own storage.
    - If the command's state inside the sandbox is lost, this call returns 502 for 2
      minutes and then reports `failed` with `failure_reason` `state_lost` and a
      null `exit_code`. Treat that as an unknown outcome: the command itself may
      have finished. `failed` is a new status (2026-11-24). Treat any status other
      than `running` as final.
    - If the provider loses the sandbox while the command runs, the command reads
      `failed` with `failure_reason` `sandbox_lost` and a null `exit_code`, and the
      sandbox reads `failed` with `failure_reason` `provider_lost`. Meadow asks the
      provider three times over about 6 seconds before it decides that, so one wrong
      "not found" from a provider does not end a command. While the provider's answers
      disagree, this call returns 502 with the code `sandbox_unreachable` and
      `Retry-After`, and the command stays `running`: call again.
    - If that goes on for 10 minutes for one command, with the provider still
      reporting the sandbox as running, the command reads `failed` with
      `failure_reason` `provider_unreachable`. Its siblings and the sandbox are
      left alone.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):
        stdout_offset (int | Unset):  Default: 0.
        stderr_offset (int | Unset):  Default: 0.
        wait_seconds (int | Unset):  Default: 0.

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
        stdout_offset=stdout_offset,
        stderr_offset=stderr_offset,
        wait_seconds=wait_seconds,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    exec_id: str,
    *,
    client: AuthenticatedClient | Client,
    stdout_offset: int | Unset = 0,
    stderr_offset: int | Unset = 0,
    wait_seconds: int | Unset = 0,
) -> Response[Error | Exec]:
    """Read a background command

     Returns the status of a background command and its output from the given offsets
    onward. To follow a command, call this in a loop: pass the `stdout_offset` and
    `stderr_offset` from the last response, and set `wait_seconds` so the call holds
    until there is new output, the command ends, or the time passes. Stop when
    `status` is no longer `running`.

    Offsets are byte counts. With both offsets at 0 you get the output from the
    start. One call returns at most 1 MiB of each stream, so keep reading until the
    offset stops growing.

    Limits:

    - Meadow keeps the first 16 MiB of each stream. Output past that is dropped, the
      offset stops growing, and `stdout_truncated` or `stderr_truncated` is true
      (also sent as `X-Meadow-Stdout-Truncated` and `X-Meadow-Stderr-Truncated`
      response headers). A command that writes more should write to a file.
    - The full output (up to the 16 MiB above) can be read for one hour after the
      command ends, while the sandbox is running.
    - Meadow also keeps the last 256 KiB of each stream for 24 hours. It takes
      that copy when the command ends, when the command is killed, and for a
      command that is still running when the sandbox is deleted or times out.
      After the hour above, and after the sandbox has ended, this call returns
      the status, the exit code and that kept part. It does the same for a
      command that has ended when the provider cannot find the sandbox for the
      moment. A command that ended on its own before the sandbox was deleted
      keeps its real status and exit code, also when it was never read, for
      up to 8 commands of the sandbox, newest first. Offsets stay byte positions
      in the whole stream: a read from before the kept part starts at the kept
      part and sets `stdout_truncated` or `stderr_truncated`, and
      `stdout_offset` and `stderr_offset` are the full length of each stream.
      After the 24 hours the output is empty. The copy is encrypted at rest.
    - Nothing is kept when the provider lost the sandbox before Meadow could read
      it, or when a command's files inside the sandbox were removed. Write
      results you need to your own storage.
    - If the command's state inside the sandbox is lost, this call returns 502 for 2
      minutes and then reports `failed` with `failure_reason` `state_lost` and a
      null `exit_code`. Treat that as an unknown outcome: the command itself may
      have finished. `failed` is a new status (2026-11-24). Treat any status other
      than `running` as final.
    - If the provider loses the sandbox while the command runs, the command reads
      `failed` with `failure_reason` `sandbox_lost` and a null `exit_code`, and the
      sandbox reads `failed` with `failure_reason` `provider_lost`. Meadow asks the
      provider three times over about 6 seconds before it decides that, so one wrong
      "not found" from a provider does not end a command. While the provider's answers
      disagree, this call returns 502 with the code `sandbox_unreachable` and
      `Retry-After`, and the command stays `running`: call again.
    - If that goes on for 10 minutes for one command, with the provider still
      reporting the sandbox as running, the command reads `failed` with
      `failure_reason` `provider_unreachable`. Its siblings and the sandbox are
      left alone.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):
        stdout_offset (int | Unset):  Default: 0.
        stderr_offset (int | Unset):  Default: 0.
        wait_seconds (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Exec]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        exec_id=exec_id,
        stdout_offset=stdout_offset,
        stderr_offset=stderr_offset,
        wait_seconds=wait_seconds,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    exec_id: str,
    *,
    client: AuthenticatedClient | Client,
    stdout_offset: int | Unset = 0,
    stderr_offset: int | Unset = 0,
    wait_seconds: int | Unset = 0,
) -> Error | Exec | None:
    """Read a background command

     Returns the status of a background command and its output from the given offsets
    onward. To follow a command, call this in a loop: pass the `stdout_offset` and
    `stderr_offset` from the last response, and set `wait_seconds` so the call holds
    until there is new output, the command ends, or the time passes. Stop when
    `status` is no longer `running`.

    Offsets are byte counts. With both offsets at 0 you get the output from the
    start. One call returns at most 1 MiB of each stream, so keep reading until the
    offset stops growing.

    Limits:

    - Meadow keeps the first 16 MiB of each stream. Output past that is dropped, the
      offset stops growing, and `stdout_truncated` or `stderr_truncated` is true
      (also sent as `X-Meadow-Stdout-Truncated` and `X-Meadow-Stderr-Truncated`
      response headers). A command that writes more should write to a file.
    - The full output (up to the 16 MiB above) can be read for one hour after the
      command ends, while the sandbox is running.
    - Meadow also keeps the last 256 KiB of each stream for 24 hours. It takes
      that copy when the command ends, when the command is killed, and for a
      command that is still running when the sandbox is deleted or times out.
      After the hour above, and after the sandbox has ended, this call returns
      the status, the exit code and that kept part. It does the same for a
      command that has ended when the provider cannot find the sandbox for the
      moment. A command that ended on its own before the sandbox was deleted
      keeps its real status and exit code, also when it was never read, for
      up to 8 commands of the sandbox, newest first. Offsets stay byte positions
      in the whole stream: a read from before the kept part starts at the kept
      part and sets `stdout_truncated` or `stderr_truncated`, and
      `stdout_offset` and `stderr_offset` are the full length of each stream.
      After the 24 hours the output is empty. The copy is encrypted at rest.
    - Nothing is kept when the provider lost the sandbox before Meadow could read
      it, or when a command's files inside the sandbox were removed. Write
      results you need to your own storage.
    - If the command's state inside the sandbox is lost, this call returns 502 for 2
      minutes and then reports `failed` with `failure_reason` `state_lost` and a
      null `exit_code`. Treat that as an unknown outcome: the command itself may
      have finished. `failed` is a new status (2026-11-24). Treat any status other
      than `running` as final.
    - If the provider loses the sandbox while the command runs, the command reads
      `failed` with `failure_reason` `sandbox_lost` and a null `exit_code`, and the
      sandbox reads `failed` with `failure_reason` `provider_lost`. Meadow asks the
      provider three times over about 6 seconds before it decides that, so one wrong
      "not found" from a provider does not end a command. While the provider's answers
      disagree, this call returns 502 with the code `sandbox_unreachable` and
      `Retry-After`, and the command stays `running`: call again.
    - If that goes on for 10 minutes for one command, with the provider still
      reporting the sandbox as running, the command reads `failed` with
      `failure_reason` `provider_unreachable`. Its siblings and the sandbox are
      left alone.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):
        stdout_offset (int | Unset):  Default: 0.
        stderr_offset (int | Unset):  Default: 0.
        wait_seconds (int | Unset):  Default: 0.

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
            stdout_offset=stdout_offset,
            stderr_offset=stderr_offset,
            wait_seconds=wait_seconds,
        )
    ).parsed
