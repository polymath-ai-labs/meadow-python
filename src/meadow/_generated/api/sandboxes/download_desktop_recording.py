from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    recording_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/desktop/recordings/{recording_id}/download".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
            recording_id=quote(str(recording_id), safe=""),
        ),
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sandbox_id: str,
    recording_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error]:
    """Download a screen recording

     Streams the recording's video from the provider to you. Meadow passes the bytes
    through and stores none of them, on disk or in a log. The answer is
    `Content-Type: video/mp4` whatever the provider sent, with
    `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`, so a
    browser saves the file and never renders it. Stop the recording first:
    a running recording's file is incomplete. The download counts as activity for
    `idle_timeout_seconds` until it ends.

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
        recording_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        recording_id=recording_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    recording_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | None:
    """Download a screen recording

     Streams the recording's video from the provider to you. Meadow passes the bytes
    through and stores none of them, on disk or in a log. The answer is
    `Content-Type: video/mp4` whatever the provider sent, with
    `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`, so a
    browser saves the file and never renders it. Stop the recording first:
    a running recording's file is incomplete. The download counts as activity for
    `idle_timeout_seconds` until it ends.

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
        recording_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        recording_id=recording_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    recording_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error]:
    """Download a screen recording

     Streams the recording's video from the provider to you. Meadow passes the bytes
    through and stores none of them, on disk or in a log. The answer is
    `Content-Type: video/mp4` whatever the provider sent, with
    `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`, so a
    browser saves the file and never renders it. Stop the recording first:
    a running recording's file is incomplete. The download counts as activity for
    `idle_timeout_seconds` until it ends.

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
        recording_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        recording_id=recording_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    recording_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | None:
    """Download a screen recording

     Streams the recording's video from the provider to you. Meadow passes the bytes
    through and stores none of them, on disk or in a log. The answer is
    `Content-Type: video/mp4` whatever the provider sent, with
    `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`, so a
    browser saves the file and never renders it. Stop the recording first:
    a running recording's file is incomplete. The download counts as activity for
    `idle_timeout_seconds` until it ends.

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
        recording_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            recording_id=recording_id,
            client=client,
        )
    ).parsed
