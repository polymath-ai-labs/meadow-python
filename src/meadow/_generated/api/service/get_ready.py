from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_status import ServiceStatus
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ready",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> ServiceStatus | None:
    if response.status_code == 200:
        response_200 = ServiceStatus.from_dict(response.json())

        return response_200

    if response.status_code == 503:
        response_503 = ServiceStatus.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[ServiceStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ServiceStatus]:
    """Check that the server can reach its database

     Pings the database, with a 2 second limit, and answers 200 `{"status":"ok"}` when
    it answers, or 503 `{"status":"database_unreachable"}` when it does not. One
    server reuses its answer for 2 seconds, so a probe does not reach the database
    more often than that. It needs no key and sends `Cache-Control: no-store`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceStatus]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ServiceStatus | None:
    """Check that the server can reach its database

     Pings the database, with a 2 second limit, and answers 200 `{"status":"ok"}` when
    it answers, or 503 `{"status":"database_unreachable"}` when it does not. One
    server reuses its answer for 2 seconds, so a probe does not reach the database
    more often than that. It needs no key and sends `Cache-Control: no-store`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceStatus
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ServiceStatus]:
    """Check that the server can reach its database

     Pings the database, with a 2 second limit, and answers 200 `{"status":"ok"}` when
    it answers, or 503 `{"status":"database_unreachable"}` when it does not. One
    server reuses its answer for 2 seconds, so a probe does not reach the database
    more often than that. It needs no key and sends `Cache-Control: no-store`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceStatus]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ServiceStatus | None:
    """Check that the server can reach its database

     Pings the database, with a 2 second limit, and answers 200 `{"status":"ok"}` when
    it answers, or 503 `{"status":"database_unreachable"}` when it does not. One
    server reuses its answer for 2 seconds, so a probe does not reach the database
    more often than that. It needs no key and sends `Cache-Control: no-store`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceStatus
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
