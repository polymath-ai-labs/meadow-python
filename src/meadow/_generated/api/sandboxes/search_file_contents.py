from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.file_content_search_result import FileContentSearchResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    path: str,
    query: str,
    limit: int | Unset = 100,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["path"] = path

    params["query"] = query

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/files/search".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | FileContentSearchResult:
    if response.status_code == 200:
        response_200 = FileContentSearchResult.from_dict(response.json())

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
) -> Response[Error | FileContentSearchResult]:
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
    query: str,
    limit: int | Unset = 100,
) -> Response[Error | FileContentSearchResult]:
    """ Find files that contain a string

     Returns the regular files under the directory `path` whose content holds
    `query`, sorted by the bytes of their paths. The search never follows a
    symbolic link, stays on the file system of `path`, and skips files over 10 MiB.
    It stops once its answer reaches 1 MiB of paths. `has_more` is true when more
    files may match: the limit was reached, or the answer reached that bound. There
    is no cursor: search a narrower directory to see more.

    Off by default, behind the `sandbox-file-ops-extras` feature flag. While it is
    off for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops-extras`. Meadow runs a short shell script in
    the sandbox, so the image needs `sh`, `find`, `grep`, `head` and `od`.

    Scope: `sandboxes`.

    ```bash
    curl -sS
    "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/search?path=/tmp/project&query=TODO&limit=50" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        query (str):
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FileContentSearchResult]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        path=path,
        query=query,
        limit=limit,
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
    query: str,
    limit: int | Unset = 100,
) -> Error | FileContentSearchResult | None:
    """ Find files that contain a string

     Returns the regular files under the directory `path` whose content holds
    `query`, sorted by the bytes of their paths. The search never follows a
    symbolic link, stays on the file system of `path`, and skips files over 10 MiB.
    It stops once its answer reaches 1 MiB of paths. `has_more` is true when more
    files may match: the limit was reached, or the answer reached that bound. There
    is no cursor: search a narrower directory to see more.

    Off by default, behind the `sandbox-file-ops-extras` feature flag. While it is
    off for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops-extras`. Meadow runs a short shell script in
    the sandbox, so the image needs `sh`, `find`, `grep`, `head` and `od`.

    Scope: `sandboxes`.

    ```bash
    curl -sS
    "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/search?path=/tmp/project&query=TODO&limit=50" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        query (str):
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FileContentSearchResult
     """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        path=path,
        query=query,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    query: str,
    limit: int | Unset = 100,
) -> Response[Error | FileContentSearchResult]:
    """ Find files that contain a string

     Returns the regular files under the directory `path` whose content holds
    `query`, sorted by the bytes of their paths. The search never follows a
    symbolic link, stays on the file system of `path`, and skips files over 10 MiB.
    It stops once its answer reaches 1 MiB of paths. `has_more` is true when more
    files may match: the limit was reached, or the answer reached that bound. There
    is no cursor: search a narrower directory to see more.

    Off by default, behind the `sandbox-file-ops-extras` feature flag. While it is
    off for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops-extras`. Meadow runs a short shell script in
    the sandbox, so the image needs `sh`, `find`, `grep`, `head` and `od`.

    Scope: `sandboxes`.

    ```bash
    curl -sS
    "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/search?path=/tmp/project&query=TODO&limit=50" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        query (str):
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FileContentSearchResult]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        path=path,
        query=query,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    query: str,
    limit: int | Unset = 100,
) -> Error | FileContentSearchResult | None:
    """ Find files that contain a string

     Returns the regular files under the directory `path` whose content holds
    `query`, sorted by the bytes of their paths. The search never follows a
    symbolic link, stays on the file system of `path`, and skips files over 10 MiB.
    It stops once its answer reaches 1 MiB of paths. `has_more` is true when more
    files may match: the limit was reached, or the answer reached that bound. There
    is no cursor: search a narrower directory to see more.

    Off by default, behind the `sandbox-file-ops-extras` feature flag. While it is
    off for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-ops-extras`. Meadow runs a short shell script in
    the sandbox, so the image needs `sh`, `find`, `grep`, `head` and `od`.

    Scope: `sandboxes`.

    ```bash
    curl -sS
    "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/search?path=/tmp/project&query=TODO&limit=50" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        query (str):
        limit (int | Unset):  Default: 100.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FileContentSearchResult
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            path=path,
            query=query,
            limit=limit,
        )
    ).parsed
