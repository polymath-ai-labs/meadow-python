from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_connection import MachineConnection
from ...models.machine_connection_create import MachineConnectionCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    machine_id: str,
    *,
    body: MachineConnectionCreate | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/connections".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineConnection:
    if response.status_code == 201:
        response_201 = MachineConnection.from_dict(response.json())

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
) -> Response[Error | MachineConnection]:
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
    body: MachineConnectionCreate | Unset = UNSET,
) -> Response[Error | MachineConnection]:
    """Create an authenticated machine connection grant

     Preview: creates a short-lived connection grant for a running machine. Off by
    default behind the feature flag `machine-connections`. Without it, this returns
    403 `feature_disabled`.

    Meadow selects the best available transport for the machine's provider:

    - `native_ssh` (Tier 1): returns the native SSH target for providers with native
      SSH (`daytona`, `modal`, `instabox`, `munito`) when the machine has SSH enabled
      and `prefer_relay` is not set. `host_key` is included only when the provider
      returns a full SSH host public key (`modal`, and `munito` when returned);
      `instabox` returns only `host_key_fingerprint`, and `daytona` omits both.
      `meadow code open` requires a verified full `host_key` and refuses unpinned
      targets. Native SSH errors are returned directly instead of falling through to
      the relay.
    - `websocket_relay` (Tier 2, Preview): issues distinct single-use 60-second
      grants for the client and guest legs on the binary SSH WebSocket relay. Grants
      are stored only as SHA-256 hashes, never logged, and must be sent inside TLS
      headers or the first WebSocket frame, never in URLs. Traffic requires an active
      guest relay peer redeeming the guest grant on the same instance.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineConnectionCreate | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineConnection]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineConnectionCreate | Unset = UNSET,
) -> Error | MachineConnection | None:
    """Create an authenticated machine connection grant

     Preview: creates a short-lived connection grant for a running machine. Off by
    default behind the feature flag `machine-connections`. Without it, this returns
    403 `feature_disabled`.

    Meadow selects the best available transport for the machine's provider:

    - `native_ssh` (Tier 1): returns the native SSH target for providers with native
      SSH (`daytona`, `modal`, `instabox`, `munito`) when the machine has SSH enabled
      and `prefer_relay` is not set. `host_key` is included only when the provider
      returns a full SSH host public key (`modal`, and `munito` when returned);
      `instabox` returns only `host_key_fingerprint`, and `daytona` omits both.
      `meadow code open` requires a verified full `host_key` and refuses unpinned
      targets. Native SSH errors are returned directly instead of falling through to
      the relay.
    - `websocket_relay` (Tier 2, Preview): issues distinct single-use 60-second
      grants for the client and guest legs on the binary SSH WebSocket relay. Grants
      are stored only as SHA-256 hashes, never logged, and must be sent inside TLS
      headers or the first WebSocket frame, never in URLs. Traffic requires an active
      guest relay peer redeeming the guest grant on the same instance.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineConnectionCreate | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineConnection
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineConnectionCreate | Unset = UNSET,
) -> Response[Error | MachineConnection]:
    """Create an authenticated machine connection grant

     Preview: creates a short-lived connection grant for a running machine. Off by
    default behind the feature flag `machine-connections`. Without it, this returns
    403 `feature_disabled`.

    Meadow selects the best available transport for the machine's provider:

    - `native_ssh` (Tier 1): returns the native SSH target for providers with native
      SSH (`daytona`, `modal`, `instabox`, `munito`) when the machine has SSH enabled
      and `prefer_relay` is not set. `host_key` is included only when the provider
      returns a full SSH host public key (`modal`, and `munito` when returned);
      `instabox` returns only `host_key_fingerprint`, and `daytona` omits both.
      `meadow code open` requires a verified full `host_key` and refuses unpinned
      targets. Native SSH errors are returned directly instead of falling through to
      the relay.
    - `websocket_relay` (Tier 2, Preview): issues distinct single-use 60-second
      grants for the client and guest legs on the binary SSH WebSocket relay. Grants
      are stored only as SHA-256 hashes, never logged, and must be sent inside TLS
      headers or the first WebSocket frame, never in URLs. Traffic requires an active
      guest relay peer redeeming the guest grant on the same instance.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineConnectionCreate | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineConnection]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineConnectionCreate | Unset = UNSET,
) -> Error | MachineConnection | None:
    """Create an authenticated machine connection grant

     Preview: creates a short-lived connection grant for a running machine. Off by
    default behind the feature flag `machine-connections`. Without it, this returns
    403 `feature_disabled`.

    Meadow selects the best available transport for the machine's provider:

    - `native_ssh` (Tier 1): returns the native SSH target for providers with native
      SSH (`daytona`, `modal`, `instabox`, `munito`) when the machine has SSH enabled
      and `prefer_relay` is not set. `host_key` is included only when the provider
      returns a full SSH host public key (`modal`, and `munito` when returned);
      `instabox` returns only `host_key_fingerprint`, and `daytona` omits both.
      `meadow code open` requires a verified full `host_key` and refuses unpinned
      targets. Native SSH errors are returned directly instead of falling through to
      the relay.
    - `websocket_relay` (Tier 2, Preview): issues distinct single-use 60-second
      grants for the client and guest legs on the binary SSH WebSocket relay. Grants
      are stored only as SHA-256 hashes, never logged, and must be sent inside TLS
      headers or the first WebSocket frame, never in URLs. Traffic requires an active
      guest relay peer redeeming the guest grant on the same instance.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineConnectionCreate | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineConnection
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            body=body,
        )
    ).parsed
