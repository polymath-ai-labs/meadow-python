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
    recursive: bool | Unset = False,
    path: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["recursive"] = recursive

    params["path"] = path

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/sandboxes/{sandbox_id}/files".format(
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
    recursive: bool | Unset = False,
    path: str,
) -> Response[Any | Error]:
    """ Delete a file, a link or a directory

     Deletes what is at `path`. A file or a symbolic link goes at once. A directory
    needs `recursive=true`, and then everything inside it goes too. Without it, a
    directory returns 400 `is_a_directory`, even an empty one.

    A symbolic link is never followed. Deleting a link removes the link and leaves
    what it points to. A recursive delete removes the links inside the directory
    and leaves their targets.

    `path` must not be `/`, and `..` segments are refused, so a delete cannot climb
    out of the path you name. A recursive delete that fails part of the way through,
    for example on a file the sandbox's default user may not remove, returns 400
    `permission_denied` and may have removed some entries.

    Off by default, behind the `sandbox-file-ops` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops`. Meadow runs a short shell script in the
    sandbox, so the image needs `sh` and `rm`. A name with bytes that are not UTF-8
    cannot be sent in `path`: delete its parent directory, or use `exec`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X DELETE \\
      "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/project&recursive=true" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        recursive (bool | Unset):  Default: False.
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        recursive=recursive,
        path=path,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    recursive: bool | Unset = False,
    path: str,
) -> Any | Error | None:
    """ Delete a file, a link or a directory

     Deletes what is at `path`. A file or a symbolic link goes at once. A directory
    needs `recursive=true`, and then everything inside it goes too. Without it, a
    directory returns 400 `is_a_directory`, even an empty one.

    A symbolic link is never followed. Deleting a link removes the link and leaves
    what it points to. A recursive delete removes the links inside the directory
    and leaves their targets.

    `path` must not be `/`, and `..` segments are refused, so a delete cannot climb
    out of the path you name. A recursive delete that fails part of the way through,
    for example on a file the sandbox's default user may not remove, returns 400
    `permission_denied` and may have removed some entries.

    Off by default, behind the `sandbox-file-ops` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops`. Meadow runs a short shell script in the
    sandbox, so the image needs `sh` and `rm`. A name with bytes that are not UTF-8
    cannot be sent in `path`: delete its parent directory, or use `exec`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X DELETE \\
      "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/project&recursive=true" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        recursive (bool | Unset):  Default: False.
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        recursive=recursive,
        path=path,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    recursive: bool | Unset = False,
    path: str,
) -> Response[Any | Error]:
    """ Delete a file, a link or a directory

     Deletes what is at `path`. A file or a symbolic link goes at once. A directory
    needs `recursive=true`, and then everything inside it goes too. Without it, a
    directory returns 400 `is_a_directory`, even an empty one.

    A symbolic link is never followed. Deleting a link removes the link and leaves
    what it points to. A recursive delete removes the links inside the directory
    and leaves their targets.

    `path` must not be `/`, and `..` segments are refused, so a delete cannot climb
    out of the path you name. A recursive delete that fails part of the way through,
    for example on a file the sandbox's default user may not remove, returns 400
    `permission_denied` and may have removed some entries.

    Off by default, behind the `sandbox-file-ops` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops`. Meadow runs a short shell script in the
    sandbox, so the image needs `sh` and `rm`. A name with bytes that are not UTF-8
    cannot be sent in `path`: delete its parent directory, or use `exec`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X DELETE \\
      "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/project&recursive=true" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        recursive (bool | Unset):  Default: False.
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        recursive=recursive,
        path=path,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    recursive: bool | Unset = False,
    path: str,
) -> Any | Error | None:
    """ Delete a file, a link or a directory

     Deletes what is at `path`. A file or a symbolic link goes at once. A directory
    needs `recursive=true`, and then everything inside it goes too. Without it, a
    directory returns 400 `is_a_directory`, even an empty one.

    A symbolic link is never followed. Deleting a link removes the link and leaves
    what it points to. A recursive delete removes the links inside the directory
    and leaves their targets.

    `path` must not be `/`, and `..` segments are refused, so a delete cannot climb
    out of the path you name. A recursive delete that fails part of the way through,
    for example on a file the sandbox's default user may not remove, returns 400
    `permission_denied` and may have removed some entries.

    Off by default, behind the `sandbox-file-ops` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops`. Meadow runs a short shell script in the
    sandbox, so the image needs `sh` and `rm`. A name with bytes that are not UTF-8
    cannot be sent in `path`: delete its parent directory, or use `exec`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X DELETE \\
      "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/project&recursive=true" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        recursive (bool | Unset):  Default: False.
        path (str):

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
            recursive=recursive,
            path=path,
        )
    ).parsed
