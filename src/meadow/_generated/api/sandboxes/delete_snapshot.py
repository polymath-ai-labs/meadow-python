from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.snapshot import Snapshot
from ...types import Response


def _get_kwargs(
    snapshot_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/snapshots/{snapshot_id}".format(
            snapshot_id=quote(str(snapshot_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | Snapshot:
    if response.status_code == 200:
        response_200 = Snapshot.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = Snapshot.from_dict(response.json())

        return response_202

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | Error | Snapshot]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    snapshot_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error | Snapshot]:
    """Delete a snapshot

     Deletes the snapshot at its provider. Sandboxes started from it keep running.
    The answers follow `DELETE /v1/images/{image_id}`:

    - 204: the provider copy is gone.
    - 202: the provider delete is still under way. The body is the snapshot with
      `status` `deleting`.
    - 200: deleted in Meadow, and a copy may remain at the provider.
      `vendor_copies_may_remain` names it. Modal has no delete for memory snapshots,
      so one stays at Modal until its `expires_at`, 7 days after it was taken.

    Scope: `sandboxes`.

    Args:
        snapshot_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | Snapshot]
    """

    kwargs = _get_kwargs(
        snapshot_id=snapshot_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    snapshot_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | Snapshot | None:
    """Delete a snapshot

     Deletes the snapshot at its provider. Sandboxes started from it keep running.
    The answers follow `DELETE /v1/images/{image_id}`:

    - 204: the provider copy is gone.
    - 202: the provider delete is still under way. The body is the snapshot with
      `status` `deleting`.
    - 200: deleted in Meadow, and a copy may remain at the provider.
      `vendor_copies_may_remain` names it. Modal has no delete for memory snapshots,
      so one stays at Modal until its `expires_at`, 7 days after it was taken.

    Scope: `sandboxes`.

    Args:
        snapshot_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | Snapshot
    """

    return sync_detailed(
        snapshot_id=snapshot_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    snapshot_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error | Snapshot]:
    """Delete a snapshot

     Deletes the snapshot at its provider. Sandboxes started from it keep running.
    The answers follow `DELETE /v1/images/{image_id}`:

    - 204: the provider copy is gone.
    - 202: the provider delete is still under way. The body is the snapshot with
      `status` `deleting`.
    - 200: deleted in Meadow, and a copy may remain at the provider.
      `vendor_copies_may_remain` names it. Modal has no delete for memory snapshots,
      so one stays at Modal until its `expires_at`, 7 days after it was taken.

    Scope: `sandboxes`.

    Args:
        snapshot_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | Snapshot]
    """

    kwargs = _get_kwargs(
        snapshot_id=snapshot_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    snapshot_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | Snapshot | None:
    """Delete a snapshot

     Deletes the snapshot at its provider. Sandboxes started from it keep running.
    The answers follow `DELETE /v1/images/{image_id}`:

    - 204: the provider copy is gone.
    - 202: the provider delete is still under way. The body is the snapshot with
      `status` `deleting`.
    - 200: deleted in Meadow, and a copy may remain at the provider.
      `vendor_copies_may_remain` names it. Modal has no delete for memory snapshots,
      so one stays at Modal until its `expires_at`, 7 days after it was taken.

    Scope: `sandboxes`.

    Args:
        snapshot_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | Snapshot
    """

    return (
        await asyncio_detailed(
            snapshot_id=snapshot_id,
            client=client,
        )
    ).parsed
