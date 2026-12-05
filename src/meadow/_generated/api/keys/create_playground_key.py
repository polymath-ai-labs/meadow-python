from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.created_playground_key import CreatedPlaygroundKey
from ...models.error import Error
from ...models.playground_key_create import PlaygroundKeyCreate
from ...types import Response


def _get_kwargs(
    *,
    body: PlaygroundKeyCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/playground/keys",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CreatedPlaygroundKey | Error:
    if response.status_code == 201:
        response_201 = CreatedPlaygroundKey.from_dict(response.json())

        return response_201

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CreatedPlaygroundKey | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PlaygroundKeyCreate,
) -> Response[CreatedPlaygroundKey | Error]:
    """Mint an ephemeral playground API key

     Dashboard session only (`member` or higher). An API key gets 403.

    Mints a single-request, 10-minute `models`-only key scoped to one model
    (and optional model provider) with server-enforced `source: "playground"`.
    The playground calls this route so ephemeral one-call keys can be filtered
    separately from regular keys without relying on user-editable names.
    Playground keys cannot be updated or rotated; revoke them with
    `DELETE /v1/keys/{key_id}`.

    Args:
        body (PlaygroundKeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedPlaygroundKey | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: PlaygroundKeyCreate,
) -> CreatedPlaygroundKey | Error | None:
    """Mint an ephemeral playground API key

     Dashboard session only (`member` or higher). An API key gets 403.

    Mints a single-request, 10-minute `models`-only key scoped to one model
    (and optional model provider) with server-enforced `source: "playground"`.
    The playground calls this route so ephemeral one-call keys can be filtered
    separately from regular keys without relying on user-editable names.
    Playground keys cannot be updated or rotated; revoke them with
    `DELETE /v1/keys/{key_id}`.

    Args:
        body (PlaygroundKeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedPlaygroundKey | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PlaygroundKeyCreate,
) -> Response[CreatedPlaygroundKey | Error]:
    """Mint an ephemeral playground API key

     Dashboard session only (`member` or higher). An API key gets 403.

    Mints a single-request, 10-minute `models`-only key scoped to one model
    (and optional model provider) with server-enforced `source: "playground"`.
    The playground calls this route so ephemeral one-call keys can be filtered
    separately from regular keys without relying on user-editable names.
    Playground keys cannot be updated or rotated; revoke them with
    `DELETE /v1/keys/{key_id}`.

    Args:
        body (PlaygroundKeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedPlaygroundKey | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PlaygroundKeyCreate,
) -> CreatedPlaygroundKey | Error | None:
    """Mint an ephemeral playground API key

     Dashboard session only (`member` or higher). An API key gets 403.

    Mints a single-request, 10-minute `models`-only key scoped to one model
    (and optional model provider) with server-enforced `source: "playground"`.
    The playground calls this route so ephemeral one-call keys can be filtered
    separately from regular keys without relying on user-editable names.
    Playground keys cannot be updated or rotated; revoke them with
    `DELETE /v1/keys/{key_id}`.

    Args:
        body (PlaygroundKeyCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedPlaygroundKey | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
