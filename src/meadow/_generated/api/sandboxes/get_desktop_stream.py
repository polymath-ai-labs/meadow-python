from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.desktop_stream import DesktopStream
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    ttl_seconds: int | Unset = 900,
    view_only: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ttl_seconds"] = ttl_seconds

    params["view_only"] = view_only

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/desktop/stream".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DesktopStream | Error:
    if response.status_code == 200:
        response_200 = DesktopStream.from_dict(response.json())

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
) -> Response[DesktopStream | Error]:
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
    ttl_seconds: int | Unset = 900,
    view_only: bool | Unset = False,
) -> Response[DesktopStream | Error]:
    """Get a short-lived link to the sandbox's live desktop

     Returns a link to the sandbox's live desktop, where a person or a computer-use
    agent harness can watch it and take over with the mouse and keyboard. Meadow
    starts the display first when it is not running. Read `kind` first:

    - `novnc_page` (Daytona Linux): open `url` in a browser; the provider's noVNC
      page connects at once. `websocket_url` serves a VNC client of your own.
    - `vnc_websocket` (Daytona macOS): the provider hosts no page, so `url` is null.
      Connect a VNC client that speaks WebSocket, such as noVNC, to `websocket_url`.

    The link is a bearer link: anyone who holds `url` or `websocket_url` can watch
    the desktop, and drive it unless `view_only` is true, with no Meadow key, until
    `expires_at`. Share it only with whoever should see or control the sandbox.
    Meadow does not store or log it. The provider ends the link at `expires_at` and
    closes a session opened with it then. To keep watching, call this route again
    before `expires_at` and open the new link; each call returns a new link and
    leaves earlier ones working until their own expiry.

    `ttl_seconds` sets how long the link works: 900 (15 minutes) by default, from 60
    to 14400 (4 hours). Meadow shortens it to the sandbox's remaining lifetime, so a
    link never outlives its sandbox; `expires_at` says when it ends.

    `view_only: true` returns a link that shows the desktop and sends no input. On
    Daytona Meadow starts a second VNC server in the sandbox that drops every input,
    on its own port, and signs a link to that port, so editing the page cannot turn
    input on.
    To let a teammate watch, send them the sandbox's dashboard page instead of the
    link: they sign in, and the dashboard asks for its own link. On macOS the provider
    also closes a session when the sandbox is deleted.

    On Daytona Linux the link is a signed preview link to the noVNC port alone. On
    Daytona macOS its token grants the desktop operation and no preview port. Neither
    opens the sandbox's toolbox, terminal or any other port.

    Off by default, behind the `desktop-stream` feature flag. While the flag is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-stream`, a create or route dry run that asks for the
    `desktop_stream` capability returns the same 403, and `GET /v1/providers` lists no
    `desktop_stream`. A sandbox whose provider cannot sign such a link returns 400
    `unsupported` with `details.capability: desktop_stream`. A sandbox on a provider without a desktop,
    such as
    Modal or E2B, returns 400 `unsupported` with `details.capability: desktop`, as
    `GET .../desktop/screen` does, and so does a Daytona sandbox whose image lacks
    the desktop packages. A paused sandbox returns 409.

    Scope: `sandboxes`. A dashboard session needs the member role on the project,
    because the link gives control of the sandbox.

    Args:
        sandbox_id (str):
        ttl_seconds (int | Unset):  Default: 900.
        view_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopStream | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        ttl_seconds=ttl_seconds,
        view_only=view_only,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    ttl_seconds: int | Unset = 900,
    view_only: bool | Unset = False,
) -> DesktopStream | Error | None:
    """Get a short-lived link to the sandbox's live desktop

     Returns a link to the sandbox's live desktop, where a person or a computer-use
    agent harness can watch it and take over with the mouse and keyboard. Meadow
    starts the display first when it is not running. Read `kind` first:

    - `novnc_page` (Daytona Linux): open `url` in a browser; the provider's noVNC
      page connects at once. `websocket_url` serves a VNC client of your own.
    - `vnc_websocket` (Daytona macOS): the provider hosts no page, so `url` is null.
      Connect a VNC client that speaks WebSocket, such as noVNC, to `websocket_url`.

    The link is a bearer link: anyone who holds `url` or `websocket_url` can watch
    the desktop, and drive it unless `view_only` is true, with no Meadow key, until
    `expires_at`. Share it only with whoever should see or control the sandbox.
    Meadow does not store or log it. The provider ends the link at `expires_at` and
    closes a session opened with it then. To keep watching, call this route again
    before `expires_at` and open the new link; each call returns a new link and
    leaves earlier ones working until their own expiry.

    `ttl_seconds` sets how long the link works: 900 (15 minutes) by default, from 60
    to 14400 (4 hours). Meadow shortens it to the sandbox's remaining lifetime, so a
    link never outlives its sandbox; `expires_at` says when it ends.

    `view_only: true` returns a link that shows the desktop and sends no input. On
    Daytona Meadow starts a second VNC server in the sandbox that drops every input,
    on its own port, and signs a link to that port, so editing the page cannot turn
    input on.
    To let a teammate watch, send them the sandbox's dashboard page instead of the
    link: they sign in, and the dashboard asks for its own link. On macOS the provider
    also closes a session when the sandbox is deleted.

    On Daytona Linux the link is a signed preview link to the noVNC port alone. On
    Daytona macOS its token grants the desktop operation and no preview port. Neither
    opens the sandbox's toolbox, terminal or any other port.

    Off by default, behind the `desktop-stream` feature flag. While the flag is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-stream`, a create or route dry run that asks for the
    `desktop_stream` capability returns the same 403, and `GET /v1/providers` lists no
    `desktop_stream`. A sandbox whose provider cannot sign such a link returns 400
    `unsupported` with `details.capability: desktop_stream`. A sandbox on a provider without a desktop,
    such as
    Modal or E2B, returns 400 `unsupported` with `details.capability: desktop`, as
    `GET .../desktop/screen` does, and so does a Daytona sandbox whose image lacks
    the desktop packages. A paused sandbox returns 409.

    Scope: `sandboxes`. A dashboard session needs the member role on the project,
    because the link gives control of the sandbox.

    Args:
        sandbox_id (str):
        ttl_seconds (int | Unset):  Default: 900.
        view_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopStream | Error
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        ttl_seconds=ttl_seconds,
        view_only=view_only,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    ttl_seconds: int | Unset = 900,
    view_only: bool | Unset = False,
) -> Response[DesktopStream | Error]:
    """Get a short-lived link to the sandbox's live desktop

     Returns a link to the sandbox's live desktop, where a person or a computer-use
    agent harness can watch it and take over with the mouse and keyboard. Meadow
    starts the display first when it is not running. Read `kind` first:

    - `novnc_page` (Daytona Linux): open `url` in a browser; the provider's noVNC
      page connects at once. `websocket_url` serves a VNC client of your own.
    - `vnc_websocket` (Daytona macOS): the provider hosts no page, so `url` is null.
      Connect a VNC client that speaks WebSocket, such as noVNC, to `websocket_url`.

    The link is a bearer link: anyone who holds `url` or `websocket_url` can watch
    the desktop, and drive it unless `view_only` is true, with no Meadow key, until
    `expires_at`. Share it only with whoever should see or control the sandbox.
    Meadow does not store or log it. The provider ends the link at `expires_at` and
    closes a session opened with it then. To keep watching, call this route again
    before `expires_at` and open the new link; each call returns a new link and
    leaves earlier ones working until their own expiry.

    `ttl_seconds` sets how long the link works: 900 (15 minutes) by default, from 60
    to 14400 (4 hours). Meadow shortens it to the sandbox's remaining lifetime, so a
    link never outlives its sandbox; `expires_at` says when it ends.

    `view_only: true` returns a link that shows the desktop and sends no input. On
    Daytona Meadow starts a second VNC server in the sandbox that drops every input,
    on its own port, and signs a link to that port, so editing the page cannot turn
    input on.
    To let a teammate watch, send them the sandbox's dashboard page instead of the
    link: they sign in, and the dashboard asks for its own link. On macOS the provider
    also closes a session when the sandbox is deleted.

    On Daytona Linux the link is a signed preview link to the noVNC port alone. On
    Daytona macOS its token grants the desktop operation and no preview port. Neither
    opens the sandbox's toolbox, terminal or any other port.

    Off by default, behind the `desktop-stream` feature flag. While the flag is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-stream`, a create or route dry run that asks for the
    `desktop_stream` capability returns the same 403, and `GET /v1/providers` lists no
    `desktop_stream`. A sandbox whose provider cannot sign such a link returns 400
    `unsupported` with `details.capability: desktop_stream`. A sandbox on a provider without a desktop,
    such as
    Modal or E2B, returns 400 `unsupported` with `details.capability: desktop`, as
    `GET .../desktop/screen` does, and so does a Daytona sandbox whose image lacks
    the desktop packages. A paused sandbox returns 409.

    Scope: `sandboxes`. A dashboard session needs the member role on the project,
    because the link gives control of the sandbox.

    Args:
        sandbox_id (str):
        ttl_seconds (int | Unset):  Default: 900.
        view_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopStream | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        ttl_seconds=ttl_seconds,
        view_only=view_only,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    ttl_seconds: int | Unset = 900,
    view_only: bool | Unset = False,
) -> DesktopStream | Error | None:
    """Get a short-lived link to the sandbox's live desktop

     Returns a link to the sandbox's live desktop, where a person or a computer-use
    agent harness can watch it and take over with the mouse and keyboard. Meadow
    starts the display first when it is not running. Read `kind` first:

    - `novnc_page` (Daytona Linux): open `url` in a browser; the provider's noVNC
      page connects at once. `websocket_url` serves a VNC client of your own.
    - `vnc_websocket` (Daytona macOS): the provider hosts no page, so `url` is null.
      Connect a VNC client that speaks WebSocket, such as noVNC, to `websocket_url`.

    The link is a bearer link: anyone who holds `url` or `websocket_url` can watch
    the desktop, and drive it unless `view_only` is true, with no Meadow key, until
    `expires_at`. Share it only with whoever should see or control the sandbox.
    Meadow does not store or log it. The provider ends the link at `expires_at` and
    closes a session opened with it then. To keep watching, call this route again
    before `expires_at` and open the new link; each call returns a new link and
    leaves earlier ones working until their own expiry.

    `ttl_seconds` sets how long the link works: 900 (15 minutes) by default, from 60
    to 14400 (4 hours). Meadow shortens it to the sandbox's remaining lifetime, so a
    link never outlives its sandbox; `expires_at` says when it ends.

    `view_only: true` returns a link that shows the desktop and sends no input. On
    Daytona Meadow starts a second VNC server in the sandbox that drops every input,
    on its own port, and signs a link to that port, so editing the page cannot turn
    input on.
    To let a teammate watch, send them the sandbox's dashboard page instead of the
    link: they sign in, and the dashboard asks for its own link. On macOS the provider
    also closes a session when the sandbox is deleted.

    On Daytona Linux the link is a signed preview link to the noVNC port alone. On
    Daytona macOS its token grants the desktop operation and no preview port. Neither
    opens the sandbox's toolbox, terminal or any other port.

    Off by default, behind the `desktop-stream` feature flag. While the flag is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-stream`, a create or route dry run that asks for the
    `desktop_stream` capability returns the same 403, and `GET /v1/providers` lists no
    `desktop_stream`. A sandbox whose provider cannot sign such a link returns 400
    `unsupported` with `details.capability: desktop_stream`. A sandbox on a provider without a desktop,
    such as
    Modal or E2B, returns 400 `unsupported` with `details.capability: desktop`, as
    `GET .../desktop/screen` does, and so does a Daytona sandbox whose image lacks
    the desktop packages. A paused sandbox returns 409.

    Scope: `sandboxes`. A dashboard session needs the member role on the project,
    because the link gives control of the sandbox.

    Args:
        sandbox_id (str):
        ttl_seconds (int | Unset):  Default: 900.
        view_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopStream | Error
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            ttl_seconds=ttl_seconds,
            view_only=view_only,
        )
    ).parsed
