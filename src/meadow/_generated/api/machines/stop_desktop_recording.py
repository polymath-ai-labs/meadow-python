from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.desktop_recording import DesktopRecording
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    machine_id: str,
    recording_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/desktop/recordings/{recording_id}/stop".format(
            machine_id=quote(str(machine_id), safe=""),
            recording_id=quote(str(recording_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DesktopRecording | Error:
    if response.status_code == 200:
        response_200 = DesktopRecording.from_dict(response.json())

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
    machine_id: str,
    recording_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DesktopRecording | Error]:
    """Stop a screen recording

     Stops the recording and returns it. Writes one
    `machine.desktop.recording_stopped` audit log entry. A recording the machine
    does not have returns 404.

    Off by default, behind the `desktop-recordings` feature flag. While it is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-recordings`.

    Under zero data retention (the key, a key above it, or the project has `zdr`
    on) every recording route returns 422 `zdr_recording_refused` and calls no
    provider, because a recording keeps screen content at the provider.

    Only Daytona Linux machines record. Any other machine returns 400
    `unsupported` with `details.capability: desktop_recording`, and a machine
    without a desktop returns 400 `unsupported` with `details.capability: desktop`.
    `GET /v1/providers` does not list recordings until a live test proves them.

    Scope: `machines`.

    Args:
        machine_id (str):
        recording_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopRecording | Error]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        recording_id=recording_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    recording_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> DesktopRecording | Error | None:
    """Stop a screen recording

     Stops the recording and returns it. Writes one
    `machine.desktop.recording_stopped` audit log entry. A recording the machine
    does not have returns 404.

    Off by default, behind the `desktop-recordings` feature flag. While it is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-recordings`.

    Under zero data retention (the key, a key above it, or the project has `zdr`
    on) every recording route returns 422 `zdr_recording_refused` and calls no
    provider, because a recording keeps screen content at the provider.

    Only Daytona Linux machines record. Any other machine returns 400
    `unsupported` with `details.capability: desktop_recording`, and a machine
    without a desktop returns 400 `unsupported` with `details.capability: desktop`.
    `GET /v1/providers` does not list recordings until a live test proves them.

    Scope: `machines`.

    Args:
        machine_id (str):
        recording_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopRecording | Error
    """

    return sync_detailed(
        machine_id=machine_id,
        recording_id=recording_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    recording_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DesktopRecording | Error]:
    """Stop a screen recording

     Stops the recording and returns it. Writes one
    `machine.desktop.recording_stopped` audit log entry. A recording the machine
    does not have returns 404.

    Off by default, behind the `desktop-recordings` feature flag. While it is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-recordings`.

    Under zero data retention (the key, a key above it, or the project has `zdr`
    on) every recording route returns 422 `zdr_recording_refused` and calls no
    provider, because a recording keeps screen content at the provider.

    Only Daytona Linux machines record. Any other machine returns 400
    `unsupported` with `details.capability: desktop_recording`, and a machine
    without a desktop returns 400 `unsupported` with `details.capability: desktop`.
    `GET /v1/providers` does not list recordings until a live test proves them.

    Scope: `machines`.

    Args:
        machine_id (str):
        recording_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopRecording | Error]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        recording_id=recording_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    recording_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> DesktopRecording | Error | None:
    """Stop a screen recording

     Stops the recording and returns it. Writes one
    `machine.desktop.recording_stopped` audit log entry. A recording the machine
    does not have returns 404.

    Off by default, behind the `desktop-recordings` feature flag. While it is off
    for your account or project, this returns 403 `feature_disabled` with
    `details.feature: desktop-recordings`.

    Under zero data retention (the key, a key above it, or the project has `zdr`
    on) every recording route returns 422 `zdr_recording_refused` and calls no
    provider, because a recording keeps screen content at the provider.

    Only Daytona Linux machines record. Any other machine returns 400
    `unsupported` with `details.capability: desktop_recording`, and a machine
    without a desktop returns 400 `unsupported` with `details.capability: desktop`.
    `GET /v1/providers` does not list recordings until a live test proves them.

    Scope: `machines`.

    Args:
        machine_id (str):
        recording_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopRecording | Error
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            recording_id=recording_id,
            client=client,
        )
    ).parsed
