from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, Response


def _get_kwargs(
    machine_id: str,
    *,
    path: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["path"] = path

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/machines/{machine_id}/mounts".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
        "params": params,
    }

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
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
) -> Response[Any | Error]:
    """Unmount a folder mounted into a running machine

     Removes the mount at `path` in a `running` machine: a mount made with
    `POST /v1/machines/{machine_id}/mounts` or a create's `snapshot_mounts`. What
    was written under the mount is lost. Only Modal unmounts; a machine on another
    provider returns 400 `unsupported`. A machine that is not `running` returns 409.

    Off by default, behind the `modal-runtime-mount` feature flag. While it is off
    this returns 403 `feature_disabled`.

    Scope: `machines`.

    Args:
        machine_id (str):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        path=path,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
) -> Any | Error | None:
    """Unmount a folder mounted into a running machine

     Removes the mount at `path` in a `running` machine: a mount made with
    `POST /v1/machines/{machine_id}/mounts` or a create's `snapshot_mounts`. What
    was written under the mount is lost. Only Modal unmounts; a machine on another
    provider returns 400 `unsupported`. A machine that is not `running` returns 409.

    Off by default, behind the `modal-runtime-mount` feature flag. While it is off
    this returns 403 `feature_disabled`.

    Scope: `machines`.

    Args:
        machine_id (str):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        path=path,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
) -> Response[Any | Error]:
    """Unmount a folder mounted into a running machine

     Removes the mount at `path` in a `running` machine: a mount made with
    `POST /v1/machines/{machine_id}/mounts` or a create's `snapshot_mounts`. What
    was written under the mount is lost. Only Modal unmounts; a machine on another
    provider returns 400 `unsupported`. A machine that is not `running` returns 409.

    Off by default, behind the `modal-runtime-mount` feature flag. While it is off
    this returns 403 `feature_disabled`.

    Scope: `machines`.

    Args:
        machine_id (str):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        path=path,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
) -> Any | Error | None:
    """Unmount a folder mounted into a running machine

     Removes the mount at `path` in a `running` machine: a mount made with
    `POST /v1/machines/{machine_id}/mounts` or a create's `snapshot_mounts`. What
    was written under the mount is lost. Only Modal unmounts; a machine on another
    provider returns 400 `unsupported`. A machine that is not `running` returns 409.

    Off by default, behind the `modal-runtime-mount` feature flag. While it is off
    this returns 403 `feature_disabled`.

    Scope: `machines`.

    Args:
        machine_id (str):
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            path=path,
        )
    ).parsed
