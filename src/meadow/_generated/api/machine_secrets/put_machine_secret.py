from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_secret import MachineSecret
from ...models.machine_secret_put import MachineSecretPut
from ...types import Response


def _get_kwargs(
    name: str,
    *,
    body: MachineSecretPut,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/machine-secrets/{name}".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineSecret:
    if response.status_code == 200:
        response_200 = MachineSecret.from_dict(response.json())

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

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | MachineSecret]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineSecretPut,
) -> Response[Error | MachineSecret]:
    """Store or replace a machine secret

     Stores the value, encrypted, with where Meadow writes it, in place of any earlier
    secret with this name. Meadow never returns the value. Every store adds 1 to
    `version`. A machine still starting with the earlier version fails its next
    provider attempt; a machine that already started keeps the copy it holds.

    `kind: env` sets `target` as an environment variable in the machine. It is 1 to
    128 of letters, digits and `_`, not starting with a digit or `MEADOW_`, and not a
    variable that would override a coding agent sign-in (such as `ANTHROPIC_API_KEY`,
    `CLAUDE_CODE_OAUTH_TOKEN`, `CODEX_API_KEY` or `GEMINI_API_KEY`).

    `kind: file` writes the value to `target`, a path relative to `$HOME` such as
    `.config/bk.yaml`, with mode 0600 and any new parent folders with mode 0700. It is
    1 to 512 bytes, with no leading `/`, no `..` segment and no control character, and
    not under `.claude`, `.codex` or `.gemini`, where Meadow writes agent sign-ins.

    `value` is 1 to 65,536 bytes; an env value holds no NUL byte. Two secrets of a
    project cannot write the same variable or file: that returns 409.
    `keys_may_use` lets an API key with the `machines` and `machine_secrets` scopes
    name the secret; left out, it is false and only owners and admins signed in to
    the dashboard can. A project stores up to 50.

    Scope: `admin`.

    Args:
        name (str):
        body (MachineSecretPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineSecret]
    """

    kwargs = _get_kwargs(
        name=name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineSecretPut,
) -> Error | MachineSecret | None:
    """Store or replace a machine secret

     Stores the value, encrypted, with where Meadow writes it, in place of any earlier
    secret with this name. Meadow never returns the value. Every store adds 1 to
    `version`. A machine still starting with the earlier version fails its next
    provider attempt; a machine that already started keeps the copy it holds.

    `kind: env` sets `target` as an environment variable in the machine. It is 1 to
    128 of letters, digits and `_`, not starting with a digit or `MEADOW_`, and not a
    variable that would override a coding agent sign-in (such as `ANTHROPIC_API_KEY`,
    `CLAUDE_CODE_OAUTH_TOKEN`, `CODEX_API_KEY` or `GEMINI_API_KEY`).

    `kind: file` writes the value to `target`, a path relative to `$HOME` such as
    `.config/bk.yaml`, with mode 0600 and any new parent folders with mode 0700. It is
    1 to 512 bytes, with no leading `/`, no `..` segment and no control character, and
    not under `.claude`, `.codex` or `.gemini`, where Meadow writes agent sign-ins.

    `value` is 1 to 65,536 bytes; an env value holds no NUL byte. Two secrets of a
    project cannot write the same variable or file: that returns 409.
    `keys_may_use` lets an API key with the `machines` and `machine_secrets` scopes
    name the secret; left out, it is false and only owners and admins signed in to
    the dashboard can. A project stores up to 50.

    Scope: `admin`.

    Args:
        name (str):
        body (MachineSecretPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineSecret
    """

    return sync_detailed(
        name=name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineSecretPut,
) -> Response[Error | MachineSecret]:
    """Store or replace a machine secret

     Stores the value, encrypted, with where Meadow writes it, in place of any earlier
    secret with this name. Meadow never returns the value. Every store adds 1 to
    `version`. A machine still starting with the earlier version fails its next
    provider attempt; a machine that already started keeps the copy it holds.

    `kind: env` sets `target` as an environment variable in the machine. It is 1 to
    128 of letters, digits and `_`, not starting with a digit or `MEADOW_`, and not a
    variable that would override a coding agent sign-in (such as `ANTHROPIC_API_KEY`,
    `CLAUDE_CODE_OAUTH_TOKEN`, `CODEX_API_KEY` or `GEMINI_API_KEY`).

    `kind: file` writes the value to `target`, a path relative to `$HOME` such as
    `.config/bk.yaml`, with mode 0600 and any new parent folders with mode 0700. It is
    1 to 512 bytes, with no leading `/`, no `..` segment and no control character, and
    not under `.claude`, `.codex` or `.gemini`, where Meadow writes agent sign-ins.

    `value` is 1 to 65,536 bytes; an env value holds no NUL byte. Two secrets of a
    project cannot write the same variable or file: that returns 409.
    `keys_may_use` lets an API key with the `machines` and `machine_secrets` scopes
    name the secret; left out, it is false and only owners and admins signed in to
    the dashboard can. A project stores up to 50.

    Scope: `admin`.

    Args:
        name (str):
        body (MachineSecretPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineSecret]
    """

    kwargs = _get_kwargs(
        name=name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineSecretPut,
) -> Error | MachineSecret | None:
    """Store or replace a machine secret

     Stores the value, encrypted, with where Meadow writes it, in place of any earlier
    secret with this name. Meadow never returns the value. Every store adds 1 to
    `version`. A machine still starting with the earlier version fails its next
    provider attempt; a machine that already started keeps the copy it holds.

    `kind: env` sets `target` as an environment variable in the machine. It is 1 to
    128 of letters, digits and `_`, not starting with a digit or `MEADOW_`, and not a
    variable that would override a coding agent sign-in (such as `ANTHROPIC_API_KEY`,
    `CLAUDE_CODE_OAUTH_TOKEN`, `CODEX_API_KEY` or `GEMINI_API_KEY`).

    `kind: file` writes the value to `target`, a path relative to `$HOME` such as
    `.config/bk.yaml`, with mode 0600 and any new parent folders with mode 0700. It is
    1 to 512 bytes, with no leading `/`, no `..` segment and no control character, and
    not under `.claude`, `.codex` or `.gemini`, where Meadow writes agent sign-ins.

    `value` is 1 to 65,536 bytes; an env value holds no NUL byte. Two secrets of a
    project cannot write the same variable or file: that returns 409.
    `keys_may_use` lets an API key with the `machines` and `machine_secrets` scopes
    name the secret; left out, it is false and only owners and admins signed in to
    the dashboard can. A project stores up to 50.

    Scope: `admin`.

    Args:
        name (str):
        body (MachineSecretPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineSecret
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            body=body,
        )
    ).parsed
