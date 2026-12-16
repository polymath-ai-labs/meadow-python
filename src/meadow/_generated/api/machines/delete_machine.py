from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine import Machine
from ...types import Response


def _get_kwargs(
    machine_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/machines/{machine_id}".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | Machine:
    if response.status_code == 202:
        response_202 = Machine.from_dict(response.json())

        return response_202

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error | Machine]:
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
) -> Response[Any | Error | Machine]:
    """Terminate a machine

     Ends the machine at the provider. Everything in it is lost. The machine record
    stays and reads `terminated`, so `GET` and the list still return it.

    Meadow waits up to 15 seconds for the provider. It returns 204 when the provider
    confirms. When the provider is slower it returns 202 with the machine in
    `terminating`, and finishes the teardown in the background. Treat both as
    success. Poll `GET /v1/machines/{machine_id}` if you need to see `terminated`.

    For an interactive BYOC machine, Meadow waits briefly for the host agent to
    stop the session and remove its working directory before freeing the slot. If
    the agent is offline or slow, Meadow returns 202 `terminating`; check the host
    directly after an agent crash.

    Safe to call twice: deleting a machine that has already ended returns 204.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | Machine]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | Machine | None:
    """Terminate a machine

     Ends the machine at the provider. Everything in it is lost. The machine record
    stays and reads `terminated`, so `GET` and the list still return it.

    Meadow waits up to 15 seconds for the provider. It returns 204 when the provider
    confirms. When the provider is slower it returns 202 with the machine in
    `terminating`, and finishes the teardown in the background. Treat both as
    success. Poll `GET /v1/machines/{machine_id}` if you need to see `terminated`.

    For an interactive BYOC machine, Meadow waits briefly for the host agent to
    stop the session and remove its working directory before freeing the slot. If
    the agent is offline or slow, Meadow returns 202 `terminating`; check the host
    directly after an agent crash.

    Safe to call twice: deleting a machine that has already ended returns 204.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | Machine
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error | Machine]:
    """Terminate a machine

     Ends the machine at the provider. Everything in it is lost. The machine record
    stays and reads `terminated`, so `GET` and the list still return it.

    Meadow waits up to 15 seconds for the provider. It returns 204 when the provider
    confirms. When the provider is slower it returns 202 with the machine in
    `terminating`, and finishes the teardown in the background. Treat both as
    success. Poll `GET /v1/machines/{machine_id}` if you need to see `terminated`.

    For an interactive BYOC machine, Meadow waits briefly for the host agent to
    stop the session and remove its working directory before freeing the slot. If
    the agent is offline or slow, Meadow returns 202 `terminating`; check the host
    directly after an agent crash.

    Safe to call twice: deleting a machine that has already ended returns 204.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | Machine]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | Machine | None:
    """Terminate a machine

     Ends the machine at the provider. Everything in it is lost. The machine record
    stays and reads `terminated`, so `GET` and the list still return it.

    Meadow waits up to 15 seconds for the provider. It returns 204 when the provider
    confirms. When the provider is slower it returns 202 with the machine in
    `terminating`, and finishes the teardown in the background. Treat both as
    success. Poll `GET /v1/machines/{machine_id}` if you need to see `terminated`.

    For an interactive BYOC machine, Meadow waits briefly for the host agent to
    stop the session and remove its working directory before freeing the slot. If
    the agent is offline or slow, Meadow returns 202 `terminating`; check the host
    directly after an agent crash.

    Safe to call twice: deleting a machine that has already ended returns 204.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | Machine
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
        )
    ).parsed
