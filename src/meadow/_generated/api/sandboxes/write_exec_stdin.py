from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.write_exec_stdin_body import WriteExecStdinBody
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    exec_id: str,
    *,
    body: WriteExecStdinBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/execs/{exec_id}/stdin".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
            exec_id=quote(str(exec_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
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
    body: WriteExecStdinBody,
) -> Response[Any | Error]:
    """Send input to a background command

     Writes `data` to the stdin of a running background command. The command must
    have been started with `stdin: true`. Set `close` to true to end the input, so
    the command sees end of file. Read the reply with
    `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}` and `wait_seconds`.

    Use this to talk to a program that reads stdin and writes stdout, such as an
    agent CLI in a line-based JSON mode or an MCP server on stdio.

    Rules:

    - `data` is at most 512 KiB per call. Send more in several calls.
    - Include the newline when the command reads lines.
    - `data` may hold any text, including a NUL character.
    - Writes to one command are applied one at a time. A write that arrives while
      another is in progress waits for it, and can return 409. Retry it.
    - A call with neither `data` nor `close` returns 204 and writes nothing.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):
        body (WriteExecStdinBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        exec_id=exec_id,
        body=body,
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
    body: WriteExecStdinBody,
) -> Any | Error | None:
    """Send input to a background command

     Writes `data` to the stdin of a running background command. The command must
    have been started with `stdin: true`. Set `close` to true to end the input, so
    the command sees end of file. Read the reply with
    `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}` and `wait_seconds`.

    Use this to talk to a program that reads stdin and writes stdout, such as an
    agent CLI in a line-based JSON mode or an MCP server on stdio.

    Rules:

    - `data` is at most 512 KiB per call. Send more in several calls.
    - Include the newline when the command reads lines.
    - `data` may hold any text, including a NUL character.
    - Writes to one command are applied one at a time. A write that arrives while
      another is in progress waits for it, and can return 409. Retry it.
    - A call with neither `data` nor `close` returns 204 and writes nothing.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):
        body (WriteExecStdinBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        exec_id=exec_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    exec_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: WriteExecStdinBody,
) -> Response[Any | Error]:
    """Send input to a background command

     Writes `data` to the stdin of a running background command. The command must
    have been started with `stdin: true`. Set `close` to true to end the input, so
    the command sees end of file. Read the reply with
    `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}` and `wait_seconds`.

    Use this to talk to a program that reads stdin and writes stdout, such as an
    agent CLI in a line-based JSON mode or an MCP server on stdio.

    Rules:

    - `data` is at most 512 KiB per call. Send more in several calls.
    - Include the newline when the command reads lines.
    - `data` may hold any text, including a NUL character.
    - Writes to one command are applied one at a time. A write that arrives while
      another is in progress waits for it, and can return 409. Retry it.
    - A call with neither `data` nor `close` returns 204 and writes nothing.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):
        body (WriteExecStdinBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        exec_id=exec_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    exec_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: WriteExecStdinBody,
) -> Any | Error | None:
    """Send input to a background command

     Writes `data` to the stdin of a running background command. The command must
    have been started with `stdin: true`. Set `close` to true to end the input, so
    the command sees end of file. Read the reply with
    `GET /v1/sandboxes/{sandbox_id}/execs/{exec_id}` and `wait_seconds`.

    Use this to talk to a program that reads stdin and writes stdout, such as an
    agent CLI in a line-based JSON mode or an MCP server on stdio.

    Rules:

    - `data` is at most 512 KiB per call. Send more in several calls.
    - Include the newline when the command reads lines.
    - `data` may hold any text, including a NUL character.
    - Writes to one command are applied one at a time. A write that arrives while
      another is in progress waits for it, and can return 409. Retry it.
    - A call with neither `data` nor `close` returns 204 and writes nothing.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        exec_id (str):
        body (WriteExecStdinBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            exec_id=exec_id,
            client=client,
            body=body,
        )
    ).parsed
