from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    path: str,
    to: str,
    overwrite: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["path"] = path

    params["to"] = to

    params["overwrite"] = overwrite

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/files/move".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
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
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    to: str,
    overwrite: bool | Unset = False,
) -> Response[Any | Error]:
    """ Move or rename a path

     Moves the file, link or directory at `path` to `to`, creating the parent
    directories of `to` first. A symbolic link is moved as a link; what it points to
    does not move. `to` names the new path itself: it is never read as a directory
    to move into.

    When something is already at `to`, the move returns 400 `path_exists`, unless
    `overwrite=true` and it is a file or a link. A directory at `to` is never
    replaced and returns 400 `is_a_directory`. No body.

    Off by default, behind the `sandbox-file-ops` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops`. Meadow runs a short shell script in the
    sandbox, so the image needs `sh`, `mkdir` and `mv`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST \\
      "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/move?path=/tmp/out/report.txt&to=/tmp/archive/rep
    ort.txt" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        to (str):
        overwrite (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        path=path,
        to=to,
        overwrite=overwrite,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    to: str,
    overwrite: bool | Unset = False,
) -> Any | Error | None:
    """ Move or rename a path

     Moves the file, link or directory at `path` to `to`, creating the parent
    directories of `to` first. A symbolic link is moved as a link; what it points to
    does not move. `to` names the new path itself: it is never read as a directory
    to move into.

    When something is already at `to`, the move returns 400 `path_exists`, unless
    `overwrite=true` and it is a file or a link. A directory at `to` is never
    replaced and returns 400 `is_a_directory`. No body.

    Off by default, behind the `sandbox-file-ops` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops`. Meadow runs a short shell script in the
    sandbox, so the image needs `sh`, `mkdir` and `mv`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST \\
      "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/move?path=/tmp/out/report.txt&to=/tmp/archive/rep
    ort.txt" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        to (str):
        overwrite (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        path=path,
        to=to,
        overwrite=overwrite,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    to: str,
    overwrite: bool | Unset = False,
) -> Response[Any | Error]:
    """ Move or rename a path

     Moves the file, link or directory at `path` to `to`, creating the parent
    directories of `to` first. A symbolic link is moved as a link; what it points to
    does not move. `to` names the new path itself: it is never read as a directory
    to move into.

    When something is already at `to`, the move returns 400 `path_exists`, unless
    `overwrite=true` and it is a file or a link. A directory at `to` is never
    replaced and returns 400 `is_a_directory`. No body.

    Off by default, behind the `sandbox-file-ops` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops`. Meadow runs a short shell script in the
    sandbox, so the image needs `sh`, `mkdir` and `mv`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST \\
      "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/move?path=/tmp/out/report.txt&to=/tmp/archive/rep
    ort.txt" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        to (str):
        overwrite (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        path=path,
        to=to,
        overwrite=overwrite,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    to: str,
    overwrite: bool | Unset = False,
) -> Any | Error | None:
    """ Move or rename a path

     Moves the file, link or directory at `path` to `to`, creating the parent
    directories of `to` first. A symbolic link is moved as a link; what it points to
    does not move. `to` names the new path itself: it is never read as a directory
    to move into.

    When something is already at `to`, the move returns 400 `path_exists`, unless
    `overwrite=true` and it is a file or a link. A directory at `to` is never
    replaced and returns 400 `is_a_directory`. No body.

    Off by default, behind the `sandbox-file-ops` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops`. Meadow runs a short shell script in the
    sandbox, so the image needs `sh`, `mkdir` and `mv`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST \\
      "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/move?path=/tmp/out/report.txt&to=/tmp/archive/rep
    ort.txt" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        to (str):
        overwrite (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            path=path,
            to=to,
            overwrite=overwrite,
        )
    ).parsed
