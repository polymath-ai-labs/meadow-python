from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.file_bulk_write_request import FileBulkWriteRequest
from ...models.file_bulk_write_response import FileBulkWriteResponse
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    *,
    body: FileBulkWriteRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/files/bulk-write".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | FileBulkWriteResponse:
    if response.status_code == 200:
        response_200 = FileBulkWriteResponse.from_dict(response.json())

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
) -> Response[Error | FileBulkWriteResponse]:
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
    body: FileBulkWriteRequest,
) -> Response[Error | FileBulkWriteResponse]:
    """Write many files in one request

     Writes up to 100 files (at most 1 MiB each, 10 MiB total) in one request,
    returning per-file outcomes. Each entry supplies either UTF-8 `content` or
    standard base64 `content_base64`. Uses Blaxel's tree write endpoint for UTF-8
    files on Blaxel and single-file uploads elsewhere.

    Off by default, behind the `sandbox-file-extras` feature flag.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/bulk-write"           -H
    "Authorization: Bearer $MEADOW_API_KEY"           -H "Content-Type: application/json"           -d
    '{"files": [{"path": "/tmp/a.txt", "content": "alpha"}, {"path": "/tmp/b.txt", "content": "beta"}]}'
    ```

    Args:
        sandbox_id (str):
        body (FileBulkWriteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FileBulkWriteResponse]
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
    body: FileBulkWriteRequest,
) -> Error | FileBulkWriteResponse | None:
    """Write many files in one request

     Writes up to 100 files (at most 1 MiB each, 10 MiB total) in one request,
    returning per-file outcomes. Each entry supplies either UTF-8 `content` or
    standard base64 `content_base64`. Uses Blaxel's tree write endpoint for UTF-8
    files on Blaxel and single-file uploads elsewhere.

    Off by default, behind the `sandbox-file-extras` feature flag.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/bulk-write"           -H
    "Authorization: Bearer $MEADOW_API_KEY"           -H "Content-Type: application/json"           -d
    '{"files": [{"path": "/tmp/a.txt", "content": "alpha"}, {"path": "/tmp/b.txt", "content": "beta"}]}'
    ```

    Args:
        sandbox_id (str):
        body (FileBulkWriteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FileBulkWriteResponse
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
    body: FileBulkWriteRequest,
) -> Response[Error | FileBulkWriteResponse]:
    """Write many files in one request

     Writes up to 100 files (at most 1 MiB each, 10 MiB total) in one request,
    returning per-file outcomes. Each entry supplies either UTF-8 `content` or
    standard base64 `content_base64`. Uses Blaxel's tree write endpoint for UTF-8
    files on Blaxel and single-file uploads elsewhere.

    Off by default, behind the `sandbox-file-extras` feature flag.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/bulk-write"           -H
    "Authorization: Bearer $MEADOW_API_KEY"           -H "Content-Type: application/json"           -d
    '{"files": [{"path": "/tmp/a.txt", "content": "alpha"}, {"path": "/tmp/b.txt", "content": "beta"}]}'
    ```

    Args:
        sandbox_id (str):
        body (FileBulkWriteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FileBulkWriteResponse]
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
    body: FileBulkWriteRequest,
) -> Error | FileBulkWriteResponse | None:
    """Write many files in one request

     Writes up to 100 files (at most 1 MiB each, 10 MiB total) in one request,
    returning per-file outcomes. Each entry supplies either UTF-8 `content` or
    standard base64 `content_base64`. Uses Blaxel's tree write endpoint for UTF-8
    files on Blaxel and single-file uploads elsewhere.

    Off by default, behind the `sandbox-file-extras` feature flag.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/bulk-write"           -H
    "Authorization: Bearer $MEADOW_API_KEY"           -H "Content-Type: application/json"           -d
    '{"files": [{"path": "/tmp/a.txt", "content": "alpha"}, {"path": "/tmp/b.txt", "content": "beta"}]}'
    ```

    Args:
        sandbox_id (str):
        body (FileBulkWriteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FileBulkWriteResponse
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            body=body,
        )
    ).parsed
