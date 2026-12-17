from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    machine_id: str,
    port: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/machines/{machine_id}/ports/{port}".format(
            machine_id=quote(str(machine_id), safe=""),
            port=quote(str(port), safe=""),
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
    machine_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """ Make a public port private again

     Ends the public access to a port that `POST` on this path made public. The
    port's URL stops admitting requests without a header. A port that is not
    public answers 204 too. The port must have been listed in `ports` at create.

    A provider that gives only a signed link Meadow does not store (Daytona)
    cannot take it back: this returns 400 `unsupported`, and the link ends at its
    `expires_at`, at most 24 hours after the publish. The default is one hour.

    Each unpublish writes the audit event `machine.port.unpublished` with the
    port and the provider.

    No feature flag turns this off, so a port published while the
    `sandbox-public-ports` feature was on can always be closed. Turning
    `allow_public_ports` off on the project does not close ports that are
    already public.

    Scope: `machines`.

    ```bash
    curl -sS -X DELETE "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID/ports/3000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        machine_id (str):
        port (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        port=port,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """ Make a public port private again

     Ends the public access to a port that `POST` on this path made public. The
    port's URL stops admitting requests without a header. A port that is not
    public answers 204 too. The port must have been listed in `ports` at create.

    A provider that gives only a signed link Meadow does not store (Daytona)
    cannot take it back: this returns 400 `unsupported`, and the link ends at its
    `expires_at`, at most 24 hours after the publish. The default is one hour.

    Each unpublish writes the audit event `machine.port.unpublished` with the
    port and the provider.

    No feature flag turns this off, so a port published while the
    `sandbox-public-ports` feature was on can always be closed. Turning
    `allow_public_ports` off on the project does not close ports that are
    already public.

    Scope: `machines`.

    ```bash
    curl -sS -X DELETE "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID/ports/3000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        machine_id (str):
        port (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """

    return sync_detailed(
        machine_id=machine_id,
        port=port,
        client=client,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """ Make a public port private again

     Ends the public access to a port that `POST` on this path made public. The
    port's URL stops admitting requests without a header. A port that is not
    public answers 204 too. The port must have been listed in `ports` at create.

    A provider that gives only a signed link Meadow does not store (Daytona)
    cannot take it back: this returns 400 `unsupported`, and the link ends at its
    `expires_at`, at most 24 hours after the publish. The default is one hour.

    Each unpublish writes the audit event `machine.port.unpublished` with the
    port and the provider.

    No feature flag turns this off, so a port published while the
    `sandbox-public-ports` feature was on can always be closed. Turning
    `allow_public_ports` off on the project does not close ports that are
    already public.

    Scope: `machines`.

    ```bash
    curl -sS -X DELETE "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID/ports/3000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        machine_id (str):
        port (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
     """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        port=port,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """ Make a public port private again

     Ends the public access to a port that `POST` on this path made public. The
    port's URL stops admitting requests without a header. A port that is not
    public answers 204 too. The port must have been listed in `ports` at create.

    A provider that gives only a signed link Meadow does not store (Daytona)
    cannot take it back: this returns 400 `unsupported`, and the link ends at its
    `expires_at`, at most 24 hours after the publish. The default is one hour.

    Each unpublish writes the audit event `machine.port.unpublished` with the
    port and the provider.

    No feature flag turns this off, so a port published while the
    `sandbox-public-ports` feature was on can always be closed. Turning
    `allow_public_ports` off on the project does not close ports that are
    already public.

    Scope: `machines`.

    ```bash
    curl -sS -X DELETE "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID/ports/3000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        machine_id (str):
        port (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
     """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            port=port,
            client=client,
        )
    ).parsed
