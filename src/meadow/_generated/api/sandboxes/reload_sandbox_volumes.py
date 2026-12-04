from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/volumes/reload".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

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
) -> Response[Any | Error]:
    """Reload mounted volumes

     Reloads every volume mounted in a `running` sandbox so commits made by other
    sandboxes become visible. The call blocks until the reload finishes (up to 55
    seconds on Modal; a timed-out reload may still complete in the background).
    During the reload, the mounted volume can appear empty inside that sandbox.

    Only Modal supports reloading mounted volumes today; other providers return
    400 `unsupported`. A sandbox with no mounted volumes returns 400. If files on
    a mounted volume are open in the sandbox, the provider refuses the reload and
    Meadow returns 409. The request has no body.

    Off by default, behind the `volume-reload` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Reload mounted volumes

     Reloads every volume mounted in a `running` sandbox so commits made by other
    sandboxes become visible. The call blocks until the reload finishes (up to 55
    seconds on Modal; a timed-out reload may still complete in the background).
    During the reload, the mounted volume can appear empty inside that sandbox.

    Only Modal supports reloading mounted volumes today; other providers return
    400 `unsupported`. A sandbox with no mounted volumes returns 400. If files on
    a mounted volume are open in the sandbox, the provider refuses the reload and
    Meadow returns 409. The request has no body.

    Off by default, behind the `volume-reload` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Reload mounted volumes

     Reloads every volume mounted in a `running` sandbox so commits made by other
    sandboxes become visible. The call blocks until the reload finishes (up to 55
    seconds on Modal; a timed-out reload may still complete in the background).
    During the reload, the mounted volume can appear empty inside that sandbox.

    Only Modal supports reloading mounted volumes today; other providers return
    400 `unsupported`. A sandbox with no mounted volumes returns 400. If files on
    a mounted volume are open in the sandbox, the provider refuses the reload and
    Meadow returns 409. The request has no body.

    Off by default, behind the `volume-reload` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Reload mounted volumes

     Reloads every volume mounted in a `running` sandbox so commits made by other
    sandboxes become visible. The call blocks until the reload finishes (up to 55
    seconds on Modal; a timed-out reload may still complete in the background).
    During the reload, the mounted volume can appear empty inside that sandbox.

    Only Modal supports reloading mounted volumes today; other providers return
    400 `unsupported`. A sandbox with no mounted volumes returns 400. If files on
    a mounted volume are open in the sandbox, the provider refuses the reload and
    Meadow returns 409. The request has no body.

    Off by default, behind the `volume-reload` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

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
        )
    ).parsed
