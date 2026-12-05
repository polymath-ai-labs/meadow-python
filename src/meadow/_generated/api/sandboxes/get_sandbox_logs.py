from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_sandbox_logs_direction import GetSandboxLogsDirection
from ...models.get_sandbox_logs_stream import GetSandboxLogsStream
from ...models.sandbox_log_page import SandboxLogPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    stream: GetSandboxLogsStream | Unset = UNSET,
    level: str | Unset = UNSET,
    search: str | Unset = UNSET,
    direction: GetSandboxLogsDirection | Unset = GetSandboxLogsDirection.FORWARD,
    tail: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    json_stream: str | Unset = UNSET
    if not isinstance(stream, Unset):
        json_stream = stream.value

    params["stream"] = json_stream

    params["level"] = level

    params["search"] = search

    json_direction: str | Unset = UNSET
    if not isinstance(direction, Unset):
        json_direction = direction.value

    params["direction"] = json_direction

    params["tail"] = tail

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/logs".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SandboxLogPage:
    if response.status_code == 200:
        response_200 = SandboxLogPage.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | SandboxLogPage]:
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
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    stream: GetSandboxLogsStream | Unset = UNSET,
    level: str | Unset = UNSET,
    search: str | Unset = UNSET,
    direction: GetSandboxLogsDirection | Unset = GetSandboxLogsDirection.FORWARD,
    tail: bool | Unset = False,
) -> Response[Error | SandboxLogPage]:
    """Read the provider's log of a running sandbox

     Returns one page of the provider's log of the sandbox, oldest first. Meadow reads
    it from the provider on each call and passes it through: it does not store the
    lines, write them to its own logs or send them to analytics. A log line can hold
    anything the sandbox printed, secrets included, so the answer says `no-store`.

    What the log holds is the provider's. On E2B it is the sandbox's system log. On
    Modal it is the output of the sandbox's main process and Modal's own system lines,
    not the output of commands run with `POST .../exec`, which that route and
    `GET .../execs/{exec_id}` return.

    The first page starts when the sandbox was created. `next_cursor` reads on from
    the last line: pass it as `cursor` right away when `has_more` is true, or later
    to read the lines written since. A page holds at most `limit` lines and about
    1 MiB of text; a line longer than 16 KiB is cut and marked `truncated`.

    Meadow reads the log on E2B and Modal. Reading it on Daytona Linux (entrypoint
    stdout and stderr), on Blaxel (per-process stdout and stderr kept in memory by
    the sandbox API) and on Prime Intellect (the sandbox's log, split into lines) is
    off for a new account: while it is off for the sandbox's provider, this returns
    403 `feature_disabled`. On other providers this returns 400 `unsupported` with
    `details.capability: logs`: Vercel keeps no sandbox log, and a macOS sandbox
    returns the same 400. A paused sandbox returns 409. An ended sandbox returns
    409 unless `sandbox-logs-extended` is on and the provider retains logs after
    termination (Modal and E2B). Reading the log does not count as activity for
    `idle_timeout_seconds`.

    Off by default, behind the `sandbox-logs` feature flag. While it is off for your
    account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-logs`, a create that asks for the `logs` capability
    returns the same 403, and `GET /v1/providers` lists no `logs`.

    Log filters (`stream`, `level`, `search`, `direction`, `tail`) and reads after
    a sandbox ends sit behind `sandbox-logs-extended` (default off).

    Scope: `sandboxes`. API keys only: a log can hold secrets, so a dashboard session
    gets 403 `user_token_not_allowed` for every role, as for exec output and files.

    Args:
        sandbox_id (str):
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        stream (GetSandboxLogsStream | Unset):
        level (str | Unset):
        search (str | Unset):
        direction (GetSandboxLogsDirection | Unset):  Default: GetSandboxLogsDirection.FORWARD.
        tail (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SandboxLogPage]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        limit=limit,
        cursor=cursor,
        stream=stream,
        level=level,
        search=search,
        direction=direction,
        tail=tail,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    stream: GetSandboxLogsStream | Unset = UNSET,
    level: str | Unset = UNSET,
    search: str | Unset = UNSET,
    direction: GetSandboxLogsDirection | Unset = GetSandboxLogsDirection.FORWARD,
    tail: bool | Unset = False,
) -> Error | SandboxLogPage | None:
    """Read the provider's log of a running sandbox

     Returns one page of the provider's log of the sandbox, oldest first. Meadow reads
    it from the provider on each call and passes it through: it does not store the
    lines, write them to its own logs or send them to analytics. A log line can hold
    anything the sandbox printed, secrets included, so the answer says `no-store`.

    What the log holds is the provider's. On E2B it is the sandbox's system log. On
    Modal it is the output of the sandbox's main process and Modal's own system lines,
    not the output of commands run with `POST .../exec`, which that route and
    `GET .../execs/{exec_id}` return.

    The first page starts when the sandbox was created. `next_cursor` reads on from
    the last line: pass it as `cursor` right away when `has_more` is true, or later
    to read the lines written since. A page holds at most `limit` lines and about
    1 MiB of text; a line longer than 16 KiB is cut and marked `truncated`.

    Meadow reads the log on E2B and Modal. Reading it on Daytona Linux (entrypoint
    stdout and stderr), on Blaxel (per-process stdout and stderr kept in memory by
    the sandbox API) and on Prime Intellect (the sandbox's log, split into lines) is
    off for a new account: while it is off for the sandbox's provider, this returns
    403 `feature_disabled`. On other providers this returns 400 `unsupported` with
    `details.capability: logs`: Vercel keeps no sandbox log, and a macOS sandbox
    returns the same 400. A paused sandbox returns 409. An ended sandbox returns
    409 unless `sandbox-logs-extended` is on and the provider retains logs after
    termination (Modal and E2B). Reading the log does not count as activity for
    `idle_timeout_seconds`.

    Off by default, behind the `sandbox-logs` feature flag. While it is off for your
    account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-logs`, a create that asks for the `logs` capability
    returns the same 403, and `GET /v1/providers` lists no `logs`.

    Log filters (`stream`, `level`, `search`, `direction`, `tail`) and reads after
    a sandbox ends sit behind `sandbox-logs-extended` (default off).

    Scope: `sandboxes`. API keys only: a log can hold secrets, so a dashboard session
    gets 403 `user_token_not_allowed` for every role, as for exec output and files.

    Args:
        sandbox_id (str):
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        stream (GetSandboxLogsStream | Unset):
        level (str | Unset):
        search (str | Unset):
        direction (GetSandboxLogsDirection | Unset):  Default: GetSandboxLogsDirection.FORWARD.
        tail (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SandboxLogPage
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        limit=limit,
        cursor=cursor,
        stream=stream,
        level=level,
        search=search,
        direction=direction,
        tail=tail,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    stream: GetSandboxLogsStream | Unset = UNSET,
    level: str | Unset = UNSET,
    search: str | Unset = UNSET,
    direction: GetSandboxLogsDirection | Unset = GetSandboxLogsDirection.FORWARD,
    tail: bool | Unset = False,
) -> Response[Error | SandboxLogPage]:
    """Read the provider's log of a running sandbox

     Returns one page of the provider's log of the sandbox, oldest first. Meadow reads
    it from the provider on each call and passes it through: it does not store the
    lines, write them to its own logs or send them to analytics. A log line can hold
    anything the sandbox printed, secrets included, so the answer says `no-store`.

    What the log holds is the provider's. On E2B it is the sandbox's system log. On
    Modal it is the output of the sandbox's main process and Modal's own system lines,
    not the output of commands run with `POST .../exec`, which that route and
    `GET .../execs/{exec_id}` return.

    The first page starts when the sandbox was created. `next_cursor` reads on from
    the last line: pass it as `cursor` right away when `has_more` is true, or later
    to read the lines written since. A page holds at most `limit` lines and about
    1 MiB of text; a line longer than 16 KiB is cut and marked `truncated`.

    Meadow reads the log on E2B and Modal. Reading it on Daytona Linux (entrypoint
    stdout and stderr), on Blaxel (per-process stdout and stderr kept in memory by
    the sandbox API) and on Prime Intellect (the sandbox's log, split into lines) is
    off for a new account: while it is off for the sandbox's provider, this returns
    403 `feature_disabled`. On other providers this returns 400 `unsupported` with
    `details.capability: logs`: Vercel keeps no sandbox log, and a macOS sandbox
    returns the same 400. A paused sandbox returns 409. An ended sandbox returns
    409 unless `sandbox-logs-extended` is on and the provider retains logs after
    termination (Modal and E2B). Reading the log does not count as activity for
    `idle_timeout_seconds`.

    Off by default, behind the `sandbox-logs` feature flag. While it is off for your
    account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-logs`, a create that asks for the `logs` capability
    returns the same 403, and `GET /v1/providers` lists no `logs`.

    Log filters (`stream`, `level`, `search`, `direction`, `tail`) and reads after
    a sandbox ends sit behind `sandbox-logs-extended` (default off).

    Scope: `sandboxes`. API keys only: a log can hold secrets, so a dashboard session
    gets 403 `user_token_not_allowed` for every role, as for exec output and files.

    Args:
        sandbox_id (str):
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        stream (GetSandboxLogsStream | Unset):
        level (str | Unset):
        search (str | Unset):
        direction (GetSandboxLogsDirection | Unset):  Default: GetSandboxLogsDirection.FORWARD.
        tail (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SandboxLogPage]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        limit=limit,
        cursor=cursor,
        stream=stream,
        level=level,
        search=search,
        direction=direction,
        tail=tail,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
    stream: GetSandboxLogsStream | Unset = UNSET,
    level: str | Unset = UNSET,
    search: str | Unset = UNSET,
    direction: GetSandboxLogsDirection | Unset = GetSandboxLogsDirection.FORWARD,
    tail: bool | Unset = False,
) -> Error | SandboxLogPage | None:
    """Read the provider's log of a running sandbox

     Returns one page of the provider's log of the sandbox, oldest first. Meadow reads
    it from the provider on each call and passes it through: it does not store the
    lines, write them to its own logs or send them to analytics. A log line can hold
    anything the sandbox printed, secrets included, so the answer says `no-store`.

    What the log holds is the provider's. On E2B it is the sandbox's system log. On
    Modal it is the output of the sandbox's main process and Modal's own system lines,
    not the output of commands run with `POST .../exec`, which that route and
    `GET .../execs/{exec_id}` return.

    The first page starts when the sandbox was created. `next_cursor` reads on from
    the last line: pass it as `cursor` right away when `has_more` is true, or later
    to read the lines written since. A page holds at most `limit` lines and about
    1 MiB of text; a line longer than 16 KiB is cut and marked `truncated`.

    Meadow reads the log on E2B and Modal. Reading it on Daytona Linux (entrypoint
    stdout and stderr), on Blaxel (per-process stdout and stderr kept in memory by
    the sandbox API) and on Prime Intellect (the sandbox's log, split into lines) is
    off for a new account: while it is off for the sandbox's provider, this returns
    403 `feature_disabled`. On other providers this returns 400 `unsupported` with
    `details.capability: logs`: Vercel keeps no sandbox log, and a macOS sandbox
    returns the same 400. A paused sandbox returns 409. An ended sandbox returns
    409 unless `sandbox-logs-extended` is on and the provider retains logs after
    termination (Modal and E2B). Reading the log does not count as activity for
    `idle_timeout_seconds`.

    Off by default, behind the `sandbox-logs` feature flag. While it is off for your
    account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-logs`, a create that asks for the `logs` capability
    returns the same 403, and `GET /v1/providers` lists no `logs`.

    Log filters (`stream`, `level`, `search`, `direction`, `tail`) and reads after
    a sandbox ends sit behind `sandbox-logs-extended` (default off).

    Scope: `sandboxes`. API keys only: a log can hold secrets, so a dashboard session
    gets 403 `user_token_not_allowed` for every role, as for exec output and files.

    Args:
        sandbox_id (str):
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):
        stream (GetSandboxLogsStream | Unset):
        level (str | Unset):
        search (str | Unset):
        direction (GetSandboxLogsDirection | Unset):  Default: GetSandboxLogsDirection.FORWARD.
        tail (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SandboxLogPage
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            limit=limit,
            cursor=cursor,
            stream=stream,
            level=level,
            search=search,
            direction=direction,
            tail=tail,
        )
    ).parsed
