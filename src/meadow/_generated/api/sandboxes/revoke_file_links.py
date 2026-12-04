from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.file_link_revocation import FileLinkRevocation
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/sandboxes/{sandbox_id}/files/sign".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | FileLinkRevocation:
    if response.status_code == 200:
        response_200 = FileLinkRevocation.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | FileLinkRevocation]:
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
) -> Response[Error | FileLinkRevocation]:
    """Revoke every signed file link of the sandbox

     Revokes every Meadow file link (`mode: proxy`) of the sandbox that has not
    ended: an unused ticket is refused from then on, and a transfer in progress
    stops within 5 seconds. There is no way to revoke one link alone. A direct link
    (`mode: direct`) is the provider's and keeps working until its `expires_at`, at
    most 300 seconds; `direct_links_revoked` is always false. Meadow never rotates a
    provider's signing key for this. The revoke is in the audit log as
    `sandbox.file_links_revoked`.

    No feature flag turns this route off, so links can be revoked after a leak.
    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FileLinkRevocation]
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
) -> Error | FileLinkRevocation | None:
    """Revoke every signed file link of the sandbox

     Revokes every Meadow file link (`mode: proxy`) of the sandbox that has not
    ended: an unused ticket is refused from then on, and a transfer in progress
    stops within 5 seconds. There is no way to revoke one link alone. A direct link
    (`mode: direct`) is the provider's and keeps working until its `expires_at`, at
    most 300 seconds; `direct_links_revoked` is always false. Meadow never rotates a
    provider's signing key for this. The revoke is in the audit log as
    `sandbox.file_links_revoked`.

    No feature flag turns this route off, so links can be revoked after a leak.
    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FileLinkRevocation
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | FileLinkRevocation]:
    """Revoke every signed file link of the sandbox

     Revokes every Meadow file link (`mode: proxy`) of the sandbox that has not
    ended: an unused ticket is refused from then on, and a transfer in progress
    stops within 5 seconds. There is no way to revoke one link alone. A direct link
    (`mode: direct`) is the provider's and keeps working until its `expires_at`, at
    most 300 seconds; `direct_links_revoked` is always false. Meadow never rotates a
    provider's signing key for this. The revoke is in the audit log as
    `sandbox.file_links_revoked`.

    No feature flag turns this route off, so links can be revoked after a leak.
    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FileLinkRevocation]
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
) -> Error | FileLinkRevocation | None:
    """Revoke every signed file link of the sandbox

     Revokes every Meadow file link (`mode: proxy`) of the sandbox that has not
    ended: an unused ticket is refused from then on, and a transfer in progress
    stops within 5 seconds. There is no way to revoke one link alone. A direct link
    (`mode: direct`) is the provider's and keeps working until its `expires_at`, at
    most 300 seconds; `direct_links_revoked` is always false. Meadow never rotates a
    provider's signing key for this. The revoke is in the audit log as
    `sandbox.file_links_revoked`.

    No feature flag turns this route off, so links can be revoked after a leak.
    Scope: `sandboxes`.

    Args:
        sandbox_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FileLinkRevocation
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
        )
    ).parsed
