from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.mcp_gateway_token import MCPGatewayToken
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/mcp/token".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MCPGatewayToken:
    if response.status_code == 200:
        response_200 = MCPGatewayToken.from_dict(response.json())

        return response_200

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
) -> Response[Error | MCPGatewayToken]:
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
) -> Response[Error | MCPGatewayToken]:
    """ Get the address and token of the sandbox's MCP gateway

     Returns the URL of the sandbox's MCP gateway and the bearer token it checks,
    for a sandbox created with `provider.options.e2b.mcp`. Meadow reads the token
    from the sandbox at E2B on each call and never stores it: not in its database,
    on the sandbox, in lists, webhooks, `Idempotency-Key` records or logs. Anyone
    with the URL and token can call the sandbox's MCP servers, with the keys they
    were configured with, until the sandbox ends. Do not log them.

    The sandbox must be running. A sandbox that has no MCP gateway, or that the
    key cannot reach, returns 404. Each instance of Meadow answers at most 30
    calls a minute for one sandbox; past that it returns 429 with `retry-after`.
    Behind the feature flag `e2b-mcp-gateway`: while it is off this returns 403
    `feature_disabled`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/mcp/token" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MCPGatewayToken]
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
) -> Error | MCPGatewayToken | None:
    """ Get the address and token of the sandbox's MCP gateway

     Returns the URL of the sandbox's MCP gateway and the bearer token it checks,
    for a sandbox created with `provider.options.e2b.mcp`. Meadow reads the token
    from the sandbox at E2B on each call and never stores it: not in its database,
    on the sandbox, in lists, webhooks, `Idempotency-Key` records or logs. Anyone
    with the URL and token can call the sandbox's MCP servers, with the keys they
    were configured with, until the sandbox ends. Do not log them.

    The sandbox must be running. A sandbox that has no MCP gateway, or that the
    key cannot reach, returns 404. Each instance of Meadow answers at most 30
    calls a minute for one sandbox; past that it returns 429 with `retry-after`.
    Behind the feature flag `e2b-mcp-gateway`: while it is off this returns 403
    `feature_disabled`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/mcp/token" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MCPGatewayToken
     """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | MCPGatewayToken]:
    """ Get the address and token of the sandbox's MCP gateway

     Returns the URL of the sandbox's MCP gateway and the bearer token it checks,
    for a sandbox created with `provider.options.e2b.mcp`. Meadow reads the token
    from the sandbox at E2B on each call and never stores it: not in its database,
    on the sandbox, in lists, webhooks, `Idempotency-Key` records or logs. Anyone
    with the URL and token can call the sandbox's MCP servers, with the keys they
    were configured with, until the sandbox ends. Do not log them.

    The sandbox must be running. A sandbox that has no MCP gateway, or that the
    key cannot reach, returns 404. Each instance of Meadow answers at most 30
    calls a minute for one sandbox; past that it returns 429 with `retry-after`.
    Behind the feature flag `e2b-mcp-gateway`: while it is off this returns 403
    `feature_disabled`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/mcp/token" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MCPGatewayToken]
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
) -> Error | MCPGatewayToken | None:
    """ Get the address and token of the sandbox's MCP gateway

     Returns the URL of the sandbox's MCP gateway and the bearer token it checks,
    for a sandbox created with `provider.options.e2b.mcp`. Meadow reads the token
    from the sandbox at E2B on each call and never stores it: not in its database,
    on the sandbox, in lists, webhooks, `Idempotency-Key` records or logs. Anyone
    with the URL and token can call the sandbox's MCP servers, with the keys they
    were configured with, until the sandbox ends. Do not log them.

    The sandbox must be running. A sandbox that has no MCP gateway, or that the
    key cannot reach, returns 404. Each instance of Meadow answers at most 30
    calls a minute for one sandbox; past that it returns 429 with `retry-after`.
    Behind the feature flag `e2b-mcp-gateway`: while it is off this returns 403
    `feature_disabled`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/mcp/token" \\
      -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MCPGatewayToken
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
        )
    ).parsed
