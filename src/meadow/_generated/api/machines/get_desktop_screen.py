from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_desktop_screen_format import GetDesktopScreenFormat
from ...types import UNSET, Response, Unset


def _get_kwargs(
    machine_id: str,
    *,
    x: int | Unset = UNSET,
    y: int | Unset = UNSET,
    width: int | Unset = UNSET,
    height: int | Unset = UNSET,
    format_: GetDesktopScreenFormat | Unset = UNSET,
    quality: int | Unset = UNSET,
    scale: float | Unset = UNSET,
    show_cursor: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["x"] = x

    params["y"] = y

    params["width"] = width

    params["height"] = height

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_.value

    params["format"] = json_format_

    params["quality"] = quality

    params["scale"] = scale

    params["show_cursor"] = show_cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/machines/{machine_id}/desktop/screen".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error:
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    x: int | Unset = UNSET,
    y: int | Unset = UNSET,
    width: int | Unset = UNSET,
    height: int | Unset = UNSET,
    format_: GetDesktopScreenFormat | Unset = UNSET,
    quality: int | Unset = UNSET,
    scale: float | Unset = UNSET,
    show_cursor: bool | Unset = UNSET,
) -> Response[Error]:
    """Get a picture of the machine's screen

     Returns a PNG (or JPEG when `format=jpeg`) of the machine's display. Meadow
    starts the display before the picture when it is not running, which takes about
    4 seconds the first time.

    Optional query parameters `x`, `y`, `width`, `height`, `format`, `quality`,
    `scale` and `show_cursor` request a region or compressed capture (Daytona Linux
    and macOS). Sending any of these query parameters requires the `desktop-extras`
    feature flag (403 `feature_disabled` while off).

    A machine on a provider without the `desktop` capability, such as Modal, returns
    400 with code `unsupported` and `details.capability: desktop`. So does a Daytona
    machine whose image lacks the desktop packages: `details.missing` lists them as
    Debian package names. Daytona's default image `daytonaio/sandbox:0.11.0` has
    them all. The machine desktop guide lists the packages.

    Scope: `machines`.

    Args:
        machine_id (str):
        x (int | Unset):
        y (int | Unset):
        width (int | Unset):
        height (int | Unset):
        format_ (GetDesktopScreenFormat | Unset):
        quality (int | Unset):
        scale (float | Unset):
        show_cursor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        x=x,
        y=y,
        width=width,
        height=height,
        format_=format_,
        quality=quality,
        scale=scale,
        show_cursor=show_cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    x: int | Unset = UNSET,
    y: int | Unset = UNSET,
    width: int | Unset = UNSET,
    height: int | Unset = UNSET,
    format_: GetDesktopScreenFormat | Unset = UNSET,
    quality: int | Unset = UNSET,
    scale: float | Unset = UNSET,
    show_cursor: bool | Unset = UNSET,
) -> Error | None:
    """Get a picture of the machine's screen

     Returns a PNG (or JPEG when `format=jpeg`) of the machine's display. Meadow
    starts the display before the picture when it is not running, which takes about
    4 seconds the first time.

    Optional query parameters `x`, `y`, `width`, `height`, `format`, `quality`,
    `scale` and `show_cursor` request a region or compressed capture (Daytona Linux
    and macOS). Sending any of these query parameters requires the `desktop-extras`
    feature flag (403 `feature_disabled` while off).

    A machine on a provider without the `desktop` capability, such as Modal, returns
    400 with code `unsupported` and `details.capability: desktop`. So does a Daytona
    machine whose image lacks the desktop packages: `details.missing` lists them as
    Debian package names. Daytona's default image `daytonaio/sandbox:0.11.0` has
    them all. The machine desktop guide lists the packages.

    Scope: `machines`.

    Args:
        machine_id (str):
        x (int | Unset):
        y (int | Unset):
        width (int | Unset):
        height (int | Unset):
        format_ (GetDesktopScreenFormat | Unset):
        quality (int | Unset):
        scale (float | Unset):
        show_cursor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        x=x,
        y=y,
        width=width,
        height=height,
        format_=format_,
        quality=quality,
        scale=scale,
        show_cursor=show_cursor,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    x: int | Unset = UNSET,
    y: int | Unset = UNSET,
    width: int | Unset = UNSET,
    height: int | Unset = UNSET,
    format_: GetDesktopScreenFormat | Unset = UNSET,
    quality: int | Unset = UNSET,
    scale: float | Unset = UNSET,
    show_cursor: bool | Unset = UNSET,
) -> Response[Error]:
    """Get a picture of the machine's screen

     Returns a PNG (or JPEG when `format=jpeg`) of the machine's display. Meadow
    starts the display before the picture when it is not running, which takes about
    4 seconds the first time.

    Optional query parameters `x`, `y`, `width`, `height`, `format`, `quality`,
    `scale` and `show_cursor` request a region or compressed capture (Daytona Linux
    and macOS). Sending any of these query parameters requires the `desktop-extras`
    feature flag (403 `feature_disabled` while off).

    A machine on a provider without the `desktop` capability, such as Modal, returns
    400 with code `unsupported` and `details.capability: desktop`. So does a Daytona
    machine whose image lacks the desktop packages: `details.missing` lists them as
    Debian package names. Daytona's default image `daytonaio/sandbox:0.11.0` has
    them all. The machine desktop guide lists the packages.

    Scope: `machines`.

    Args:
        machine_id (str):
        x (int | Unset):
        y (int | Unset):
        width (int | Unset):
        height (int | Unset):
        format_ (GetDesktopScreenFormat | Unset):
        quality (int | Unset):
        scale (float | Unset):
        show_cursor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        x=x,
        y=y,
        width=width,
        height=height,
        format_=format_,
        quality=quality,
        scale=scale,
        show_cursor=show_cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    x: int | Unset = UNSET,
    y: int | Unset = UNSET,
    width: int | Unset = UNSET,
    height: int | Unset = UNSET,
    format_: GetDesktopScreenFormat | Unset = UNSET,
    quality: int | Unset = UNSET,
    scale: float | Unset = UNSET,
    show_cursor: bool | Unset = UNSET,
) -> Error | None:
    """Get a picture of the machine's screen

     Returns a PNG (or JPEG when `format=jpeg`) of the machine's display. Meadow
    starts the display before the picture when it is not running, which takes about
    4 seconds the first time.

    Optional query parameters `x`, `y`, `width`, `height`, `format`, `quality`,
    `scale` and `show_cursor` request a region or compressed capture (Daytona Linux
    and macOS). Sending any of these query parameters requires the `desktop-extras`
    feature flag (403 `feature_disabled` while off).

    A machine on a provider without the `desktop` capability, such as Modal, returns
    400 with code `unsupported` and `details.capability: desktop`. So does a Daytona
    machine whose image lacks the desktop packages: `details.missing` lists them as
    Debian package names. Daytona's default image `daytonaio/sandbox:0.11.0` has
    them all. The machine desktop guide lists the packages.

    Scope: `machines`.

    Args:
        machine_id (str):
        x (int | Unset):
        y (int | Unset):
        width (int | Unset):
        height (int | Unset):
        format_ (GetDesktopScreenFormat | Unset):
        quality (int | Unset):
        scale (float | Unset):
        show_cursor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            x=x,
            y=y,
            width=width,
            height=height,
            format_=format_,
            quality=quality,
            scale=scale,
            show_cursor=show_cursor,
        )
    ).parsed
