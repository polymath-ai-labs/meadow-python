from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.desktop_recording import DesktopRecording
from ...models.desktop_recording_start import DesktopRecordingStart
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    body: DesktopRecordingStart | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/desktop/recordings".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DesktopRecording | Error:
    if response.status_code == 201:
        response_201 = DesktopRecording.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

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
) -> Response[DesktopRecording | Error]:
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
    body: DesktopRecordingStart | Unset = UNSET,
) -> Response[DesktopRecording | Error]:
    """Start recording the sandbox's screen

     Starts the display when it is not running, then starts a screen recording that
    the provider writes to a file inside the sandbox. Stop it with
    `POST .../desktop/recordings/{recording_id}/stop`, then download it. The file
    stays in the sandbox until you delete it or the sandbox ends: ending the
    sandbox deletes its disk, and the recording with it. Writes one
    `sandbox.desktop.recording_started` audit log entry.

    `label`, optional, is at most 64 letters, digits, `-`, `_` and `.`; the provider
    puts it in the file name.

    Off by default, behind the `desktop-recordings` feature flag. While it is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-recordings`.

    Under zero data retention (the key, a key above it, or the project has `zdr`
    on) every recording route returns 422 `zdr_recording_refused` and calls no
    provider, because a recording keeps screen content at the provider.

    Only Daytona Linux sandboxes record. Any other sandbox returns 400
    `unsupported` with `details.capability: desktop_recording`, and a sandbox
    without a desktop returns 400 `unsupported` with `details.capability: desktop`.
    `GET /v1/providers` does not list recordings until a live test proves them.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (DesktopRecordingStart | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopRecording | Error]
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
    body: DesktopRecordingStart | Unset = UNSET,
) -> DesktopRecording | Error | None:
    """Start recording the sandbox's screen

     Starts the display when it is not running, then starts a screen recording that
    the provider writes to a file inside the sandbox. Stop it with
    `POST .../desktop/recordings/{recording_id}/stop`, then download it. The file
    stays in the sandbox until you delete it or the sandbox ends: ending the
    sandbox deletes its disk, and the recording with it. Writes one
    `sandbox.desktop.recording_started` audit log entry.

    `label`, optional, is at most 64 letters, digits, `-`, `_` and `.`; the provider
    puts it in the file name.

    Off by default, behind the `desktop-recordings` feature flag. While it is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-recordings`.

    Under zero data retention (the key, a key above it, or the project has `zdr`
    on) every recording route returns 422 `zdr_recording_refused` and calls no
    provider, because a recording keeps screen content at the provider.

    Only Daytona Linux sandboxes record. Any other sandbox returns 400
    `unsupported` with `details.capability: desktop_recording`, and a sandbox
    without a desktop returns 400 `unsupported` with `details.capability: desktop`.
    `GET /v1/providers` does not list recordings until a live test proves them.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (DesktopRecordingStart | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopRecording | Error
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
    body: DesktopRecordingStart | Unset = UNSET,
) -> Response[DesktopRecording | Error]:
    """Start recording the sandbox's screen

     Starts the display when it is not running, then starts a screen recording that
    the provider writes to a file inside the sandbox. Stop it with
    `POST .../desktop/recordings/{recording_id}/stop`, then download it. The file
    stays in the sandbox until you delete it or the sandbox ends: ending the
    sandbox deletes its disk, and the recording with it. Writes one
    `sandbox.desktop.recording_started` audit log entry.

    `label`, optional, is at most 64 letters, digits, `-`, `_` and `.`; the provider
    puts it in the file name.

    Off by default, behind the `desktop-recordings` feature flag. While it is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-recordings`.

    Under zero data retention (the key, a key above it, or the project has `zdr`
    on) every recording route returns 422 `zdr_recording_refused` and calls no
    provider, because a recording keeps screen content at the provider.

    Only Daytona Linux sandboxes record. Any other sandbox returns 400
    `unsupported` with `details.capability: desktop_recording`, and a sandbox
    without a desktop returns 400 `unsupported` with `details.capability: desktop`.
    `GET /v1/providers` does not list recordings until a live test proves them.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (DesktopRecordingStart | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopRecording | Error]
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
    body: DesktopRecordingStart | Unset = UNSET,
) -> DesktopRecording | Error | None:
    """Start recording the sandbox's screen

     Starts the display when it is not running, then starts a screen recording that
    the provider writes to a file inside the sandbox. Stop it with
    `POST .../desktop/recordings/{recording_id}/stop`, then download it. The file
    stays in the sandbox until you delete it or the sandbox ends: ending the
    sandbox deletes its disk, and the recording with it. Writes one
    `sandbox.desktop.recording_started` audit log entry.

    `label`, optional, is at most 64 letters, digits, `-`, `_` and `.`; the provider
    puts it in the file name.

    Off by default, behind the `desktop-recordings` feature flag. While it is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-recordings`.

    Under zero data retention (the key, a key above it, or the project has `zdr`
    on) every recording route returns 422 `zdr_recording_refused` and calls no
    provider, because a recording keeps screen content at the provider.

    Only Daytona Linux sandboxes record. Any other sandbox returns 400
    `unsupported` with `details.capability: desktop_recording`, and a sandbox
    without a desktop returns 400 `unsupported` with `details.capability: desktop`.
    `GET /v1/providers` does not list recordings until a live test proves them.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (DesktopRecordingStart | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopRecording | Error
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            body=body,
        )
    ).parsed
