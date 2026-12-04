from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider import Provider
from ...types import Response


def _get_kwargs(
    provider: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/providers/{provider}".format(
            provider=quote(str(provider), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Provider:
    if response.status_code == 200:
        response_200 = Provider.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Provider]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Provider]:
    """Get one sandbox provider

     Returns one entry of `GET /v1/providers`, the same entry the list gives the
    calling key. A provider outside the key's `allowed_sandbox_providers` returns 200
    with `access: not_allowed` and no configurations. A name that is not a sandbox
    provider returns 404 `not_found`.

    Scope: `sandboxes`.

    Args:
        provider (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Provider]
    """

    kwargs = _get_kwargs(
        provider=provider,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | Provider | None:
    """Get one sandbox provider

     Returns one entry of `GET /v1/providers`, the same entry the list gives the
    calling key. A provider outside the key's `allowed_sandbox_providers` returns 200
    with `access: not_allowed` and no configurations. A name that is not a sandbox
    provider returns 404 `not_found`.

    Scope: `sandboxes`.

    Args:
        provider (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Provider
    """

    return sync_detailed(
        provider=provider,
        client=client,
    ).parsed


async def asyncio_detailed(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Provider]:
    """Get one sandbox provider

     Returns one entry of `GET /v1/providers`, the same entry the list gives the
    calling key. A provider outside the key's `allowed_sandbox_providers` returns 200
    with `access: not_allowed` and no configurations. A name that is not a sandbox
    provider returns 404 `not_found`.

    Scope: `sandboxes`.

    Args:
        provider (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Provider]
    """

    kwargs = _get_kwargs(
        provider=provider,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | Provider | None:
    """Get one sandbox provider

     Returns one entry of `GET /v1/providers`, the same entry the list gives the
    calling key. A provider outside the key's `allowed_sandbox_providers` returns 200
    with `access: not_allowed` and no configurations. A name that is not a sandbox
    provider returns 404 `not_found`.

    Scope: `sandboxes`.

    Args:
        provider (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Provider
    """

    return (
        await asyncio_detailed(
            provider=provider,
            client=client,
        )
    ).parsed
