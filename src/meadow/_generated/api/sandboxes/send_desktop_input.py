from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.desktop_input import DesktopInput
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    *,
    body: DesktopInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/desktop/input".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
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
    body: DesktopInput,
) -> Response[Any | Error]:
    """Send one input to the sandbox's desktop

     Sends a click, a drag, a scroll, text or a key press. Meadow starts the display
    first when it is not running. A `click` needs `x` and `y`; a `drag` also needs
    `to_x` and `to_y`; a `scroll` needs `x`, `y` and `direction`, and scrolls
    `amount` steps (default 1); `text` needs `text`; a `key` needs `keys`. A missing
    field returns 400 `parameter_missing`. A negative position, an empty `text` or
    key, or a key name the provider does not know returns 400 `parameter_invalid`.
    A sandbox without a desktop returns 400 `unsupported`, as for
    `GET .../desktop/screen`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (DesktopInput): The body of `POST /v1/sandboxes/{sandbox_id}/desktop/input`. Unknown
            fields return 400. Extra input types and click options (`button`, `double`, `mouse_move`,
            `mouse_down`, `mouse_up`, `key_down`, `key_up`, `hotkey`) require the `desktop-extras`
            feature flag.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: DesktopInput,
) -> Any | Error | None:
    """Send one input to the sandbox's desktop

     Sends a click, a drag, a scroll, text or a key press. Meadow starts the display
    first when it is not running. A `click` needs `x` and `y`; a `drag` also needs
    `to_x` and `to_y`; a `scroll` needs `x`, `y` and `direction`, and scrolls
    `amount` steps (default 1); `text` needs `text`; a `key` needs `keys`. A missing
    field returns 400 `parameter_missing`. A negative position, an empty `text` or
    key, or a key name the provider does not know returns 400 `parameter_invalid`.
    A sandbox without a desktop returns 400 `unsupported`, as for
    `GET .../desktop/screen`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (DesktopInput): The body of `POST /v1/sandboxes/{sandbox_id}/desktop/input`. Unknown
            fields return 400. Extra input types and click options (`button`, `double`, `mouse_move`,
            `mouse_down`, `mouse_up`, `key_down`, `key_up`, `hotkey`) require the `desktop-extras`
            feature flag.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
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
    body: DesktopInput,
) -> Response[Any | Error]:
    """Send one input to the sandbox's desktop

     Sends a click, a drag, a scroll, text or a key press. Meadow starts the display
    first when it is not running. A `click` needs `x` and `y`; a `drag` also needs
    `to_x` and `to_y`; a `scroll` needs `x`, `y` and `direction`, and scrolls
    `amount` steps (default 1); `text` needs `text`; a `key` needs `keys`. A missing
    field returns 400 `parameter_missing`. A negative position, an empty `text` or
    key, or a key name the provider does not know returns 400 `parameter_invalid`.
    A sandbox without a desktop returns 400 `unsupported`, as for
    `GET .../desktop/screen`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (DesktopInput): The body of `POST /v1/sandboxes/{sandbox_id}/desktop/input`. Unknown
            fields return 400. Extra input types and click options (`button`, `double`, `mouse_move`,
            `mouse_down`, `mouse_up`, `key_down`, `key_up`, `hotkey`) require the `desktop-extras`
            feature flag.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: DesktopInput,
) -> Any | Error | None:
    """Send one input to the sandbox's desktop

     Sends a click, a drag, a scroll, text or a key press. Meadow starts the display
    first when it is not running. A `click` needs `x` and `y`; a `drag` also needs
    `to_x` and `to_y`; a `scroll` needs `x`, `y` and `direction`, and scrolls
    `amount` steps (default 1); `text` needs `text`; a `key` needs `keys`. A missing
    field returns 400 `parameter_missing`. A negative position, an empty `text` or
    key, or a key name the provider does not know returns 400 `parameter_invalid`.
    A sandbox without a desktop returns 400 `unsupported`, as for
    `GET .../desktop/screen`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (DesktopInput): The body of `POST /v1/sandboxes/{sandbox_id}/desktop/input`. Unknown
            fields return 400. Extra input types and click options (`button`, `double`, `mouse_move`,
            `mouse_down`, `mouse_up`, `key_down`, `key_up`, `hotkey`) require the `desktop-extras`
            feature flag.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            body=body,
        )
    ).parsed
