from http import HTTPStatus
from io import BytesIO
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, File, Response


def _get_kwargs(
    sandbox_id: str,
    sidecar_name: str,
    *,
    path: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["path"] = path

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/sidecars/{sidecar_name}/files".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
            sidecar_name=quote(str(sidecar_name), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | File:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | File]:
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
    path: str,
) -> Response[Error | File]:
    """Read a file from a sidecar

     Returns the bytes of the file at `path` in one declared sidecar. A file larger
    than 16 MiB returns 400. Behind the `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        sidecar_name (str):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        sidecar_name=sidecar_name,
        path=path,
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
    path: str,
) -> Error | File | None:
    """Read a file from a sidecar

     Returns the bytes of the file at `path` in one declared sidecar. A file larger
    than 16 MiB returns 400. Behind the `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        sidecar_name (str):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        sidecar_name=sidecar_name,
        client=client,
        path=path,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    sidecar_name: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
) -> Response[Error | File]:
    """Read a file from a sidecar

     Returns the bytes of the file at `path` in one declared sidecar. A file larger
    than 16 MiB returns 400. Behind the `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        sidecar_name (str):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        sidecar_name=sidecar_name,
        path=path,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    sidecar_name: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
) -> Error | File | None:
    """Read a file from a sidecar

     Returns the bytes of the file at `path` in one declared sidecar. A file larger
    than 16 MiB returns 400. Behind the `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        sidecar_name (str):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            sidecar_name=sidecar_name,
            client=client,
            path=path,
        )
    ).parsed
