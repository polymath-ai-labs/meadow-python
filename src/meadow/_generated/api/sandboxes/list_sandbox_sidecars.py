from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.sandbox_sidecar_list import SandboxSidecarList
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/sidecars".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SandboxSidecarList:
    if response.status_code == 200:
        response_200 = SandboxSidecarList.from_dict(response.json())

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
) -> Response[Error | SandboxSidecarList]:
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
) -> Response[Error | SandboxSidecarList]:
    """List a sandbox's sidecars

     Returns the sidecars the sandbox declared in `sidecars` at create, in that order,
    with the state Modal reports for each: `running`, `terminated` (with its exit
    code when Modal has one) or `not_started`. `relay` names the sidecar that
    carries the main container's outbound TCP/443 traffic (`proxy_traffic_via_sidecar`)
    and says whether it runs. While it does not run, that traffic fails.

    A sandbox with no sidecars returns 404. The sandbox must be `running`.

    Off by default, behind the `modal-sidecars` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SandboxSidecarList]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SandboxSidecarList | None:
    """List a sandbox's sidecars

     Returns the sidecars the sandbox declared in `sidecars` at create, in that order,
    with the state Modal reports for each: `running`, `terminated` (with its exit
    code when Modal has one) or `not_started`. `relay` names the sidecar that
    carries the main container's outbound TCP/443 traffic (`proxy_traffic_via_sidecar`)
    and says whether it runs. While it does not run, that traffic fails.

    A sandbox with no sidecars returns 404. The sandbox must be `running`.

    Off by default, behind the `modal-sidecars` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SandboxSidecarList
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SandboxSidecarList]:
    """List a sandbox's sidecars

     Returns the sidecars the sandbox declared in `sidecars` at create, in that order,
    with the state Modal reports for each: `running`, `terminated` (with its exit
    code when Modal has one) or `not_started`. `relay` names the sidecar that
    carries the main container's outbound TCP/443 traffic (`proxy_traffic_via_sidecar`)
    and says whether it runs. While it does not run, that traffic fails.

    A sandbox with no sidecars returns 404. The sandbox must be `running`.

    Off by default, behind the `modal-sidecars` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SandboxSidecarList]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SandboxSidecarList | None:
    """List a sandbox's sidecars

     Returns the sidecars the sandbox declared in `sidecars` at create, in that order,
    with the state Modal reports for each: `running`, `terminated` (with its exit
    code when Modal has one) or `not_started`. `relay` names the sidecar that
    carries the main container's outbound TCP/443 traffic (`proxy_traffic_via_sidecar`)
    and says whether it runs. While it does not run, that traffic fails.

    A sandbox with no sidecars returns 404. The sandbox must be `running`.

    Off by default, behind the `modal-sidecars` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SandboxSidecarList
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
        )
    ).parsed
