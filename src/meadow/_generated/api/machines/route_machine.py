from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_create import MachineCreate
from ...models.machine_route import MachineRoute
from ...types import Response


def _get_kwargs(
    *,
    body: MachineCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/route",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineRoute | None:
    if response.status_code == 200:
        response_200 = MachineRoute.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | MachineRoute]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MachineCreate,
) -> Response[Error | MachineRoute]:
    """Show where a create would go

     Takes the body of `POST /v1/machines` and returns the providers a create with
    that body would try, in order, and why, without creating or reserving
    anything. No provider is called. Two answers can differ if a provider's health
    changes between this call and the create.

    `candidates` lists the providers the create would try, in the order it would try
    them, together with each candidate's selected `provider_key`, `isolation`,
    hourly cost, and `max_hold_usd` spend-hold quote. A provider the circuit
    breaker moved to the end has `skipped: true` and the reason, as
    `skipped_providers` would show on the machine. `excluded` lists the
    providers of the route that a create would not try at all: no usable stored key
    (`no_provider_key`), or the provider cannot meet the request (`unsupported`, with
    `detail`).

    A body the create would refuse with 400, 403 or 404 gets the same answer here.
    `cost_per_hour` is the list price of the size asked for, before the provider
    rounds it; on Daytona it is unknown unless `resources.disk_mb` is set, because
    the price includes the disk. An MCP gateway create (`provider.options.e2b.mcp`)
    is priced at 4 vCPUs and 8192 MiB, the size E2B starts its `mcp-gateway`
    template at whatever the create asks for.

    Args:
        body (MachineCreate): Send at most one of `image`, `image_id` or `snapshot_id`. With none
            of them, each
            provider starts its default image: `daytonaio/sandbox:0.11.0` on Daytona and
            `python:3.12-slim` on Modal. Unknown fields and `null` values return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineRoute]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: MachineCreate,
) -> Error | MachineRoute | None:
    """Show where a create would go

     Takes the body of `POST /v1/machines` and returns the providers a create with
    that body would try, in order, and why, without creating or reserving
    anything. No provider is called. Two answers can differ if a provider's health
    changes between this call and the create.

    `candidates` lists the providers the create would try, in the order it would try
    them, together with each candidate's selected `provider_key`, `isolation`,
    hourly cost, and `max_hold_usd` spend-hold quote. A provider the circuit
    breaker moved to the end has `skipped: true` and the reason, as
    `skipped_providers` would show on the machine. `excluded` lists the
    providers of the route that a create would not try at all: no usable stored key
    (`no_provider_key`), or the provider cannot meet the request (`unsupported`, with
    `detail`).

    A body the create would refuse with 400, 403 or 404 gets the same answer here.
    `cost_per_hour` is the list price of the size asked for, before the provider
    rounds it; on Daytona it is unknown unless `resources.disk_mb` is set, because
    the price includes the disk. An MCP gateway create (`provider.options.e2b.mcp`)
    is priced at 4 vCPUs and 8192 MiB, the size E2B starts its `mcp-gateway`
    template at whatever the create asks for.

    Args:
        body (MachineCreate): Send at most one of `image`, `image_id` or `snapshot_id`. With none
            of them, each
            provider starts its default image: `daytonaio/sandbox:0.11.0` on Daytona and
            `python:3.12-slim` on Modal. Unknown fields and `null` values return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineRoute
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MachineCreate,
) -> Response[Error | MachineRoute]:
    """Show where a create would go

     Takes the body of `POST /v1/machines` and returns the providers a create with
    that body would try, in order, and why, without creating or reserving
    anything. No provider is called. Two answers can differ if a provider's health
    changes between this call and the create.

    `candidates` lists the providers the create would try, in the order it would try
    them, together with each candidate's selected `provider_key`, `isolation`,
    hourly cost, and `max_hold_usd` spend-hold quote. A provider the circuit
    breaker moved to the end has `skipped: true` and the reason, as
    `skipped_providers` would show on the machine. `excluded` lists the
    providers of the route that a create would not try at all: no usable stored key
    (`no_provider_key`), or the provider cannot meet the request (`unsupported`, with
    `detail`).

    A body the create would refuse with 400, 403 or 404 gets the same answer here.
    `cost_per_hour` is the list price of the size asked for, before the provider
    rounds it; on Daytona it is unknown unless `resources.disk_mb` is set, because
    the price includes the disk. An MCP gateway create (`provider.options.e2b.mcp`)
    is priced at 4 vCPUs and 8192 MiB, the size E2B starts its `mcp-gateway`
    template at whatever the create asks for.

    Args:
        body (MachineCreate): Send at most one of `image`, `image_id` or `snapshot_id`. With none
            of them, each
            provider starts its default image: `daytonaio/sandbox:0.11.0` on Daytona and
            `python:3.12-slim` on Modal. Unknown fields and `null` values return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineRoute]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: MachineCreate,
) -> Error | MachineRoute | None:
    """Show where a create would go

     Takes the body of `POST /v1/machines` and returns the providers a create with
    that body would try, in order, and why, without creating or reserving
    anything. No provider is called. Two answers can differ if a provider's health
    changes between this call and the create.

    `candidates` lists the providers the create would try, in the order it would try
    them, together with each candidate's selected `provider_key`, `isolation`,
    hourly cost, and `max_hold_usd` spend-hold quote. A provider the circuit
    breaker moved to the end has `skipped: true` and the reason, as
    `skipped_providers` would show on the machine. `excluded` lists the
    providers of the route that a create would not try at all: no usable stored key
    (`no_provider_key`), or the provider cannot meet the request (`unsupported`, with
    `detail`).

    A body the create would refuse with 400, 403 or 404 gets the same answer here.
    `cost_per_hour` is the list price of the size asked for, before the provider
    rounds it; on Daytona it is unknown unless `resources.disk_mb` is set, because
    the price includes the disk. An MCP gateway create (`provider.options.e2b.mcp`)
    is priced at 4 vCPUs and 8192 MiB, the size E2B starts its `mcp-gateway`
    template at whatever the create asks for.

    Args:
        body (MachineCreate): Send at most one of `image`, `image_id` or `snapshot_id`. With none
            of them, each
            provider starts its default image: `daytonaio/sandbox:0.11.0` on Daytona and
            `python:3.12-slim` on Modal. Unknown fields and `null` values return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineRoute
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
