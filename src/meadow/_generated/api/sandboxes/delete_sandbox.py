from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.sandbox import Sandbox
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/sandboxes/{sandbox_id}".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | Sandbox:
    if response.status_code == 202:
        response_202 = Sandbox.from_dict(response.json())

        return response_202

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error | Sandbox]:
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
) -> Response[Any | Error | Sandbox]:
    """Terminate a sandbox

     Ends the sandbox at the provider. Everything in it is lost. The sandbox record
    stays and reads `terminated`, so `GET` and the list still return it.

    Meadow waits up to 15 seconds for the provider. It returns 204 when the provider
    confirms. When the provider is slower it returns 202 with the sandbox in
    `terminating`, and finishes the teardown in the background. Treat both as
    success. Poll `GET /v1/sandboxes/{sandbox_id}` if you need to see `terminated`.

    Safe to call twice: deleting a sandbox that has already ended returns 204.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | Sandbox]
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
) -> Any | Error | Sandbox | None:
    """Terminate a sandbox

     Ends the sandbox at the provider. Everything in it is lost. The sandbox record
    stays and reads `terminated`, so `GET` and the list still return it.

    Meadow waits up to 15 seconds for the provider. It returns 204 when the provider
    confirms. When the provider is slower it returns 202 with the sandbox in
    `terminating`, and finishes the teardown in the background. Treat both as
    success. Poll `GET /v1/sandboxes/{sandbox_id}` if you need to see `terminated`.

    Safe to call twice: deleting a sandbox that has already ended returns 204.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | Sandbox
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error | Sandbox]:
    """Terminate a sandbox

     Ends the sandbox at the provider. Everything in it is lost. The sandbox record
    stays and reads `terminated`, so `GET` and the list still return it.

    Meadow waits up to 15 seconds for the provider. It returns 204 when the provider
    confirms. When the provider is slower it returns 202 with the sandbox in
    `terminating`, and finishes the teardown in the background. Treat both as
    success. Poll `GET /v1/sandboxes/{sandbox_id}` if you need to see `terminated`.

    Safe to call twice: deleting a sandbox that has already ended returns 204.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | Sandbox]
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
) -> Any | Error | Sandbox | None:
    """Terminate a sandbox

     Ends the sandbox at the provider. Everything in it is lost. The sandbox record
    stays and reads `terminated`, so `GET` and the list still return it.

    Meadow waits up to 15 seconds for the provider. It returns 204 when the provider
    confirms. When the provider is slower it returns 202 with the sandbox in
    `terminating`, and finishes the teardown in the background. Treat both as
    success. Poll `GET /v1/sandboxes/{sandbox_id}` if you need to see `terminated`.

    Safe to call twice: deleting a sandbox that has already ended returns 204.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | Sandbox
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
        )
    ).parsed
