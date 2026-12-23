from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.bus_message_list import BusMessageList
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    channel: str,
    *,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/bus/channels/{channel}/messages".format(
            channel=quote(str(channel), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BusMessageList | Error:
    if response.status_code == 200:
        response_200 = BusMessageList.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BusMessageList | Error]:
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
    limit: int | Unset = 50,
) -> Response[BusMessageList | Error]:
    """Read recent messages from a project bus channel

     Returns non-expired messages posted to the named channel in the caller's
    project, newest first. A missing channel returns `404` `bus_channel_not_found`.

    When zero data retention (ZDR) is enabled on the project or key, this
    route answers `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member). Keys issued to a machine
    and keys with `machine_scope: own` cannot access project channels.

    Args:
        channel (str):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusMessageList | Error]
    """

    kwargs = _get_kwargs(
        channel=channel,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    channel: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
) -> BusMessageList | Error | None:
    """Read recent messages from a project bus channel

     Returns non-expired messages posted to the named channel in the caller's
    project, newest first. A missing channel returns `404` `bus_channel_not_found`.

    When zero data retention (ZDR) is enabled on the project or key, this
    route answers `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member). Keys issued to a machine
    and keys with `machine_scope: own` cannot access project channels.

    Args:
        channel (str):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusMessageList | Error
    """

    return sync_detailed(
        channel=channel,
        client=client,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    channel: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
) -> Response[BusMessageList | Error]:
    """Read recent messages from a project bus channel

     Returns non-expired messages posted to the named channel in the caller's
    project, newest first. A missing channel returns `404` `bus_channel_not_found`.

    When zero data retention (ZDR) is enabled on the project or key, this
    route answers `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member). Keys issued to a machine
    and keys with `machine_scope: own` cannot access project channels.

    Args:
        channel (str):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BusMessageList | Error]
    """

    kwargs = _get_kwargs(
        channel=channel,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    channel: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
) -> BusMessageList | Error | None:
    """Read recent messages from a project bus channel

     Returns non-expired messages posted to the named channel in the caller's
    project, newest first. A missing channel returns `404` `bus_channel_not_found`.

    When zero data retention (ZDR) is enabled on the project or key, this
    route answers `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member). Keys issued to a machine
    and keys with `machine_scope: own` cannot access project channels.

    Args:
        channel (str):
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BusMessageList | Error
    """

    return (
        await asyncio_detailed(
            channel=channel,
            client=client,
            limit=limit,
        )
    ).parsed
