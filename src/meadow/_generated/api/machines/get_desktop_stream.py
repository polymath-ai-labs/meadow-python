from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.desktop_stream import DesktopStream
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    machine_id: str,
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
        "url": "/v1/machines/{machine_id}/desktop/stream".format(
            machine_id=quote(str(machine_id), safe=""),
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
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    ttl_seconds: int | Unset = 900,
    view_only: bool | Unset = False,
) -> Response[DesktopStream | Error]:
    """Get a short-lived link to the machine's live desktop

     Returns a link to the machine's live desktop, where a person or a computer-use
    agent harness can watch it and take over with the mouse and keyboard. Meadow
    starts the display first when it is not running. Read `kind` first:

    - `meadow_proxy` (Daytona Linux v0 and macOS, E2B, InstaBox Firecracker, Blaxel,
      Boat, and Agent 37 KVM VM): Meadow carries the desktop itself on its desktop host
      (`desktop.usemeadow.ai`). Open `url` in a browser: it is Meadow's viewer page,
      which connects at once. Meadow refuses cross-origin browser WebSocket upgrades on
      `websocket_url`, so third-party browser pages should open Meadow's `url` rather
      than dialing `websocket_url` directly. Non-browser VNC clients (sending no
      `Origin` header) can open a WebSocket to `websocket_url`, send `ticket` as the
      first message (a text message, within 5 seconds), then speak RFB 3.8: Meadow
      offers security type None. The provider's credential never leaves Meadow. When a
      human holds control (`view_only: false`), Meadow fences competing agent desktop
      mutations with 409 `desktop_human_in_control` until the session ends and the agent
      takes a fresh screenshot via `GET /v1/machines/{machine_id}/desktop/screen`.
    - `novnc_page` (Kernel and Munito): the provider hosts a signed viewer URL
      directly. Open `url` in a browser. These links do not redeem a Meadow proxy
      takeover lease, so Meadow does not fence agent input with
      `desktop_human_in_control` while they are open.
    - `vnc_websocket`: no provider returns this now; it stays in the enum for clients
      that read it.

    A `meadow_proxy` link holds a single-use `ticket`, also in the fragment of
    `url`, which no server receives. The first connection uses it up; a second use
    is refused, and an unused ticket dies after 60 seconds. The session it opens
    runs until `expires_at`. Meadow closes it then, when the machine stops, pauses
    or is deleted, when the key that asked for the link (or a key above it) is
    revoked or expires, or when a dashboard person loses access, each checked every
    5 seconds. With `view_only: true` Meadow drops every key, pointer and clipboard
    message the viewer sends and closes the session on any message it does not
    know. At most 3 sessions are open on one machine, 1 of them in control, and 10
    in one project; each key or person gets 30 links a minute (429 past that).
    Meadow stores the ticket's hash only, and never stores or logs a frame, an
    input or clipboard text. Each session writes one `machine.desktop_session` audit
    log entry with its mode, times, byte counts and close reason.

    `ttl_seconds` sets how long the link works: 900 (15 minutes) by default, from 60
    to 14400 (4 hours). Meadow shortens it to the machine's remaining lifetime, so a
    link never outlives its machine, and a `meadow_proxy` session to 3300 seconds (55
    minutes); `expires_at` says when it ends.

    `view_only: true` returns a link that shows the desktop and sends no input:
    enforced by Meadow's proxy for `meadow_proxy` sessions (editing the page cannot
    turn input on) and by Kernel for `novnc_page` sessions. Munito rejects
    `view_only: true` with 400 `unsupported`.
    To let a teammate watch, send them the machine's dashboard page instead of the
    link: they sign in, and the dashboard asks for its own link.

    Meadow dials each provider server-side and never exposes provider credentials
    to the browser: on Daytona Linux a signed preview link to the noVNC port alone,
    on Daytona macOS a machine token for the desktop operation and no preview port,
    on E2B the machine's private desktop port with E2B's traffic header and a
    root-only VNC password, on InstaBox the API VNC endpoint authenticated with the
    workspace API key on the server side only (never sent to the machine or
    browser), on Blaxel a private preview of port 6901 with a scoped preview token,
    and on Boat the port-6080 proxy with its cookie and a root-only VNC password.

    Off by default, behind the `desktop-stream` feature flag. While the flag is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-stream`, a create or route dry run that asks for the
    `desktop_stream` capability returns the same 403, `GET /v1/providers` lists no
    `desktop_stream`, and a `meadow_proxy` socket closes with code 4011. A machine
    whose provider has no live desktop returns 400 `unsupported` with
    `details.capability: desktop_stream`. A machine on a provider without a desktop,
    such as Modal, returns 400 `unsupported` with `details.capability: desktop`, as
    `GET .../desktop/screen` does, and so does a machine whose image lacks the
    desktop packages. A paused machine returns 409.

    Scope: `machines`. A dashboard session needs the member role on the project,
    because the link gives control of the machine.

    Args:
        machine_id (str):
        ttl_seconds (int | Unset):  Default: 900.
        view_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopStream | Error]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        ttl_seconds=ttl_seconds,
        view_only=view_only,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    ttl_seconds: int | Unset = 900,
    view_only: bool | Unset = False,
) -> DesktopStream | Error | None:
    """Get a short-lived link to the machine's live desktop

     Returns a link to the machine's live desktop, where a person or a computer-use
    agent harness can watch it and take over with the mouse and keyboard. Meadow
    starts the display first when it is not running. Read `kind` first:

    - `meadow_proxy` (Daytona Linux v0 and macOS, E2B, InstaBox Firecracker, Blaxel,
      Boat, and Agent 37 KVM VM): Meadow carries the desktop itself on its desktop host
      (`desktop.usemeadow.ai`). Open `url` in a browser: it is Meadow's viewer page,
      which connects at once. Meadow refuses cross-origin browser WebSocket upgrades on
      `websocket_url`, so third-party browser pages should open Meadow's `url` rather
      than dialing `websocket_url` directly. Non-browser VNC clients (sending no
      `Origin` header) can open a WebSocket to `websocket_url`, send `ticket` as the
      first message (a text message, within 5 seconds), then speak RFB 3.8: Meadow
      offers security type None. The provider's credential never leaves Meadow. When a
      human holds control (`view_only: false`), Meadow fences competing agent desktop
      mutations with 409 `desktop_human_in_control` until the session ends and the agent
      takes a fresh screenshot via `GET /v1/machines/{machine_id}/desktop/screen`.
    - `novnc_page` (Kernel and Munito): the provider hosts a signed viewer URL
      directly. Open `url` in a browser. These links do not redeem a Meadow proxy
      takeover lease, so Meadow does not fence agent input with
      `desktop_human_in_control` while they are open.
    - `vnc_websocket`: no provider returns this now; it stays in the enum for clients
      that read it.

    A `meadow_proxy` link holds a single-use `ticket`, also in the fragment of
    `url`, which no server receives. The first connection uses it up; a second use
    is refused, and an unused ticket dies after 60 seconds. The session it opens
    runs until `expires_at`. Meadow closes it then, when the machine stops, pauses
    or is deleted, when the key that asked for the link (or a key above it) is
    revoked or expires, or when a dashboard person loses access, each checked every
    5 seconds. With `view_only: true` Meadow drops every key, pointer and clipboard
    message the viewer sends and closes the session on any message it does not
    know. At most 3 sessions are open on one machine, 1 of them in control, and 10
    in one project; each key or person gets 30 links a minute (429 past that).
    Meadow stores the ticket's hash only, and never stores or logs a frame, an
    input or clipboard text. Each session writes one `machine.desktop_session` audit
    log entry with its mode, times, byte counts and close reason.

    `ttl_seconds` sets how long the link works: 900 (15 minutes) by default, from 60
    to 14400 (4 hours). Meadow shortens it to the machine's remaining lifetime, so a
    link never outlives its machine, and a `meadow_proxy` session to 3300 seconds (55
    minutes); `expires_at` says when it ends.

    `view_only: true` returns a link that shows the desktop and sends no input:
    enforced by Meadow's proxy for `meadow_proxy` sessions (editing the page cannot
    turn input on) and by Kernel for `novnc_page` sessions. Munito rejects
    `view_only: true` with 400 `unsupported`.
    To let a teammate watch, send them the machine's dashboard page instead of the
    link: they sign in, and the dashboard asks for its own link.

    Meadow dials each provider server-side and never exposes provider credentials
    to the browser: on Daytona Linux a signed preview link to the noVNC port alone,
    on Daytona macOS a machine token for the desktop operation and no preview port,
    on E2B the machine's private desktop port with E2B's traffic header and a
    root-only VNC password, on InstaBox the API VNC endpoint authenticated with the
    workspace API key on the server side only (never sent to the machine or
    browser), on Blaxel a private preview of port 6901 with a scoped preview token,
    and on Boat the port-6080 proxy with its cookie and a root-only VNC password.

    Off by default, behind the `desktop-stream` feature flag. While the flag is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-stream`, a create or route dry run that asks for the
    `desktop_stream` capability returns the same 403, `GET /v1/providers` lists no
    `desktop_stream`, and a `meadow_proxy` socket closes with code 4011. A machine
    whose provider has no live desktop returns 400 `unsupported` with
    `details.capability: desktop_stream`. A machine on a provider without a desktop,
    such as Modal, returns 400 `unsupported` with `details.capability: desktop`, as
    `GET .../desktop/screen` does, and so does a machine whose image lacks the
    desktop packages. A paused machine returns 409.

    Scope: `machines`. A dashboard session needs the member role on the project,
    because the link gives control of the machine.

    Args:
        machine_id (str):
        ttl_seconds (int | Unset):  Default: 900.
        view_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopStream | Error
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        ttl_seconds=ttl_seconds,
        view_only=view_only,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    ttl_seconds: int | Unset = 900,
    view_only: bool | Unset = False,
) -> Response[DesktopStream | Error]:
    """Get a short-lived link to the machine's live desktop

     Returns a link to the machine's live desktop, where a person or a computer-use
    agent harness can watch it and take over with the mouse and keyboard. Meadow
    starts the display first when it is not running. Read `kind` first:

    - `meadow_proxy` (Daytona Linux v0 and macOS, E2B, InstaBox Firecracker, Blaxel,
      Boat, and Agent 37 KVM VM): Meadow carries the desktop itself on its desktop host
      (`desktop.usemeadow.ai`). Open `url` in a browser: it is Meadow's viewer page,
      which connects at once. Meadow refuses cross-origin browser WebSocket upgrades on
      `websocket_url`, so third-party browser pages should open Meadow's `url` rather
      than dialing `websocket_url` directly. Non-browser VNC clients (sending no
      `Origin` header) can open a WebSocket to `websocket_url`, send `ticket` as the
      first message (a text message, within 5 seconds), then speak RFB 3.8: Meadow
      offers security type None. The provider's credential never leaves Meadow. When a
      human holds control (`view_only: false`), Meadow fences competing agent desktop
      mutations with 409 `desktop_human_in_control` until the session ends and the agent
      takes a fresh screenshot via `GET /v1/machines/{machine_id}/desktop/screen`.
    - `novnc_page` (Kernel and Munito): the provider hosts a signed viewer URL
      directly. Open `url` in a browser. These links do not redeem a Meadow proxy
      takeover lease, so Meadow does not fence agent input with
      `desktop_human_in_control` while they are open.
    - `vnc_websocket`: no provider returns this now; it stays in the enum for clients
      that read it.

    A `meadow_proxy` link holds a single-use `ticket`, also in the fragment of
    `url`, which no server receives. The first connection uses it up; a second use
    is refused, and an unused ticket dies after 60 seconds. The session it opens
    runs until `expires_at`. Meadow closes it then, when the machine stops, pauses
    or is deleted, when the key that asked for the link (or a key above it) is
    revoked or expires, or when a dashboard person loses access, each checked every
    5 seconds. With `view_only: true` Meadow drops every key, pointer and clipboard
    message the viewer sends and closes the session on any message it does not
    know. At most 3 sessions are open on one machine, 1 of them in control, and 10
    in one project; each key or person gets 30 links a minute (429 past that).
    Meadow stores the ticket's hash only, and never stores or logs a frame, an
    input or clipboard text. Each session writes one `machine.desktop_session` audit
    log entry with its mode, times, byte counts and close reason.

    `ttl_seconds` sets how long the link works: 900 (15 minutes) by default, from 60
    to 14400 (4 hours). Meadow shortens it to the machine's remaining lifetime, so a
    link never outlives its machine, and a `meadow_proxy` session to 3300 seconds (55
    minutes); `expires_at` says when it ends.

    `view_only: true` returns a link that shows the desktop and sends no input:
    enforced by Meadow's proxy for `meadow_proxy` sessions (editing the page cannot
    turn input on) and by Kernel for `novnc_page` sessions. Munito rejects
    `view_only: true` with 400 `unsupported`.
    To let a teammate watch, send them the machine's dashboard page instead of the
    link: they sign in, and the dashboard asks for its own link.

    Meadow dials each provider server-side and never exposes provider credentials
    to the browser: on Daytona Linux a signed preview link to the noVNC port alone,
    on Daytona macOS a machine token for the desktop operation and no preview port,
    on E2B the machine's private desktop port with E2B's traffic header and a
    root-only VNC password, on InstaBox the API VNC endpoint authenticated with the
    workspace API key on the server side only (never sent to the machine or
    browser), on Blaxel a private preview of port 6901 with a scoped preview token,
    and on Boat the port-6080 proxy with its cookie and a root-only VNC password.

    Off by default, behind the `desktop-stream` feature flag. While the flag is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-stream`, a create or route dry run that asks for the
    `desktop_stream` capability returns the same 403, `GET /v1/providers` lists no
    `desktop_stream`, and a `meadow_proxy` socket closes with code 4011. A machine
    whose provider has no live desktop returns 400 `unsupported` with
    `details.capability: desktop_stream`. A machine on a provider without a desktop,
    such as Modal, returns 400 `unsupported` with `details.capability: desktop`, as
    `GET .../desktop/screen` does, and so does a machine whose image lacks the
    desktop packages. A paused machine returns 409.

    Scope: `machines`. A dashboard session needs the member role on the project,
    because the link gives control of the machine.

    Args:
        machine_id (str):
        ttl_seconds (int | Unset):  Default: 900.
        view_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopStream | Error]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        ttl_seconds=ttl_seconds,
        view_only=view_only,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    ttl_seconds: int | Unset = 900,
    view_only: bool | Unset = False,
) -> DesktopStream | Error | None:
    """Get a short-lived link to the machine's live desktop

     Returns a link to the machine's live desktop, where a person or a computer-use
    agent harness can watch it and take over with the mouse and keyboard. Meadow
    starts the display first when it is not running. Read `kind` first:

    - `meadow_proxy` (Daytona Linux v0 and macOS, E2B, InstaBox Firecracker, Blaxel,
      Boat, and Agent 37 KVM VM): Meadow carries the desktop itself on its desktop host
      (`desktop.usemeadow.ai`). Open `url` in a browser: it is Meadow's viewer page,
      which connects at once. Meadow refuses cross-origin browser WebSocket upgrades on
      `websocket_url`, so third-party browser pages should open Meadow's `url` rather
      than dialing `websocket_url` directly. Non-browser VNC clients (sending no
      `Origin` header) can open a WebSocket to `websocket_url`, send `ticket` as the
      first message (a text message, within 5 seconds), then speak RFB 3.8: Meadow
      offers security type None. The provider's credential never leaves Meadow. When a
      human holds control (`view_only: false`), Meadow fences competing agent desktop
      mutations with 409 `desktop_human_in_control` until the session ends and the agent
      takes a fresh screenshot via `GET /v1/machines/{machine_id}/desktop/screen`.
    - `novnc_page` (Kernel and Munito): the provider hosts a signed viewer URL
      directly. Open `url` in a browser. These links do not redeem a Meadow proxy
      takeover lease, so Meadow does not fence agent input with
      `desktop_human_in_control` while they are open.
    - `vnc_websocket`: no provider returns this now; it stays in the enum for clients
      that read it.

    A `meadow_proxy` link holds a single-use `ticket`, also in the fragment of
    `url`, which no server receives. The first connection uses it up; a second use
    is refused, and an unused ticket dies after 60 seconds. The session it opens
    runs until `expires_at`. Meadow closes it then, when the machine stops, pauses
    or is deleted, when the key that asked for the link (or a key above it) is
    revoked or expires, or when a dashboard person loses access, each checked every
    5 seconds. With `view_only: true` Meadow drops every key, pointer and clipboard
    message the viewer sends and closes the session on any message it does not
    know. At most 3 sessions are open on one machine, 1 of them in control, and 10
    in one project; each key or person gets 30 links a minute (429 past that).
    Meadow stores the ticket's hash only, and never stores or logs a frame, an
    input or clipboard text. Each session writes one `machine.desktop_session` audit
    log entry with its mode, times, byte counts and close reason.

    `ttl_seconds` sets how long the link works: 900 (15 minutes) by default, from 60
    to 14400 (4 hours). Meadow shortens it to the machine's remaining lifetime, so a
    link never outlives its machine, and a `meadow_proxy` session to 3300 seconds (55
    minutes); `expires_at` says when it ends.

    `view_only: true` returns a link that shows the desktop and sends no input:
    enforced by Meadow's proxy for `meadow_proxy` sessions (editing the page cannot
    turn input on) and by Kernel for `novnc_page` sessions. Munito rejects
    `view_only: true` with 400 `unsupported`.
    To let a teammate watch, send them the machine's dashboard page instead of the
    link: they sign in, and the dashboard asks for its own link.

    Meadow dials each provider server-side and never exposes provider credentials
    to the browser: on Daytona Linux a signed preview link to the noVNC port alone,
    on Daytona macOS a machine token for the desktop operation and no preview port,
    on E2B the machine's private desktop port with E2B's traffic header and a
    root-only VNC password, on InstaBox the API VNC endpoint authenticated with the
    workspace API key on the server side only (never sent to the machine or
    browser), on Blaxel a private preview of port 6901 with a scoped preview token,
    and on Boat the port-6080 proxy with its cookie and a root-only VNC password.

    Off by default, behind the `desktop-stream` feature flag. While the flag is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-stream`, a create or route dry run that asks for the
    `desktop_stream` capability returns the same 403, `GET /v1/providers` lists no
    `desktop_stream`, and a `meadow_proxy` socket closes with code 4011. A machine
    whose provider has no live desktop returns 400 `unsupported` with
    `details.capability: desktop_stream`. A machine on a provider without a desktop,
    such as Modal, returns 400 `unsupported` with `details.capability: desktop`, as
    `GET .../desktop/screen` does, and so does a machine whose image lacks the
    desktop packages. A paused machine returns 409.

    Scope: `machines`. A dashboard session needs the member role on the project,
    because the link gives control of the machine.

    Args:
        machine_id (str):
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
            machine_id=machine_id,
            client=client,
            ttl_seconds=ttl_seconds,
            view_only=view_only,
        )
    ).parsed
