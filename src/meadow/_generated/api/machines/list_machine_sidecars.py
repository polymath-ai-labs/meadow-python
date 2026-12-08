from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_sidecar_list import MachineSidecarList
from ...types import Response


def _get_kwargs(
    machine_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/machines/{machine_id}/sidecars".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineSidecarList:
    if response.status_code == 200:
        response_200 = MachineSidecarList.from_dict(response.json())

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
) -> Response[Error | MachineSidecarList]:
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
) -> Response[Error | MachineSidecarList]:
    """List a machine's sidecars

     Returns the sidecars the machine declared in `sidecars` at create, in that order,
    with the state Modal reports for each: `running`, `terminated` (with its exit
    code when Modal has one) or `not_started`. `relay` names the sidecar that
    carries the main container's outbound TCP/443 traffic (`proxy_traffic_via_sidecar`)
    and says whether it runs. While it does not run, that traffic fails.

    A machine with no sidecars returns 404. The machine must be `running`.

    Off by default, behind the `modal-sidecars` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineSidecarList]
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
) -> Error | MachineSidecarList | None:
    """List a machine's sidecars

     Returns the sidecars the machine declared in `sidecars` at create, in that order,
    with the state Modal reports for each: `running`, `terminated` (with its exit
    code when Modal has one) or `not_started`. `relay` names the sidecar that
    carries the main container's outbound TCP/443 traffic (`proxy_traffic_via_sidecar`)
    and says whether it runs. While it does not run, that traffic fails.

    A machine with no sidecars returns 404. The machine must be `running`.

    Off by default, behind the `modal-sidecars` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineSidecarList
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | MachineSidecarList]:
    """List a machine's sidecars

     Returns the sidecars the machine declared in `sidecars` at create, in that order,
    with the state Modal reports for each: `running`, `terminated` (with its exit
    code when Modal has one) or `not_started`. `relay` names the sidecar that
    carries the main container's outbound TCP/443 traffic (`proxy_traffic_via_sidecar`)
    and says whether it runs. While it does not run, that traffic fails.

    A machine with no sidecars returns 404. The machine must be `running`.

    Off by default, behind the `modal-sidecars` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineSidecarList]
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
) -> Error | MachineSidecarList | None:
    """List a machine's sidecars

     Returns the sidecars the machine declared in `sidecars` at create, in that order,
    with the state Modal reports for each: `running`, `terminated` (with its exit
    code when Modal has one) or `not_started`. `relay` names the sidecar that
    carries the main container's outbound TCP/443 traffic (`proxy_traffic_via_sidecar`)
    and says whether it runs. While it does not run, that traffic fails.

    A machine with no sidecars returns 404. The machine must be `running`.

    Off by default, behind the `modal-sidecars` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineSidecarList
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
        )
    ).parsed
