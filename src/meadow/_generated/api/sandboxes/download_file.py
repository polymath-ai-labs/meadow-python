from http import HTTPStatus
from io import BytesIO
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.download_file_archive import DownloadFileArchive
from ...models.error import Error
from ...types import UNSET, File, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    path: str,
    archive: DownloadFileArchive | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["path"] = path

    json_archive: str | Unset = UNSET
    if not isinstance(archive, Unset):
        json_archive = archive.value

    params["archive"] = json_archive

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/files".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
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
    *,
    client: AuthenticatedClient | Client,
    path: str,
    archive: DownloadFileArchive | Unset = UNSET,
) -> Response[Error | File]:
    """ Read a file, or a directory as tar

     Without `archive`, returns the bytes of the file at `path`. With `archive=tar`,
    returns the directory at `path` as an uncompressed tar stream. Entries are
    relative to `path` and can start with `./`. A directory read without
    `archive=tar` returns 400.

    The content type is `application/octet-stream` in both cases. A tar response has
    no `content-length`.

    A sandbox runs code you may not trust. When you unpack a downloaded tar, refuse
    symlinks, hard links, and paths that leave the target directory.

    Scope: `sandboxes`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/project&archive=tar" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" | tar -xf - -C ./out
    ```

    Args:
        sandbox_id (str):
        path (str):
        archive (DownloadFileArchive | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        path=path,
        archive=archive,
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
    archive: DownloadFileArchive | Unset = UNSET,
) -> Error | File | None:
    """ Read a file, or a directory as tar

     Without `archive`, returns the bytes of the file at `path`. With `archive=tar`,
    returns the directory at `path` as an uncompressed tar stream. Entries are
    relative to `path` and can start with `./`. A directory read without
    `archive=tar` returns 400.

    The content type is `application/octet-stream` in both cases. A tar response has
    no `content-length`.

    A sandbox runs code you may not trust. When you unpack a downloaded tar, refuse
    symlinks, hard links, and paths that leave the target directory.

    Scope: `sandboxes`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/project&archive=tar" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" | tar -xf - -C ./out
    ```

    Args:
        sandbox_id (str):
        path (str):
        archive (DownloadFileArchive | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
     """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        path=path,
        archive=archive,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    archive: DownloadFileArchive | Unset = UNSET,
) -> Response[Error | File]:
    """ Read a file, or a directory as tar

     Without `archive`, returns the bytes of the file at `path`. With `archive=tar`,
    returns the directory at `path` as an uncompressed tar stream. Entries are
    relative to `path` and can start with `./`. A directory read without
    `archive=tar` returns 400.

    The content type is `application/octet-stream` in both cases. A tar response has
    no `content-length`.

    A sandbox runs code you may not trust. When you unpack a downloaded tar, refuse
    symlinks, hard links, and paths that leave the target directory.

    Scope: `sandboxes`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/project&archive=tar" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" | tar -xf - -C ./out
    ```

    Args:
        sandbox_id (str):
        path (str):
        archive (DownloadFileArchive | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | File]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        path=path,
        archive=archive,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    archive: DownloadFileArchive | Unset = UNSET,
) -> Error | File | None:
    """ Read a file, or a directory as tar

     Without `archive`, returns the bytes of the file at `path`. With `archive=tar`,
    returns the directory at `path` as an uncompressed tar stream. Entries are
    relative to `path` and can start with `./`. A directory read without
    `archive=tar` returns 400.

    The content type is `application/octet-stream` in both cases. A tar response has
    no `content-length`.

    A sandbox runs code you may not trust. When you unpack a downloaded tar, refuse
    symlinks, hard links, and paths that leave the target directory.

    Scope: `sandboxes`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files?path=/tmp/project&archive=tar" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" | tar -xf - -C ./out
    ```

    Args:
        sandbox_id (str):
        path (str):
        archive (DownloadFileArchive | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | File
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            path=path,
            archive=archive,
        )
    ).parsed
