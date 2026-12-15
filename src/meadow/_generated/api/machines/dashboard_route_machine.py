from http import HTTPStatus
from typing import Any

import httpx2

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
        "url": "/v1/dashboard/machines/route",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineRoute:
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
) -> Response[Error | MachineRoute]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: MachineCreate,
) -> Response[Error | MachineRoute]:
    """Preview a machine route from a dashboard session

     Dashboard session only (`member` or higher) with `x-meadow-project`. An API key gets 403.
    Behind the `dashboard-browser-run` feature flag (default off).

    Takes the same body as `POST /v1/machines/route` and returns the ordered provider
    candidates, hourly list prices, spend-hold quotes, and exclusions without creating
    or reserving anything.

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
    client: AuthenticatedClient,
    body: MachineCreate,
) -> Error | MachineRoute | None:
    """Preview a machine route from a dashboard session

     Dashboard session only (`member` or higher) with `x-meadow-project`. An API key gets 403.
    Behind the `dashboard-browser-run` feature flag (default off).

    Takes the same body as `POST /v1/machines/route` and returns the ordered provider
    candidates, hourly list prices, spend-hold quotes, and exclusions without creating
    or reserving anything.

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
    client: AuthenticatedClient,
    body: MachineCreate,
) -> Response[Error | MachineRoute]:
    """Preview a machine route from a dashboard session

     Dashboard session only (`member` or higher) with `x-meadow-project`. An API key gets 403.
    Behind the `dashboard-browser-run` feature flag (default off).

    Takes the same body as `POST /v1/machines/route` and returns the ordered provider
    candidates, hourly list prices, spend-hold quotes, and exclusions without creating
    or reserving anything.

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
    client: AuthenticatedClient,
    body: MachineCreate,
) -> Error | MachineRoute | None:
    """Preview a machine route from a dashboard session

     Dashboard session only (`member` or higher) with `x-meadow-project`. An API key gets 403.
    Behind the `dashboard-browser-run` feature flag (default off).

    Takes the same body as `POST /v1/machines/route` and returns the ordered provider
    candidates, hourly list prices, spend-hold quotes, and exclusions without creating
    or reserving anything.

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
