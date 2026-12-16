from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.byoc_node import BYOCNode
from ...models.byoc_pairing_approve_request import BYOCPairingApproveRequest
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    pairing_id: str,
    *,
    body: BYOCPairingApproveRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/byoc/pairings/{pairing_id}/approve".format(
            pairing_id=quote(str(pairing_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> BYOCNode | Error | None:
    if response.status_code == 200:
        response_200 = BYOCNode.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[BYOCNode | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    pairing_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BYOCPairingApproveRequest,
) -> Response[BYOCNode | Error]:
    """Approve a BYOC node pairing and pin hardware ceilings

     Approves a pending BYOC pairing session for the enrolling owner and pins the
    maximum OS, architecture, CPU, memory, GPU SKU, GPU count, GPU VRAM floor, and
    tags on the resulting node. Phase 1 enforces owner-only isolation (`host`, 1
    exclusive slot). The node stays pending until the agent proves possession before expiry.

    Args:
        pairing_id (str):
        body (BYOCPairingApproveRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BYOCNode | Error]
    """

    kwargs = _get_kwargs(
        pairing_id=pairing_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pairing_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BYOCPairingApproveRequest,
) -> BYOCNode | Error | None:
    """Approve a BYOC node pairing and pin hardware ceilings

     Approves a pending BYOC pairing session for the enrolling owner and pins the
    maximum OS, architecture, CPU, memory, GPU SKU, GPU count, GPU VRAM floor, and
    tags on the resulting node. Phase 1 enforces owner-only isolation (`host`, 1
    exclusive slot). The node stays pending until the agent proves possession before expiry.

    Args:
        pairing_id (str):
        body (BYOCPairingApproveRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BYOCNode | Error
    """

    return sync_detailed(
        pairing_id=pairing_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    pairing_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BYOCPairingApproveRequest,
) -> Response[BYOCNode | Error]:
    """Approve a BYOC node pairing and pin hardware ceilings

     Approves a pending BYOC pairing session for the enrolling owner and pins the
    maximum OS, architecture, CPU, memory, GPU SKU, GPU count, GPU VRAM floor, and
    tags on the resulting node. Phase 1 enforces owner-only isolation (`host`, 1
    exclusive slot). The node stays pending until the agent proves possession before expiry.

    Args:
        pairing_id (str):
        body (BYOCPairingApproveRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BYOCNode | Error]
    """

    kwargs = _get_kwargs(
        pairing_id=pairing_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pairing_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BYOCPairingApproveRequest,
) -> BYOCNode | Error | None:
    """Approve a BYOC node pairing and pin hardware ceilings

     Approves a pending BYOC pairing session for the enrolling owner and pins the
    maximum OS, architecture, CPU, memory, GPU SKU, GPU count, GPU VRAM floor, and
    tags on the resulting node. Phase 1 enforces owner-only isolation (`host`, 1
    exclusive slot). The node stays pending until the agent proves possession before expiry.

    Args:
        pairing_id (str):
        body (BYOCPairingApproveRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BYOCNode | Error
    """

    return (
        await asyncio_detailed(
            pairing_id=pairing_id,
            client=client,
            body=body,
        )
    ).parsed
