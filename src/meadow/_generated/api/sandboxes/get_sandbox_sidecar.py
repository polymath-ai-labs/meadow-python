from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.sandbox_sidecar import SandboxSidecar
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    sidecar_name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/sidecars/{sidecar_name}".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
            sidecar_name=quote(str(sidecar_name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SandboxSidecar:
    if response.status_code == 200:
        response_200 = SandboxSidecar.from_dict(response.json())

        return response_200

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
) -> Response[Error | SandboxSidecar]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sandbox_id: str,
    sidecar_name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SandboxSidecar]:
    """Get one sidecar

     Returns one sidecar the sandbox declared, with its state at Modal. A name the
    sandbox did not declare returns 404, also when another sandbox has a sidecar of
    that name. Behind the `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        sidecar_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SandboxSidecar]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        sidecar_name=sidecar_name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    sidecar_name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SandboxSidecar | None:
    """Get one sidecar

     Returns one sidecar the sandbox declared, with its state at Modal. A name the
    sandbox did not declare returns 404, also when another sandbox has a sidecar of
    that name. Behind the `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        sidecar_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SandboxSidecar
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        sidecar_name=sidecar_name,
        client=client,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    sidecar_name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | SandboxSidecar]:
    """Get one sidecar

     Returns one sidecar the sandbox declared, with its state at Modal. A name the
    sandbox did not declare returns 404, also when another sandbox has a sidecar of
    that name. Behind the `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        sidecar_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SandboxSidecar]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        sidecar_name=sidecar_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    sidecar_name: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | SandboxSidecar | None:
    """Get one sidecar

     Returns one sidecar the sandbox declared, with its state at Modal. A name the
    sandbox did not declare returns 404, also when another sandbox has a sidecar of
    that name. Behind the `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        sidecar_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SandboxSidecar
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            sidecar_name=sidecar_name,
            client=client,
        )
    ).parsed
