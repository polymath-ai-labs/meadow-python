from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.file_list import FileList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    path: str,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["path"] = path

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/files/list".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | FileList:
    if response.status_code == 200:
        response_200 = FileList.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | FileList]:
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
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
) -> Response[Error | FileList]:
    """ List a directory

     Returns one page of the entries of the directory at `path`, hidden ones
    included, without `.` and `..`. Entries are sorted by the bytes of their names,
    so `-a` comes before `.b`, and `.b` before `a`.

    A page holds at most `limit` entries. When the directory has more, `has_more` is
    true and `next_cursor` is set: pass it as `cursor` to get the next page. A
    page is read when you ask for it, so an entry added or removed between two
    calls may be missed or seen once more.

    Each entry is read with `stat` and is not followed: a symbolic link is listed as
    `type: symlink` with its `link_target`. When `path` itself is a link to a
    directory, the directory it points to is listed.

    Off by default, behind the `sandbox-file-ops` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops`. Meadow runs a short shell script in the
    sandbox, so the image needs `sh`, `stat` and `od`.

    Scope: `sandboxes`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/list?path=/tmp/project&limit=100" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FileList]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        path=path,
        limit=limit,
        cursor=cursor,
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
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
) -> Error | FileList | None:
    """ List a directory

     Returns one page of the entries of the directory at `path`, hidden ones
    included, without `.` and `..`. Entries are sorted by the bytes of their names,
    so `-a` comes before `.b`, and `.b` before `a`.

    A page holds at most `limit` entries. When the directory has more, `has_more` is
    true and `next_cursor` is set: pass it as `cursor` to get the next page. A
    page is read when you ask for it, so an entry added or removed between two
    calls may be missed or seen once more.

    Each entry is read with `stat` and is not followed: a symbolic link is listed as
    `type: symlink` with its `link_target`. When `path` itself is a link to a
    directory, the directory it points to is listed.

    Off by default, behind the `sandbox-file-ops` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops`. Meadow runs a short shell script in the
    sandbox, so the image needs `sh`, `stat` and `od`.

    Scope: `sandboxes`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/list?path=/tmp/project&limit=100" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FileList
     """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        path=path,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
) -> Response[Error | FileList]:
    """ List a directory

     Returns one page of the entries of the directory at `path`, hidden ones
    included, without `.` and `..`. Entries are sorted by the bytes of their names,
    so `-a` comes before `.b`, and `.b` before `a`.

    A page holds at most `limit` entries. When the directory has more, `has_more` is
    true and `next_cursor` is set: pass it as `cursor` to get the next page. A
    page is read when you ask for it, so an entry added or removed between two
    calls may be missed or seen once more.

    Each entry is read with `stat` and is not followed: a symbolic link is listed as
    `type: symlink` with its `link_target`. When `path` itself is a link to a
    directory, the directory it points to is listed.

    Off by default, behind the `sandbox-file-ops` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops`. Meadow runs a short shell script in the
    sandbox, so the image needs `sh`, `stat` and `od`.

    Scope: `sandboxes`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/list?path=/tmp/project&limit=100" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FileList]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        path=path,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    limit: int | Unset = 100,
    cursor: str | Unset = UNSET,
) -> Error | FileList | None:
    """ List a directory

     Returns one page of the entries of the directory at `path`, hidden ones
    included, without `.` and `..`. Entries are sorted by the bytes of their names,
    so `-a` comes before `.b`, and `.b` before `a`.

    A page holds at most `limit` entries. When the directory has more, `has_more` is
    true and `next_cursor` is set: pass it as `cursor` to get the next page. A
    page is read when you ask for it, so an entry added or removed between two
    calls may be missed or seen once more.

    Each entry is read with `stat` and is not followed: a symbolic link is listed as
    `type: symlink` with its `link_target`. When `path` itself is a link to a
    directory, the directory it points to is listed.

    Off by default, behind the `sandbox-file-ops` feature flag. While it is off for
    your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops`. Meadow runs a short shell script in the
    sandbox, so the image needs `sh`, `stat` and `od`.

    Scope: `sandboxes`.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/list?path=/tmp/project&limit=100" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        limit (int | Unset):  Default: 100.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FileList
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            path=path,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
