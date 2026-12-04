from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, File, Response


def _get_kwargs(
    sandbox_id: str,
    sidecar_name: str,
    *,
    body: File,
    path: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["path"] = path

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/sandboxes/{sandbox_id}/sidecars/{sidecar_name}/files".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
            sidecar_name=quote(str(sidecar_name), safe=""),
        ),
        "params": params,
    }

    _kwargs["content"] = body.payload
    headers["Content-Type"] = "application/octet-stream"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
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
    body: File,
    path: str,
) -> Response[Any | Error]:
    """Write a file in a sidecar

     Writes the request body to the file at `path` in one declared sidecar, replacing
    what is there. The body is at most 16 MiB; a larger one returns 413. Behind the
    `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        sidecar_name (str):
        path (str):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        sidecar_name=sidecar_name,
        body=body,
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
    body: File,
    path: str,
) -> Any | Error | None:
    """Write a file in a sidecar

     Writes the request body to the file at `path` in one declared sidecar, replacing
    what is there. The body is at most 16 MiB; a larger one returns 413. Behind the
    `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        sidecar_name (str):
        path (str):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        sidecar_name=sidecar_name,
        client=client,
        body=body,
        path=path,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    sidecar_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    path: str,
) -> Response[Any | Error]:
    """Write a file in a sidecar

     Writes the request body to the file at `path` in one declared sidecar, replacing
    what is there. The body is at most 16 MiB; a larger one returns 413. Behind the
    `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        sidecar_name (str):
        path (str):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        sidecar_name=sidecar_name,
        body=body,
        path=path,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    sidecar_name: str,
    *,
    client: AuthenticatedClient | Client,
    body: File,
    path: str,
) -> Any | Error | None:
    """Write a file in a sidecar

     Writes the request body to the file at `path` in one declared sidecar, replacing
    what is there. The body is at most 16 MiB; a larger one returns 413. Behind the
    `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        sidecar_name (str):
        path (str):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            sidecar_name=sidecar_name,
            client=client,
            body=body,
            path=path,
        )
    ).parsed
