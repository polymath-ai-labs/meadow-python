from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.desktop_actions_request import DesktopActionsRequest
from ...models.desktop_actions_result import DesktopActionsResult
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    machine_id: str,
    *,
    body: DesktopActionsRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/desktop/actions".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DesktopActionsResult | Error:
    if response.status_code == 200:
        response_200 = DesktopActionsResult.from_dict(response.json())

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
) -> Response[DesktopActionsResult | Error]:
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
    body: DesktopActionsRequest,
) -> Response[DesktopActionsResult | Error]:
    """Send several inputs to the machine's desktop and take a picture

     Sends up to 20 inputs in order in one call, then with `screenshot_after: true`
    returns a picture of the screen in the same answer. An agent's act and observe
    step takes one call instead of two. Meadow starts the display first when it is
    not running.

    Each entry of `actions` is a `DesktopInput` and follows the rules of
    `POST .../desktop/input`. An invalid entry returns 400 with `param` naming it,
    such as `actions[2].y`, and sends nothing. `wait_ms` (0 to 1000, default 0) is
    how long Meadow waits after each input, so the screen can settle. If an input
    fails, Meadow sends none after it and returns that error; the inputs before it
    were sent.

    `format`, `quality` and `scale` shape the picture as on
    `GET .../desktop/screen`, and need `screenshot_after: true`. As on the single
    routes, extra input types and `format`, `quality` and `scale` require the
    `desktop-extras` feature flag (403 `feature_disabled` while off).

    Behind the `desktop-actions` feature flag (403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):
        body (DesktopActionsRequest): The body of `POST
            /v1/machines/{machine_id}/desktop/actions`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopActionsResult | Error]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DesktopActionsRequest,
) -> DesktopActionsResult | Error | None:
    """Send several inputs to the machine's desktop and take a picture

     Sends up to 20 inputs in order in one call, then with `screenshot_after: true`
    returns a picture of the screen in the same answer. An agent's act and observe
    step takes one call instead of two. Meadow starts the display first when it is
    not running.

    Each entry of `actions` is a `DesktopInput` and follows the rules of
    `POST .../desktop/input`. An invalid entry returns 400 with `param` naming it,
    such as `actions[2].y`, and sends nothing. `wait_ms` (0 to 1000, default 0) is
    how long Meadow waits after each input, so the screen can settle. If an input
    fails, Meadow sends none after it and returns that error; the inputs before it
    were sent.

    `format`, `quality` and `scale` shape the picture as on
    `GET .../desktop/screen`, and need `screenshot_after: true`. As on the single
    routes, extra input types and `format`, `quality` and `scale` require the
    `desktop-extras` feature flag (403 `feature_disabled` while off).

    Behind the `desktop-actions` feature flag (403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):
        body (DesktopActionsRequest): The body of `POST
            /v1/machines/{machine_id}/desktop/actions`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopActionsResult | Error
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DesktopActionsRequest,
) -> Response[DesktopActionsResult | Error]:
    """Send several inputs to the machine's desktop and take a picture

     Sends up to 20 inputs in order in one call, then with `screenshot_after: true`
    returns a picture of the screen in the same answer. An agent's act and observe
    step takes one call instead of two. Meadow starts the display first when it is
    not running.

    Each entry of `actions` is a `DesktopInput` and follows the rules of
    `POST .../desktop/input`. An invalid entry returns 400 with `param` naming it,
    such as `actions[2].y`, and sends nothing. `wait_ms` (0 to 1000, default 0) is
    how long Meadow waits after each input, so the screen can settle. If an input
    fails, Meadow sends none after it and returns that error; the inputs before it
    were sent.

    `format`, `quality` and `scale` shape the picture as on
    `GET .../desktop/screen`, and need `screenshot_after: true`. As on the single
    routes, extra input types and `format`, `quality` and `scale` require the
    `desktop-extras` feature flag (403 `feature_disabled` while off).

    Behind the `desktop-actions` feature flag (403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):
        body (DesktopActionsRequest): The body of `POST
            /v1/machines/{machine_id}/desktop/actions`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopActionsResult | Error]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DesktopActionsRequest,
) -> DesktopActionsResult | Error | None:
    """Send several inputs to the machine's desktop and take a picture

     Sends up to 20 inputs in order in one call, then with `screenshot_after: true`
    returns a picture of the screen in the same answer. An agent's act and observe
    step takes one call instead of two. Meadow starts the display first when it is
    not running.

    Each entry of `actions` is a `DesktopInput` and follows the rules of
    `POST .../desktop/input`. An invalid entry returns 400 with `param` naming it,
    such as `actions[2].y`, and sends nothing. `wait_ms` (0 to 1000, default 0) is
    how long Meadow waits after each input, so the screen can settle. If an input
    fails, Meadow sends none after it and returns that error; the inputs before it
    were sent.

    `format`, `quality` and `scale` shape the picture as on
    `GET .../desktop/screen`, and need `screenshot_after: true`. As on the single
    routes, extra input types and `format`, `quality` and `scale` require the
    `desktop-extras` feature flag (403 `feature_disabled` while off).

    Behind the `desktop-actions` feature flag (403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):
        body (DesktopActionsRequest): The body of `POST
            /v1/machines/{machine_id}/desktop/actions`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopActionsResult | Error
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            body=body,
        )
    ).parsed
