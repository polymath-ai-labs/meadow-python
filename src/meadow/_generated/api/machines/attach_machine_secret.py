from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.attach_machine_secret_request import AttachMachineSecretRequest
from ...models.error import Error
from ...models.machine import Machine
from ...types import Response


def _get_kwargs(
    machine_id: str,
    *,
    body: AttachMachineSecretRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/machine-secrets".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Machine:
    if response.status_code == 200:
        response_200 = Machine.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Machine]:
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
    body: AttachMachineSecretRequest,
) -> Response[Error | Machine]:
    """Attach a machine secret to a running machine

     Writes one of the project's machine secrets into a `running` machine without
    recreating it. Before writing, Meadow marks the machine as holding Meadow
    credentials, so snapshots, forks and persistent Mac copies are refused from then
    on, even when the write fails.

    A `file` secret is uploaded to its path under `$HOME` with mode 0600. An `env`
    secret is set in the machine's default environment on providers that support
    runtime env updates (Daytona); on other providers it returns 400 `unsupported`:
    name it in `machine_secrets` at create, or store it as a `file` secret.

    Returns 409 `conflict` if the machine is not `running` or already holds the
    secret, and 400 if the machine has sidecars or its create `env` sets the same
    variable. Records a `machine_secret.used` audit log entry.

    Scope: `machines` and `machine_secrets`, and for an API key the secret must have
    `keys_may_use: true`; or a signed-in owner or admin in the dashboard (with
    `x-meadow-project`).

    Args:
        machine_id (str):
        body (AttachMachineSecretRequest): Request body for `POST
            /v1/machines/{machine_id}/machine-secrets`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Machine]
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
    body: AttachMachineSecretRequest,
) -> Error | Machine | None:
    """Attach a machine secret to a running machine

     Writes one of the project's machine secrets into a `running` machine without
    recreating it. Before writing, Meadow marks the machine as holding Meadow
    credentials, so snapshots, forks and persistent Mac copies are refused from then
    on, even when the write fails.

    A `file` secret is uploaded to its path under `$HOME` with mode 0600. An `env`
    secret is set in the machine's default environment on providers that support
    runtime env updates (Daytona); on other providers it returns 400 `unsupported`:
    name it in `machine_secrets` at create, or store it as a `file` secret.

    Returns 409 `conflict` if the machine is not `running` or already holds the
    secret, and 400 if the machine has sidecars or its create `env` sets the same
    variable. Records a `machine_secret.used` audit log entry.

    Scope: `machines` and `machine_secrets`, and for an API key the secret must have
    `keys_may_use: true`; or a signed-in owner or admin in the dashboard (with
    `x-meadow-project`).

    Args:
        machine_id (str):
        body (AttachMachineSecretRequest): Request body for `POST
            /v1/machines/{machine_id}/machine-secrets`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Machine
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
    body: AttachMachineSecretRequest,
) -> Response[Error | Machine]:
    """Attach a machine secret to a running machine

     Writes one of the project's machine secrets into a `running` machine without
    recreating it. Before writing, Meadow marks the machine as holding Meadow
    credentials, so snapshots, forks and persistent Mac copies are refused from then
    on, even when the write fails.

    A `file` secret is uploaded to its path under `$HOME` with mode 0600. An `env`
    secret is set in the machine's default environment on providers that support
    runtime env updates (Daytona); on other providers it returns 400 `unsupported`:
    name it in `machine_secrets` at create, or store it as a `file` secret.

    Returns 409 `conflict` if the machine is not `running` or already holds the
    secret, and 400 if the machine has sidecars or its create `env` sets the same
    variable. Records a `machine_secret.used` audit log entry.

    Scope: `machines` and `machine_secrets`, and for an API key the secret must have
    `keys_may_use: true`; or a signed-in owner or admin in the dashboard (with
    `x-meadow-project`).

    Args:
        machine_id (str):
        body (AttachMachineSecretRequest): Request body for `POST
            /v1/machines/{machine_id}/machine-secrets`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Machine]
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
    body: AttachMachineSecretRequest,
) -> Error | Machine | None:
    """Attach a machine secret to a running machine

     Writes one of the project's machine secrets into a `running` machine without
    recreating it. Before writing, Meadow marks the machine as holding Meadow
    credentials, so snapshots, forks and persistent Mac copies are refused from then
    on, even when the write fails.

    A `file` secret is uploaded to its path under `$HOME` with mode 0600. An `env`
    secret is set in the machine's default environment on providers that support
    runtime env updates (Daytona); on other providers it returns 400 `unsupported`:
    name it in `machine_secrets` at create, or store it as a `file` secret.

    Returns 409 `conflict` if the machine is not `running` or already holds the
    secret, and 400 if the machine has sidecars or its create `env` sets the same
    variable. Records a `machine_secret.used` audit log entry.

    Scope: `machines` and `machine_secrets`, and for an API key the secret must have
    `keys_may_use: true`; or a signed-in owner or admin in the dashboard (with
    `x-meadow-project`).

    Args:
        machine_id (str):
        body (AttachMachineSecretRequest): Request body for `POST
            /v1/machines/{machine_id}/machine-secrets`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Machine
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            body=body,
        )
    ).parsed
