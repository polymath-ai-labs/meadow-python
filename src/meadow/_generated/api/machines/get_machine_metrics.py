import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_metrics import MachineMetrics
from ...types import UNSET, Response, Unset


def _get_kwargs(
    machine_id: str,
    *,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
    cached_only: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_start: str | Unset = UNSET
    if not isinstance(start, Unset):
        json_start = start.isoformat()
    params["start"] = json_start

    json_end: str | Unset = UNSET
    if not isinstance(end, Unset):
        json_end = end.isoformat()
    params["end"] = json_end

    params["cached_only"] = cached_only

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/machines/{machine_id}/metrics".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineMetrics:
    if response.status_code == 200:
        response_200 = MachineMetrics.from_dict(response.json())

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
) -> Response[Error | MachineMetrics]:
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
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
    cached_only: bool | Unset = False,
) -> Response[Error | MachineMetrics]:
    """Read a running machine's CPU, memory and disk use

     Returns one current sample of the machine's CPU, memory and disk use. `source`
    says where it came from:

    - `provider`: the provider's own metrics call (E2B's metrics endpoint or its
      in-machine `envd` daemon).
    - `guest`: Meadow runs a short read-only script in the machine that reads the
      cgroup and `/proc` files and `df /`, and takes two CPU readings one second
      apart, so the call takes a little over a second. A container reports its own
      cgroup limits; a VM reports the whole VM.

    A figure Meadow cannot work out is `null`. Reading metrics does not count as
    activity for `idle_timeout_seconds`.

    Meadow answers on any Linux machine. It was tested live only on the configurations
    where `GET /v1/providers` lists the `metrics` capability. A macOS machine returns 400
    `unsupported` with `details.capability: metrics`. A paused or ended machine
    returns 409.

    Off by default, behind the `sandbox-metrics` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-metrics`, a create that asks for the `metrics`
    capability returns the same 403, and `GET /v1/providers` lists no `metrics`.

    Extended metrics (`start`, `end`, `samples`, `memory.cache_bytes`, `oom_kills`
    and E2B `envd` live stats) sit behind `sandbox-metrics-extended` (default off).
    Sending `start` or `end` while that flag is off returns 403 `feature_disabled`.

    Read-only advisory memory and disk pressure (`resource_pressure`) sits behind
    `machine-resource-pressure-advisory` (default off). Phase 1 evaluates native
    E2B control-plane metrics only and never triggers outbound alerts, resizes,
    guest script fallbacks, or automatic shutdowns. Pass `cached_only=true` to read
    only cached control-plane state without calling the provider or executing any
    script inside the machine.

    Scope: `machines`. A dashboard session needs the viewer role on the project, the
    same as `GET /v1/machines/{machine_id}`.

    Args:
        machine_id (str):
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):
        cached_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineMetrics]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        start=start,
        end=end,
        cached_only=cached_only,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
    cached_only: bool | Unset = False,
) -> Error | MachineMetrics | None:
    """Read a running machine's CPU, memory and disk use

     Returns one current sample of the machine's CPU, memory and disk use. `source`
    says where it came from:

    - `provider`: the provider's own metrics call (E2B's metrics endpoint or its
      in-machine `envd` daemon).
    - `guest`: Meadow runs a short read-only script in the machine that reads the
      cgroup and `/proc` files and `df /`, and takes two CPU readings one second
      apart, so the call takes a little over a second. A container reports its own
      cgroup limits; a VM reports the whole VM.

    A figure Meadow cannot work out is `null`. Reading metrics does not count as
    activity for `idle_timeout_seconds`.

    Meadow answers on any Linux machine. It was tested live only on the configurations
    where `GET /v1/providers` lists the `metrics` capability. A macOS machine returns 400
    `unsupported` with `details.capability: metrics`. A paused or ended machine
    returns 409.

    Off by default, behind the `sandbox-metrics` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-metrics`, a create that asks for the `metrics`
    capability returns the same 403, and `GET /v1/providers` lists no `metrics`.

    Extended metrics (`start`, `end`, `samples`, `memory.cache_bytes`, `oom_kills`
    and E2B `envd` live stats) sit behind `sandbox-metrics-extended` (default off).
    Sending `start` or `end` while that flag is off returns 403 `feature_disabled`.

    Read-only advisory memory and disk pressure (`resource_pressure`) sits behind
    `machine-resource-pressure-advisory` (default off). Phase 1 evaluates native
    E2B control-plane metrics only and never triggers outbound alerts, resizes,
    guest script fallbacks, or automatic shutdowns. Pass `cached_only=true` to read
    only cached control-plane state without calling the provider or executing any
    script inside the machine.

    Scope: `machines`. A dashboard session needs the viewer role on the project, the
    same as `GET /v1/machines/{machine_id}`.

    Args:
        machine_id (str):
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):
        cached_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineMetrics
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        start=start,
        end=end,
        cached_only=cached_only,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
    cached_only: bool | Unset = False,
) -> Response[Error | MachineMetrics]:
    """Read a running machine's CPU, memory and disk use

     Returns one current sample of the machine's CPU, memory and disk use. `source`
    says where it came from:

    - `provider`: the provider's own metrics call (E2B's metrics endpoint or its
      in-machine `envd` daemon).
    - `guest`: Meadow runs a short read-only script in the machine that reads the
      cgroup and `/proc` files and `df /`, and takes two CPU readings one second
      apart, so the call takes a little over a second. A container reports its own
      cgroup limits; a VM reports the whole VM.

    A figure Meadow cannot work out is `null`. Reading metrics does not count as
    activity for `idle_timeout_seconds`.

    Meadow answers on any Linux machine. It was tested live only on the configurations
    where `GET /v1/providers` lists the `metrics` capability. A macOS machine returns 400
    `unsupported` with `details.capability: metrics`. A paused or ended machine
    returns 409.

    Off by default, behind the `sandbox-metrics` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-metrics`, a create that asks for the `metrics`
    capability returns the same 403, and `GET /v1/providers` lists no `metrics`.

    Extended metrics (`start`, `end`, `samples`, `memory.cache_bytes`, `oom_kills`
    and E2B `envd` live stats) sit behind `sandbox-metrics-extended` (default off).
    Sending `start` or `end` while that flag is off returns 403 `feature_disabled`.

    Read-only advisory memory and disk pressure (`resource_pressure`) sits behind
    `machine-resource-pressure-advisory` (default off). Phase 1 evaluates native
    E2B control-plane metrics only and never triggers outbound alerts, resizes,
    guest script fallbacks, or automatic shutdowns. Pass `cached_only=true` to read
    only cached control-plane state without calling the provider or executing any
    script inside the machine.

    Scope: `machines`. A dashboard session needs the viewer role on the project, the
    same as `GET /v1/machines/{machine_id}`.

    Args:
        machine_id (str):
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):
        cached_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineMetrics]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        start=start,
        end=end,
        cached_only=cached_only,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
    cached_only: bool | Unset = False,
) -> Error | MachineMetrics | None:
    """Read a running machine's CPU, memory and disk use

     Returns one current sample of the machine's CPU, memory and disk use. `source`
    says where it came from:

    - `provider`: the provider's own metrics call (E2B's metrics endpoint or its
      in-machine `envd` daemon).
    - `guest`: Meadow runs a short read-only script in the machine that reads the
      cgroup and `/proc` files and `df /`, and takes two CPU readings one second
      apart, so the call takes a little over a second. A container reports its own
      cgroup limits; a VM reports the whole VM.

    A figure Meadow cannot work out is `null`. Reading metrics does not count as
    activity for `idle_timeout_seconds`.

    Meadow answers on any Linux machine. It was tested live only on the configurations
    where `GET /v1/providers` lists the `metrics` capability. A macOS machine returns 400
    `unsupported` with `details.capability: metrics`. A paused or ended machine
    returns 409.

    Off by default, behind the `sandbox-metrics` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-metrics`, a create that asks for the `metrics`
    capability returns the same 403, and `GET /v1/providers` lists no `metrics`.

    Extended metrics (`start`, `end`, `samples`, `memory.cache_bytes`, `oom_kills`
    and E2B `envd` live stats) sit behind `sandbox-metrics-extended` (default off).
    Sending `start` or `end` while that flag is off returns 403 `feature_disabled`.

    Read-only advisory memory and disk pressure (`resource_pressure`) sits behind
    `machine-resource-pressure-advisory` (default off). Phase 1 evaluates native
    E2B control-plane metrics only and never triggers outbound alerts, resizes,
    guest script fallbacks, or automatic shutdowns. Pass `cached_only=true` to read
    only cached control-plane state without calling the provider or executing any
    script inside the machine.

    Scope: `machines`. A dashboard session needs the viewer role on the project, the
    same as `GET /v1/machines/{machine_id}`.

    Args:
        machine_id (str):
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):
        cached_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineMetrics
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            start=start,
            end=end,
            cached_only=cached_only,
        )
    ).parsed
