from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.desktop_a11y_tree import DesktopA11YTree
from ...models.error import Error
from ...models.get_desktop_a11y_tree_scope import GetDesktopA11YTreeScope
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    scope: GetDesktopA11YTreeScope | Unset = UNSET,
    pid: int | Unset = UNSET,
    max_depth: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_scope: str | Unset = UNSET
    if not isinstance(scope, Unset):
        json_scope = scope.value

    params["scope"] = json_scope

    params["pid"] = pid

    params["max_depth"] = max_depth

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/desktop/a11y/tree".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DesktopA11YTree | Error:
    if response.status_code == 200:
        response_200 = DesktopA11YTree.from_dict(response.json())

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
) -> Response[DesktopA11YTree | Error]:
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
    scope: GetDesktopA11YTreeScope | Unset = UNSET,
    pid: int | Unset = UNSET,
    max_depth: int | Unset = UNSET,
) -> Response[DesktopA11YTree | Error]:
    """Read the desktop accessibility tree

     Returns the UI accessibility tree (AT-SPI on Daytona Linux, Accessibility API on
    Daytona macOS). E2B returns 400 `unsupported`.
    Behind the `desktop-extras` feature flag (403 `feature_disabled` while off).

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        scope (GetDesktopA11YTreeScope | Unset):
        pid (int | Unset):
        max_depth (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopA11YTree | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        scope=scope,
        pid=pid,
        max_depth=max_depth,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    scope: GetDesktopA11YTreeScope | Unset = UNSET,
    pid: int | Unset = UNSET,
    max_depth: int | Unset = UNSET,
) -> DesktopA11YTree | Error | None:
    """Read the desktop accessibility tree

     Returns the UI accessibility tree (AT-SPI on Daytona Linux, Accessibility API on
    Daytona macOS). E2B returns 400 `unsupported`.
    Behind the `desktop-extras` feature flag (403 `feature_disabled` while off).

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        scope (GetDesktopA11YTreeScope | Unset):
        pid (int | Unset):
        max_depth (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopA11YTree | Error
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        scope=scope,
        pid=pid,
        max_depth=max_depth,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    scope: GetDesktopA11YTreeScope | Unset = UNSET,
    pid: int | Unset = UNSET,
    max_depth: int | Unset = UNSET,
) -> Response[DesktopA11YTree | Error]:
    """Read the desktop accessibility tree

     Returns the UI accessibility tree (AT-SPI on Daytona Linux, Accessibility API on
    Daytona macOS). E2B returns 400 `unsupported`.
    Behind the `desktop-extras` feature flag (403 `feature_disabled` while off).

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        scope (GetDesktopA11YTreeScope | Unset):
        pid (int | Unset):
        max_depth (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopA11YTree | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        scope=scope,
        pid=pid,
        max_depth=max_depth,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    scope: GetDesktopA11YTreeScope | Unset = UNSET,
    pid: int | Unset = UNSET,
    max_depth: int | Unset = UNSET,
) -> DesktopA11YTree | Error | None:
    """Read the desktop accessibility tree

     Returns the UI accessibility tree (AT-SPI on Daytona Linux, Accessibility API on
    Daytona macOS). E2B returns 400 `unsupported`.
    Behind the `desktop-extras` feature flag (403 `feature_disabled` while off).

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        scope (GetDesktopA11YTreeScope | Unset):
        pid (int | Unset):
        max_depth (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopA11YTree | Error
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            scope=scope,
            pid=pid,
            max_depth=max_depth,
        )
    ).parsed
