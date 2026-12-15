from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.byoc_agent_prepare_ack_request import BYOCAgentPrepareAckRequest
from ...models.byoc_claim import BYOCClaim
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: BYOCAgentPrepareAckRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/byoc/agent/prepare-ack",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BYOCClaim | Error | None:
    if response.status_code == 200:
        response_200 = BYOCClaim.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[BYOCClaim | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BYOCAgentPrepareAckRequest,
) -> Response[BYOCClaim | Error]:
    """Acknowledge phase-1 prepare for a BYOC claim

     Reports whether the node prepared resources for a `claiming` slot without
    running user code. Rejecting before start releases the slot safely so an
    explicit pre-start overflow route can proceed.

    Args:
        body (BYOCAgentPrepareAckRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BYOCClaim | Error]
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
    body: BYOCAgentPrepareAckRequest,
) -> BYOCClaim | Error | None:
    """Acknowledge phase-1 prepare for a BYOC claim

     Reports whether the node prepared resources for a `claiming` slot without
    running user code. Rejecting before start releases the slot safely so an
    explicit pre-start overflow route can proceed.

    Args:
        body (BYOCAgentPrepareAckRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BYOCClaim | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: BYOCAgentPrepareAckRequest,
) -> Response[BYOCClaim | Error]:
    """Acknowledge phase-1 prepare for a BYOC claim

     Reports whether the node prepared resources for a `claiming` slot without
    running user code. Rejecting before start releases the slot safely so an
    explicit pre-start overflow route can proceed.

    Args:
        body (BYOCAgentPrepareAckRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BYOCClaim | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: BYOCAgentPrepareAckRequest,
) -> BYOCClaim | Error | None:
    """Acknowledge phase-1 prepare for a BYOC claim

     Reports whether the node prepared resources for a `claiming` slot without
    running user code. Rejecting before start releases the slot safely so an
    explicit pre-start overflow route can proceed.

    Args:
        body (BYOCAgentPrepareAckRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BYOCClaim | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
