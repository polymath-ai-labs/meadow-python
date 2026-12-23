from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    channel: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/bus/channels/{channel}".format(
            channel=quote(str(channel), safe=""),
        ),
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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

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
    channel: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete a project bus channel and its messages

     Frees a channel slot in the caller's project. Copies already sent to
    machine inboxes remain there. A missing channel returns `404` `bus_channel_not_found`.

    Scope: `machines` (or signed-in project member). A key without this scope
    returns `403` `scope_missing`. Keys issued to a machine and keys with
    `machine_scope: own` return `403` `forbidden`.
    A disabled preview returns `403` `feature_disabled`. Zero data retention
    returns `403` `zdr_disallowed`.

    Args:
        channel (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        channel=channel,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    channel: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete a project bus channel and its messages

     Frees a channel slot in the caller's project. Copies already sent to
    machine inboxes remain there. A missing channel returns `404` `bus_channel_not_found`.

    Scope: `machines` (or signed-in project member). A key without this scope
    returns `403` `scope_missing`. Keys issued to a machine and keys with
    `machine_scope: own` return `403` `forbidden`.
    A disabled preview returns `403` `feature_disabled`. Zero data retention
    returns `403` `zdr_disallowed`.

    Args:
        channel (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        channel=channel,
        client=client,
    ).parsed


async def asyncio_detailed(
    channel: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete a project bus channel and its messages

     Frees a channel slot in the caller's project. Copies already sent to
    machine inboxes remain there. A missing channel returns `404` `bus_channel_not_found`.

    Scope: `machines` (or signed-in project member). A key without this scope
    returns `403` `scope_missing`. Keys issued to a machine and keys with
    `machine_scope: own` return `403` `forbidden`.
    A disabled preview returns `403` `feature_disabled`. Zero data retention
    returns `403` `zdr_disallowed`.

    Args:
        channel (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        channel=channel,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    channel: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete a project bus channel and its messages

     Frees a channel slot in the caller's project. Copies already sent to
    machine inboxes remain there. A missing channel returns `404` `bus_channel_not_found`.

    Scope: `machines` (or signed-in project member). A key without this scope
    returns `403` `scope_missing`. Keys issued to a machine and keys with
    `machine_scope: own` return `403` `forbidden`.
    A disabled preview returns `403` `feature_disabled`. Zero data retention
    returns `403` `zdr_disallowed`.

    Args:
        channel (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            channel=channel,
            client=client,
        )
    ).parsed
