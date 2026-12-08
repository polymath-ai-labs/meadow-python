from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_sidecar import MachineSidecar
from ...models.machine_sidecar_create import MachineSidecarCreate
from ...types import Response


def _get_kwargs(
    machine_id: str,
    *,
    body: MachineSidecarCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/sidecars".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineSidecar:
    if response.status_code == 201:
        response_201 = MachineSidecar.from_dict(response.json())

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
) -> Response[Error | MachineSidecar]:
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
    body: MachineSidecarCreate,
) -> Response[Error | MachineSidecar]:
    """Start a declared sidecar again

     Starts a sidecar the machine declared in `sidecars` at create, after it ended or
    was terminated. The create held spend for each declared sidecar for the whole
    lifetime, so this holds nothing more, and a sidecar that was not declared at
    create returns 400.

    The body is a sidecar entry, with its own `command`. It may ask for no more than
    the declaration: the same `image`, a `hold` no larger, egress rules no broader
    than both the declaration and the machine's network, and only `provider_secrets`
    that were declared and that the provider key still has in its
    `allowed_provider_secrets` (403 `provider_secret_not_allowed` otherwise). A
    sidecar of that name that is running returns 409.

    Writes a `machine.sidecar_created` audit entry. Off by default, behind the
    `modal-sidecars` feature flag.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineSidecarCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineSidecar]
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
    body: MachineSidecarCreate,
) -> Error | MachineSidecar | None:
    """Start a declared sidecar again

     Starts a sidecar the machine declared in `sidecars` at create, after it ended or
    was terminated. The create held spend for each declared sidecar for the whole
    lifetime, so this holds nothing more, and a sidecar that was not declared at
    create returns 400.

    The body is a sidecar entry, with its own `command`. It may ask for no more than
    the declaration: the same `image`, a `hold` no larger, egress rules no broader
    than both the declaration and the machine's network, and only `provider_secrets`
    that were declared and that the provider key still has in its
    `allowed_provider_secrets` (403 `provider_secret_not_allowed` otherwise). A
    sidecar of that name that is running returns 409.

    Writes a `machine.sidecar_created` audit entry. Off by default, behind the
    `modal-sidecars` feature flag.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineSidecarCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineSidecar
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
    body: MachineSidecarCreate,
) -> Response[Error | MachineSidecar]:
    """Start a declared sidecar again

     Starts a sidecar the machine declared in `sidecars` at create, after it ended or
    was terminated. The create held spend for each declared sidecar for the whole
    lifetime, so this holds nothing more, and a sidecar that was not declared at
    create returns 400.

    The body is a sidecar entry, with its own `command`. It may ask for no more than
    the declaration: the same `image`, a `hold` no larger, egress rules no broader
    than both the declaration and the machine's network, and only `provider_secrets`
    that were declared and that the provider key still has in its
    `allowed_provider_secrets` (403 `provider_secret_not_allowed` otherwise). A
    sidecar of that name that is running returns 409.

    Writes a `machine.sidecar_created` audit entry. Off by default, behind the
    `modal-sidecars` feature flag.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineSidecarCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineSidecar]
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
    body: MachineSidecarCreate,
) -> Error | MachineSidecar | None:
    """Start a declared sidecar again

     Starts a sidecar the machine declared in `sidecars` at create, after it ended or
    was terminated. The create held spend for each declared sidecar for the whole
    lifetime, so this holds nothing more, and a sidecar that was not declared at
    create returns 400.

    The body is a sidecar entry, with its own `command`. It may ask for no more than
    the declaration: the same `image`, a `hold` no larger, egress rules no broader
    than both the declaration and the machine's network, and only `provider_secrets`
    that were declared and that the provider key still has in its
    `allowed_provider_secrets` (403 `provider_secret_not_allowed` otherwise). A
    sidecar of that name that is running returns 409.

    Writes a `machine.sidecar_created` audit entry. Off by default, behind the
    `modal-sidecars` feature flag.

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachineSidecarCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineSidecar
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            body=body,
        )
    ).parsed
