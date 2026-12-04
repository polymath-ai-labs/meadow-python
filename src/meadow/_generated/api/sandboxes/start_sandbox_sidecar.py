from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.sandbox_sidecar import SandboxSidecar
from ...models.sandbox_sidecar_create import SandboxSidecarCreate
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    *,
    body: SandboxSidecarCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/sidecars".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SandboxSidecar:
    if response.status_code == 201:
        response_201 = SandboxSidecar.from_dict(response.json())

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
) -> Response[Error | SandboxSidecar]:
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
    body: SandboxSidecarCreate,
) -> Response[Error | SandboxSidecar]:
    """Start a declared sidecar again

     Starts a sidecar the sandbox declared in `sidecars` at create, after it ended or
    was terminated. The create held spend for each declared sidecar for the whole
    lifetime, so this holds nothing more, and a sidecar that was not declared at
    create returns 400.

    The body is a sidecar entry, with its own `command`. It may ask for no more than
    the declaration: the same `image`, a `hold` no larger, egress rules no broader
    than both the declaration and the sandbox's network, and only `provider_secrets`
    that were declared and that the provider key still has in its
    `allowed_provider_secrets` (403 `provider_secret_not_allowed` otherwise). A
    sidecar of that name that is running returns 409.

    Writes a `sandbox.sidecar_created` audit entry. Off by default, behind the
    `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (SandboxSidecarCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SandboxSidecar]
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
    body: SandboxSidecarCreate,
) -> Error | SandboxSidecar | None:
    """Start a declared sidecar again

     Starts a sidecar the sandbox declared in `sidecars` at create, after it ended or
    was terminated. The create held spend for each declared sidecar for the whole
    lifetime, so this holds nothing more, and a sidecar that was not declared at
    create returns 400.

    The body is a sidecar entry, with its own `command`. It may ask for no more than
    the declaration: the same `image`, a `hold` no larger, egress rules no broader
    than both the declaration and the sandbox's network, and only `provider_secrets`
    that were declared and that the provider key still has in its
    `allowed_provider_secrets` (403 `provider_secret_not_allowed` otherwise). A
    sidecar of that name that is running returns 409.

    Writes a `sandbox.sidecar_created` audit entry. Off by default, behind the
    `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (SandboxSidecarCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SandboxSidecar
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
    body: SandboxSidecarCreate,
) -> Response[Error | SandboxSidecar]:
    """Start a declared sidecar again

     Starts a sidecar the sandbox declared in `sidecars` at create, after it ended or
    was terminated. The create held spend for each declared sidecar for the whole
    lifetime, so this holds nothing more, and a sidecar that was not declared at
    create returns 400.

    The body is a sidecar entry, with its own `command`. It may ask for no more than
    the declaration: the same `image`, a `hold` no larger, egress rules no broader
    than both the declaration and the sandbox's network, and only `provider_secrets`
    that were declared and that the provider key still has in its
    `allowed_provider_secrets` (403 `provider_secret_not_allowed` otherwise). A
    sidecar of that name that is running returns 409.

    Writes a `sandbox.sidecar_created` audit entry. Off by default, behind the
    `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (SandboxSidecarCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SandboxSidecar]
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
    body: SandboxSidecarCreate,
) -> Error | SandboxSidecar | None:
    """Start a declared sidecar again

     Starts a sidecar the sandbox declared in `sidecars` at create, after it ended or
    was terminated. The create held spend for each declared sidecar for the whole
    lifetime, so this holds nothing more, and a sidecar that was not declared at
    create returns 400.

    The body is a sidecar entry, with its own `command`. It may ask for no more than
    the declaration: the same `image`, a `hold` no larger, egress rules no broader
    than both the declaration and the sandbox's network, and only `provider_secrets`
    that were declared and that the provider key still has in its
    `allowed_provider_secrets` (403 `provider_secret_not_allowed` otherwise). A
    sidecar of that name that is running returns 409.

    Writes a `sandbox.sidecar_created` audit entry. Off by default, behind the
    `modal-sidecars` feature flag.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (SandboxSidecarCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SandboxSidecar
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            body=body,
        )
    ).parsed
