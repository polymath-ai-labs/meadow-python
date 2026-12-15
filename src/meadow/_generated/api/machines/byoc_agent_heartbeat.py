from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.byoc_agent_heartbeat_request import BYOCAgentHeartbeatRequest
from ...models.byoc_agent_heartbeat_response import BYOCAgentHeartbeatResponse
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: BYOCAgentHeartbeatRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/byoc/agent/heartbeat",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BYOCAgentHeartbeatResponse | Error | None:
    if response.status_code == 200:
        response_200 = BYOCAgentHeartbeatResponse.from_dict(response.json())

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

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[BYOCAgentHeartbeatResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BYOCAgentHeartbeatRequest,
) -> Response[BYOCAgentHeartbeatResponse | Error]:
    """Report a BYOC node agent heartbeat

     Stateless outbound HTTPS heartbeat from an enrolled BYOC node agent.
    Authenticated with Ed25519 request signature headers (`X-Meadow-Node-Id`,
    `X-Meadow-Node-Epoch`, `X-Meadow-Timestamp`, `X-Meadow-Nonce`, and
    `X-Meadow-Signature`) over method, path, node id, epoch, timestamp, nonce, and
    body SHA-256. Never accepts a Meadow API key.

    Args:
        body (BYOCAgentHeartbeatRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BYOCAgentHeartbeatResponse | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: BYOCAgentHeartbeatRequest,
) -> BYOCAgentHeartbeatResponse | Error | None:
    """Report a BYOC node agent heartbeat

     Stateless outbound HTTPS heartbeat from an enrolled BYOC node agent.
    Authenticated with Ed25519 request signature headers (`X-Meadow-Node-Id`,
    `X-Meadow-Node-Epoch`, `X-Meadow-Timestamp`, `X-Meadow-Nonce`, and
    `X-Meadow-Signature`) over method, path, node id, epoch, timestamp, nonce, and
    body SHA-256. Never accepts a Meadow API key.

    Args:
        body (BYOCAgentHeartbeatRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BYOCAgentHeartbeatResponse | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BYOCAgentHeartbeatRequest,
) -> Response[BYOCAgentHeartbeatResponse | Error]:
    """Report a BYOC node agent heartbeat

     Stateless outbound HTTPS heartbeat from an enrolled BYOC node agent.
    Authenticated with Ed25519 request signature headers (`X-Meadow-Node-Id`,
    `X-Meadow-Node-Epoch`, `X-Meadow-Timestamp`, `X-Meadow-Nonce`, and
    `X-Meadow-Signature`) over method, path, node id, epoch, timestamp, nonce, and
    body SHA-256. Never accepts a Meadow API key.

    Args:
        body (BYOCAgentHeartbeatRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BYOCAgentHeartbeatResponse | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BYOCAgentHeartbeatRequest,
) -> BYOCAgentHeartbeatResponse | Error | None:
    """Report a BYOC node agent heartbeat

     Stateless outbound HTTPS heartbeat from an enrolled BYOC node agent.
    Authenticated with Ed25519 request signature headers (`X-Meadow-Node-Id`,
    `X-Meadow-Node-Epoch`, `X-Meadow-Timestamp`, `X-Meadow-Nonce`, and
    `X-Meadow-Signature`) over method, path, node id, epoch, timestamp, nonce, and
    body SHA-256. Never accepts a Meadow API key.

    Args:
        body (BYOCAgentHeartbeatRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BYOCAgentHeartbeatResponse | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
