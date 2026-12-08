from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_network import MachineNetwork
from ...models.machine_network_create import MachineNetworkCreate
from ...types import Response


def _get_kwargs(
    *,
    body: MachineNetworkCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/networks",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineNetwork:
    if response.status_code == 201:
        response_201 = MachineNetwork.from_dict(response.json())

        return response_201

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
) -> Response[Error | MachineNetwork]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MachineNetworkCreate,
) -> Response[Error | MachineNetwork]:
    """Create a private network

     Makes a private network for machines of the key's project on one provider and
    one of the project's provider keys. A machine joins it at create, with
    `private_network_id` on `POST /v1/machines`. Every member runs on the
    network's provider with the network's provider key, in the network's project:
    a create from another project gets 404, and a route that names another key or
    provider gets no provider.

    - `modal`: I6PN. Modal has no network object: every I6PN machine in the same
      Modal workspace and region can reach the others, including machines Meadow
      did not create and machines of another project that stores a key for the
      same workspace. Meadow cannot narrow that, so a Modal network needs
      `accept_provider_wide_mesh: true`, and its `mesh_scope` is
      `provider_workspace`.
    - `daytona`: linked machines. The first member to run becomes the machine the
      others link to. A second member waits for it: its create fails while the
      first has not started. Daytona Linux only, no GPU.
    - `primeintellect`: a Prime Intellect network, made by this call. Meadow adds a
      member once it runs and lets every member reach every other on every port.

    A project holds at most 20 networks that are not deleted; the 21st returns 409.
    Behind the `sandbox-private-network` feature flag, off by default: while it is
    off, the `/v1/networks` routes and `private_network_id` return 403
    `feature_disabled`. No provider lists a private network capability in
    `GET /v1/providers` yet.

    Scope: `machines`.

    Args:
        body (MachineNetworkCreate): The body of `POST /v1/networks`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineNetwork]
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
    body: MachineNetworkCreate,
) -> Error | MachineNetwork | None:
    """Create a private network

     Makes a private network for machines of the key's project on one provider and
    one of the project's provider keys. A machine joins it at create, with
    `private_network_id` on `POST /v1/machines`. Every member runs on the
    network's provider with the network's provider key, in the network's project:
    a create from another project gets 404, and a route that names another key or
    provider gets no provider.

    - `modal`: I6PN. Modal has no network object: every I6PN machine in the same
      Modal workspace and region can reach the others, including machines Meadow
      did not create and machines of another project that stores a key for the
      same workspace. Meadow cannot narrow that, so a Modal network needs
      `accept_provider_wide_mesh: true`, and its `mesh_scope` is
      `provider_workspace`.
    - `daytona`: linked machines. The first member to run becomes the machine the
      others link to. A second member waits for it: its create fails while the
      first has not started. Daytona Linux only, no GPU.
    - `primeintellect`: a Prime Intellect network, made by this call. Meadow adds a
      member once it runs and lets every member reach every other on every port.

    A project holds at most 20 networks that are not deleted; the 21st returns 409.
    Behind the `sandbox-private-network` feature flag, off by default: while it is
    off, the `/v1/networks` routes and `private_network_id` return 403
    `feature_disabled`. No provider lists a private network capability in
    `GET /v1/providers` yet.

    Scope: `machines`.

    Args:
        body (MachineNetworkCreate): The body of `POST /v1/networks`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineNetwork
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: MachineNetworkCreate,
) -> Response[Error | MachineNetwork]:
    """Create a private network

     Makes a private network for machines of the key's project on one provider and
    one of the project's provider keys. A machine joins it at create, with
    `private_network_id` on `POST /v1/machines`. Every member runs on the
    network's provider with the network's provider key, in the network's project:
    a create from another project gets 404, and a route that names another key or
    provider gets no provider.

    - `modal`: I6PN. Modal has no network object: every I6PN machine in the same
      Modal workspace and region can reach the others, including machines Meadow
      did not create and machines of another project that stores a key for the
      same workspace. Meadow cannot narrow that, so a Modal network needs
      `accept_provider_wide_mesh: true`, and its `mesh_scope` is
      `provider_workspace`.
    - `daytona`: linked machines. The first member to run becomes the machine the
      others link to. A second member waits for it: its create fails while the
      first has not started. Daytona Linux only, no GPU.
    - `primeintellect`: a Prime Intellect network, made by this call. Meadow adds a
      member once it runs and lets every member reach every other on every port.

    A project holds at most 20 networks that are not deleted; the 21st returns 409.
    Behind the `sandbox-private-network` feature flag, off by default: while it is
    off, the `/v1/networks` routes and `private_network_id` return 403
    `feature_disabled`. No provider lists a private network capability in
    `GET /v1/providers` yet.

    Scope: `machines`.

    Args:
        body (MachineNetworkCreate): The body of `POST /v1/networks`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineNetwork]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: MachineNetworkCreate,
) -> Error | MachineNetwork | None:
    """Create a private network

     Makes a private network for machines of the key's project on one provider and
    one of the project's provider keys. A machine joins it at create, with
    `private_network_id` on `POST /v1/machines`. Every member runs on the
    network's provider with the network's provider key, in the network's project:
    a create from another project gets 404, and a route that names another key or
    provider gets no provider.

    - `modal`: I6PN. Modal has no network object: every I6PN machine in the same
      Modal workspace and region can reach the others, including machines Meadow
      did not create and machines of another project that stores a key for the
      same workspace. Meadow cannot narrow that, so a Modal network needs
      `accept_provider_wide_mesh: true`, and its `mesh_scope` is
      `provider_workspace`.
    - `daytona`: linked machines. The first member to run becomes the machine the
      others link to. A second member waits for it: its create fails while the
      first has not started. Daytona Linux only, no GPU.
    - `primeintellect`: a Prime Intellect network, made by this call. Meadow adds a
      member once it runs and lets every member reach every other on every port.

    A project holds at most 20 networks that are not deleted; the 21st returns 409.
    Behind the `sandbox-private-network` feature flag, off by default: while it is
    off, the `/v1/networks` routes and `private_network_id` return 403
    `feature_disabled`. No provider lists a private network capability in
    `GET /v1/providers` yet.

    Scope: `machines`.

    Args:
        body (MachineNetworkCreate): The body of `POST /v1/networks`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineNetwork
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
