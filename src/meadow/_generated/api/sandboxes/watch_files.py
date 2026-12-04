from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    path: str,
    idle_timeout_seconds: int | Unset = 300,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["path"] = path

    params["idle_timeout_seconds"] = idle_timeout_seconds

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/files/watch".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | str:
    if response.status_code == 200:
        response_200 = response.text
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | str]:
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
    idle_timeout_seconds: int | Unset = 300,
) -> Response[Error | str]:
    """ Watch a directory for changes

     Streams changes to the entries of one directory as server-sent events. Meadow
    reads the directory every 2 seconds with the same script as `GET .../files/list`
    and sends one event per entry that was created, modified or deleted since the
    last read. Modified means the entry's type, size, mode, modification time or
    link target changed. Subdirectories are not watched: a change inside one shows
    only when it changes the subdirectory's own modification time.

    The stream starts with a `ready` event that holds `path` and `entries`, the
    number of entries read first. Each change is an event named `created`,
    `modified` or `deleted` whose data is a `FileEntry`; a `deleted` entry is as it
    was last read. The stream ends with an `end` event whose `reason` is
    `idle_timeout` (no change for `idle_timeout_seconds`), `max_duration` (55
    minutes passed) or `sandbox_stopped`, or with an `error` event in the error
    shape, such as when the directory is deleted. A `: keepalive` comment line is
    written when nothing else was for 15 seconds. Two changes within one read are
    seen as their sum: a file created and deleted between reads is not reported.

    Errors found by the first read (no such path, not a directory, more than 1000
    entries) return the status code below before any event. A watch does not count
    as activity for the sandbox's `idle_timeout_seconds`.

    Runs on E2B, Modal and Blaxel. Another provider returns 400 `unsupported` with
    `details.capability: file_watch`. One Meadow server instance holds at most 2
    watches open on one sandbox and 64 in all; past either it returns 429. Meadow
    never logs or stores a name, a path or file content from a watch.

    Off by default, behind the `sandbox-file-watch` feature flag. While it is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-watch`. The image needs `sh`, `stat` and `od`.

    Scope: `sandboxes`.

    ```bash
    curl -sSN "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/watch?path=/tmp/project" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        idle_timeout_seconds (int | Unset):  Default: 300.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        path=path,
        idle_timeout_seconds=idle_timeout_seconds,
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
    idle_timeout_seconds: int | Unset = 300,
) -> Error | str | None:
    """ Watch a directory for changes

     Streams changes to the entries of one directory as server-sent events. Meadow
    reads the directory every 2 seconds with the same script as `GET .../files/list`
    and sends one event per entry that was created, modified or deleted since the
    last read. Modified means the entry's type, size, mode, modification time or
    link target changed. Subdirectories are not watched: a change inside one shows
    only when it changes the subdirectory's own modification time.

    The stream starts with a `ready` event that holds `path` and `entries`, the
    number of entries read first. Each change is an event named `created`,
    `modified` or `deleted` whose data is a `FileEntry`; a `deleted` entry is as it
    was last read. The stream ends with an `end` event whose `reason` is
    `idle_timeout` (no change for `idle_timeout_seconds`), `max_duration` (55
    minutes passed) or `sandbox_stopped`, or with an `error` event in the error
    shape, such as when the directory is deleted. A `: keepalive` comment line is
    written when nothing else was for 15 seconds. Two changes within one read are
    seen as their sum: a file created and deleted between reads is not reported.

    Errors found by the first read (no such path, not a directory, more than 1000
    entries) return the status code below before any event. A watch does not count
    as activity for the sandbox's `idle_timeout_seconds`.

    Runs on E2B, Modal and Blaxel. Another provider returns 400 `unsupported` with
    `details.capability: file_watch`. One Meadow server instance holds at most 2
    watches open on one sandbox and 64 in all; past either it returns 429. Meadow
    never logs or stores a name, a path or file content from a watch.

    Off by default, behind the `sandbox-file-watch` feature flag. While it is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-watch`. The image needs `sh`, `stat` and `od`.

    Scope: `sandboxes`.

    ```bash
    curl -sSN "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/watch?path=/tmp/project" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        idle_timeout_seconds (int | Unset):  Default: 300.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
     """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        path=path,
        idle_timeout_seconds=idle_timeout_seconds,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    idle_timeout_seconds: int | Unset = 300,
) -> Response[Error | str]:
    """ Watch a directory for changes

     Streams changes to the entries of one directory as server-sent events. Meadow
    reads the directory every 2 seconds with the same script as `GET .../files/list`
    and sends one event per entry that was created, modified or deleted since the
    last read. Modified means the entry's type, size, mode, modification time or
    link target changed. Subdirectories are not watched: a change inside one shows
    only when it changes the subdirectory's own modification time.

    The stream starts with a `ready` event that holds `path` and `entries`, the
    number of entries read first. Each change is an event named `created`,
    `modified` or `deleted` whose data is a `FileEntry`; a `deleted` entry is as it
    was last read. The stream ends with an `end` event whose `reason` is
    `idle_timeout` (no change for `idle_timeout_seconds`), `max_duration` (55
    minutes passed) or `sandbox_stopped`, or with an `error` event in the error
    shape, such as when the directory is deleted. A `: keepalive` comment line is
    written when nothing else was for 15 seconds. Two changes within one read are
    seen as their sum: a file created and deleted between reads is not reported.

    Errors found by the first read (no such path, not a directory, more than 1000
    entries) return the status code below before any event. A watch does not count
    as activity for the sandbox's `idle_timeout_seconds`.

    Runs on E2B, Modal and Blaxel. Another provider returns 400 `unsupported` with
    `details.capability: file_watch`. One Meadow server instance holds at most 2
    watches open on one sandbox and 64 in all; past either it returns 429. Meadow
    never logs or stores a name, a path or file content from a watch.

    Off by default, behind the `sandbox-file-watch` feature flag. While it is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-watch`. The image needs `sh`, `stat` and `od`.

    Scope: `sandboxes`.

    ```bash
    curl -sSN "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/watch?path=/tmp/project" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        idle_timeout_seconds (int | Unset):  Default: 300.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        path=path,
        idle_timeout_seconds=idle_timeout_seconds,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    path: str,
    idle_timeout_seconds: int | Unset = 300,
) -> Error | str | None:
    """ Watch a directory for changes

     Streams changes to the entries of one directory as server-sent events. Meadow
    reads the directory every 2 seconds with the same script as `GET .../files/list`
    and sends one event per entry that was created, modified or deleted since the
    last read. Modified means the entry's type, size, mode, modification time or
    link target changed. Subdirectories are not watched: a change inside one shows
    only when it changes the subdirectory's own modification time.

    The stream starts with a `ready` event that holds `path` and `entries`, the
    number of entries read first. Each change is an event named `created`,
    `modified` or `deleted` whose data is a `FileEntry`; a `deleted` entry is as it
    was last read. The stream ends with an `end` event whose `reason` is
    `idle_timeout` (no change for `idle_timeout_seconds`), `max_duration` (55
    minutes passed) or `sandbox_stopped`, or with an `error` event in the error
    shape, such as when the directory is deleted. A `: keepalive` comment line is
    written when nothing else was for 15 seconds. Two changes within one read are
    seen as their sum: a file created and deleted between reads is not reported.

    Errors found by the first read (no such path, not a directory, more than 1000
    entries) return the status code below before any event. A watch does not count
    as activity for the sandbox's `idle_timeout_seconds`.

    Runs on E2B, Modal and Blaxel. Another provider returns 400 `unsupported` with
    `details.capability: file_watch`. One Meadow server instance holds at most 2
    watches open on one sandbox and 64 in all; past either it returns 429. Meadow
    never logs or stores a name, a path or file content from a watch.

    Off by default, behind the `sandbox-file-watch` feature flag. While it is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-file-watch`. The image needs `sh`, `stat` and `od`.

    Scope: `sandboxes`.

    ```bash
    curl -sSN "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/watch?path=/tmp/project" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):
        path (str):
        idle_timeout_seconds (int | Unset):  Default: 300.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            path=path,
            idle_timeout_seconds=idle_timeout_seconds,
        )
    ).parsed
