from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.mcp_secret import MCPSecret
from ...models.mcp_secret_put import MCPSecretPut
from ...types import Response


def _get_kwargs(
    name: str,
    *,
    body: MCPSecretPut,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/mcp-secrets/{name}".format(
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MCPSecret:
    if response.status_code == 200:
        response_200 = MCPSecret.from_dict(response.json())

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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | MCPSecret]:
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
    body: MCPSecretPut,
) -> Response[Error | MCPSecret]:
    """Store or replace an MCP secret

     Stores a third-party MCP server's key, encrypted, bound to one E2B provider key,
    one MCP server and one configuration field, in place of any earlier secret with
    this name. Meadow never returns the value. A create sends it only to E2B, with
    that E2B key, in that field of that server's configuration. Replacing a secret
    fails every create that named it and has not reached E2B yet. Storing a new
    credential on the E2B key deletes the MCP secrets bound to it.

    `value` is 1 to 4096 bytes with no control character. `provider_key` is the
    name of a stored `e2b` key the project may use. `server` is the MCP server's
    name in E2B's gateway, such as `exa`. `field` is the configuration field, such
    as `apiKey`. `keys_may_use` lets an API key with the `egress_secrets` scope name
    the secret in a create; left out, it is false and only owners and admins signed
    in to the dashboard can. A project stores up to 50.

    Behind the feature flag `e2b-mcp-gateway`. Scope: `admin`.

    Args:
        name (str):
        body (MCPSecretPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MCPSecret]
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
    body: MCPSecretPut,
) -> Error | MCPSecret | None:
    """Store or replace an MCP secret

     Stores a third-party MCP server's key, encrypted, bound to one E2B provider key,
    one MCP server and one configuration field, in place of any earlier secret with
    this name. Meadow never returns the value. A create sends it only to E2B, with
    that E2B key, in that field of that server's configuration. Replacing a secret
    fails every create that named it and has not reached E2B yet. Storing a new
    credential on the E2B key deletes the MCP secrets bound to it.

    `value` is 1 to 4096 bytes with no control character. `provider_key` is the
    name of a stored `e2b` key the project may use. `server` is the MCP server's
    name in E2B's gateway, such as `exa`. `field` is the configuration field, such
    as `apiKey`. `keys_may_use` lets an API key with the `egress_secrets` scope name
    the secret in a create; left out, it is false and only owners and admins signed
    in to the dashboard can. A project stores up to 50.

    Behind the feature flag `e2b-mcp-gateway`. Scope: `admin`.

    Args:
        name (str):
        body (MCPSecretPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MCPSecret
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
    body: MCPSecretPut,
) -> Response[Error | MCPSecret]:
    """Store or replace an MCP secret

     Stores a third-party MCP server's key, encrypted, bound to one E2B provider key,
    one MCP server and one configuration field, in place of any earlier secret with
    this name. Meadow never returns the value. A create sends it only to E2B, with
    that E2B key, in that field of that server's configuration. Replacing a secret
    fails every create that named it and has not reached E2B yet. Storing a new
    credential on the E2B key deletes the MCP secrets bound to it.

    `value` is 1 to 4096 bytes with no control character. `provider_key` is the
    name of a stored `e2b` key the project may use. `server` is the MCP server's
    name in E2B's gateway, such as `exa`. `field` is the configuration field, such
    as `apiKey`. `keys_may_use` lets an API key with the `egress_secrets` scope name
    the secret in a create; left out, it is false and only owners and admins signed
    in to the dashboard can. A project stores up to 50.

    Behind the feature flag `e2b-mcp-gateway`. Scope: `admin`.

    Args:
        name (str):
        body (MCPSecretPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MCPSecret]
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
    body: MCPSecretPut,
) -> Error | MCPSecret | None:
    """Store or replace an MCP secret

     Stores a third-party MCP server's key, encrypted, bound to one E2B provider key,
    one MCP server and one configuration field, in place of any earlier secret with
    this name. Meadow never returns the value. A create sends it only to E2B, with
    that E2B key, in that field of that server's configuration. Replacing a secret
    fails every create that named it and has not reached E2B yet. Storing a new
    credential on the E2B key deletes the MCP secrets bound to it.

    `value` is 1 to 4096 bytes with no control character. `provider_key` is the
    name of a stored `e2b` key the project may use. `server` is the MCP server's
    name in E2B's gateway, such as `exa`. `field` is the configuration field, such
    as `apiKey`. `keys_may_use` lets an API key with the `egress_secrets` scope name
    the secret in a create; left out, it is false and only owners and admins signed
    in to the dashboard can. A project stores up to 50.

    Behind the feature flag `e2b-mcp-gateway`. Scope: `admin`.

    Args:
        name (str):
        body (MCPSecretPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MCPSecret
    """

    return (
        await asyncio_detailed(
            name=name,
            client=client,
            body=body,
        )
    ).parsed
