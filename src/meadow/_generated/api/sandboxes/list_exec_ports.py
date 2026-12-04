from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.exec_port_list import ExecPortList
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    exec_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/execs/{exec_id}/ports".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
            exec_id=quote(str(exec_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ExecPortList:
    if response.status_code == 200:
        response_200 = ExecPortList.from_dict(response.json())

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
) -> Response[Error | ExecPortList]:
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
) -> Response[Error | ExecPortList]:
    """List open ports of a background command

     Returns the open listening ports of a background command started with
    provider-managed process options on Blaxel (`GET /network/process/{pid}/ports`).

    Returns 403 `feature_disabled` while `blaxel-process-options` is off, and 400
    `unsupported` when the sandbox's provider does not support process port
    inspection or the command was started without process options.

    Scope: `sandboxes`. Keys only.

    Args:
        sandbox_id (str):
        exec_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ExecPortList]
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
) -> Error | ExecPortList | None:
    """List open ports of a background command

     Returns the open listening ports of a background command started with
    provider-managed process options on Blaxel (`GET /network/process/{pid}/ports`).

    Returns 403 `feature_disabled` while `blaxel-process-options` is off, and 400
    `unsupported` when the sandbox's provider does not support process port
    inspection or the command was started without process options.

    Scope: `sandboxes`. Keys only.

    Args:
        sandbox_id (str):
        exec_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ExecPortList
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
) -> Response[Error | ExecPortList]:
    """List open ports of a background command

     Returns the open listening ports of a background command started with
    provider-managed process options on Blaxel (`GET /network/process/{pid}/ports`).

    Returns 403 `feature_disabled` while `blaxel-process-options` is off, and 400
    `unsupported` when the sandbox's provider does not support process port
    inspection or the command was started without process options.

    Scope: `sandboxes`. Keys only.

    Args:
        sandbox_id (str):
        exec_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ExecPortList]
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
) -> Error | ExecPortList | None:
    """List open ports of a background command

     Returns the open listening ports of a background command started with
    provider-managed process options on Blaxel (`GET /network/process/{pid}/ports`).

    Returns 403 `feature_disabled` while `blaxel-process-options` is off, and 400
    `unsupported` when the sandbox's provider does not support process port
    inspection or the command was started without process options.

    Scope: `sandboxes`. Keys only.

    Args:
        sandbox_id (str):
        exec_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ExecPortList
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            exec_id=exec_id,
            client=client,
        )
    ).parsed
