from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.desktop_window_list import DesktopWindowList
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    application: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["application"] = application

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/sandboxes/{sandbox_id}/desktop/windows".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> DesktopWindowList | Error:
    if response.status_code == 200:
        response_200 = DesktopWindowList.from_dict(response.json())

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
) -> Response[DesktopWindowList | Error]:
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
    application: str | Unset = UNSET,
) -> Response[DesktopWindowList | Error]:
    """List open windows on the sandbox desktop

     Lists open windows on the sandbox desktop. Optional query parameter `application`
    filters by application class (E2B) or window title substring (Daytona).
    Behind the `desktop-extras` feature flag (403 `feature_disabled` while off).

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        application (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopWindowList | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        application=application,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    application: str | Unset = UNSET,
) -> DesktopWindowList | Error | None:
    """List open windows on the sandbox desktop

     Lists open windows on the sandbox desktop. Optional query parameter `application`
    filters by application class (E2B) or window title substring (Daytona).
    Behind the `desktop-extras` feature flag (403 `feature_disabled` while off).

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        application (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopWindowList | Error
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        application=application,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    application: str | Unset = UNSET,
) -> Response[DesktopWindowList | Error]:
    """List open windows on the sandbox desktop

     Lists open windows on the sandbox desktop. Optional query parameter `application`
    filters by application class (E2B) or window title substring (Daytona).
    Behind the `desktop-extras` feature flag (403 `feature_disabled` while off).

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        application (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DesktopWindowList | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        application=application,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    application: str | Unset = UNSET,
) -> DesktopWindowList | Error | None:
    """List open windows on the sandbox desktop

     Lists open windows on the sandbox desktop. Optional query parameter `application`
    filters by application class (E2B) or window title substring (Daytona).
    Behind the `desktop-extras` feature flag (403 `feature_disabled` while off).

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        application (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DesktopWindowList | Error
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            application=application,
        )
    ).parsed
