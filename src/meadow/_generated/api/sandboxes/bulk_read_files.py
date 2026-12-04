from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.file_bulk_read_request import FileBulkReadRequest
from ...models.file_bulk_read_response import FileBulkReadResponse
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    *,
    body: FileBulkReadRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/files/bulk-read".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | FileBulkReadResponse:
    if response.status_code == 200:
        response_200 = FileBulkReadResponse.from_dict(response.json())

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
) -> Response[Error | FileBulkReadResponse]:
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
    body: FileBulkReadRequest,
) -> Response[Error | FileBulkReadResponse]:
    """Read many files in one request

     Reads up to 100 files (at most 1 MiB each, 10 MiB total) in one request,
    returning each file's bytes in `content_base64` (and `content` when valid
    UTF-8) or a per-file `error`.

    Off by default, behind the `sandbox-file-extras` feature flag.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/bulk-read"           -H
    "Authorization: Bearer $MEADOW_API_KEY"           -H "Content-Type: application/json"           -d
    '{"paths": ["/tmp/a.txt", "/tmp/b.txt"]}'
    ```

    Args:
        sandbox_id (str):
        body (FileBulkReadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FileBulkReadResponse]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: FileBulkReadRequest,
) -> Error | FileBulkReadResponse | None:
    """Read many files in one request

     Reads up to 100 files (at most 1 MiB each, 10 MiB total) in one request,
    returning each file's bytes in `content_base64` (and `content` when valid
    UTF-8) or a per-file `error`.

    Off by default, behind the `sandbox-file-extras` feature flag.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/bulk-read"           -H
    "Authorization: Bearer $MEADOW_API_KEY"           -H "Content-Type: application/json"           -d
    '{"paths": ["/tmp/a.txt", "/tmp/b.txt"]}'
    ```

    Args:
        sandbox_id (str):
        body (FileBulkReadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FileBulkReadResponse
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: FileBulkReadRequest,
) -> Response[Error | FileBulkReadResponse]:
    """Read many files in one request

     Reads up to 100 files (at most 1 MiB each, 10 MiB total) in one request,
    returning each file's bytes in `content_base64` (and `content` when valid
    UTF-8) or a per-file `error`.

    Off by default, behind the `sandbox-file-extras` feature flag.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/bulk-read"           -H
    "Authorization: Bearer $MEADOW_API_KEY"           -H "Content-Type: application/json"           -d
    '{"paths": ["/tmp/a.txt", "/tmp/b.txt"]}'
    ```

    Args:
        sandbox_id (str):
        body (FileBulkReadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FileBulkReadResponse]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: FileBulkReadRequest,
) -> Error | FileBulkReadResponse | None:
    """Read many files in one request

     Reads up to 100 files (at most 1 MiB each, 10 MiB total) in one request,
    returning each file's bytes in `content_base64` (and `content` when valid
    UTF-8) or a per-file `error`.

    Off by default, behind the `sandbox-file-extras` feature flag.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/bulk-read"           -H
    "Authorization: Bearer $MEADOW_API_KEY"           -H "Content-Type: application/json"           -d
    '{"paths": ["/tmp/a.txt", "/tmp/b.txt"]}'
    ```

    Args:
        sandbox_id (str):
        body (FileBulkReadRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FileBulkReadResponse
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            body=body,
        )
    ).parsed
