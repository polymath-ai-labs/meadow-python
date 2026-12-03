from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.volume import Volume
from ...types import Response


def _get_kwargs(
    volume_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/volumes/{volume_id}".format(
            volume_id=quote(str(volume_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error | Volume:
    if response.status_code == 202:
        response_202 = Volume.from_dict(response.json())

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
) -> Response[Any | Error | Volume]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    volume_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error | Volume]:
    """Delete a volume

     Not available yet: this route answers 404 `not_found` until volumes ship. See
    Known limits.

    Deletes the volume and its files at the provider.

    - 204: deleted, or it was never bound to a provider.
    - 202: the provider delete is still under way. The body is the volume with
      `status` `deleting`.
    - 409: a sandbox that has not ended mounts it.

    Scope: `sandboxes`.

    Args:
        volume_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | Volume]
    """

    kwargs = _get_kwargs(
        volume_id=volume_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    volume_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | Volume | None:
    """Delete a volume

     Not available yet: this route answers 404 `not_found` until volumes ship. See
    Known limits.

    Deletes the volume and its files at the provider.

    - 204: deleted, or it was never bound to a provider.
    - 202: the provider delete is still under way. The body is the volume with
      `status` `deleting`.
    - 409: a sandbox that has not ended mounts it.

    Scope: `sandboxes`.

    Args:
        volume_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | Volume
    """

    return sync_detailed(
        volume_id=volume_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    volume_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error | Volume]:
    """Delete a volume

     Not available yet: this route answers 404 `not_found` until volumes ship. See
    Known limits.

    Deletes the volume and its files at the provider.

    - 204: deleted, or it was never bound to a provider.
    - 202: the provider delete is still under way. The body is the volume with
      `status` `deleting`.
    - 409: a sandbox that has not ended mounts it.

    Scope: `sandboxes`.

    Args:
        volume_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error | Volume]
    """

    kwargs = _get_kwargs(
        volume_id=volume_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    volume_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | Volume | None:
    """Delete a volume

     Not available yet: this route answers 404 `not_found` until volumes ship. See
    Known limits.

    Deletes the volume and its files at the provider.

    - 204: deleted, or it was never bound to a provider.
    - 202: the provider delete is still under way. The body is the volume with
      `status` `deleting`.
    - 409: a sandbox that has not ended mounts it.

    Scope: `sandboxes`.

    Args:
        volume_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error | Volume
    """

    return (
        await asyncio_detailed(
            volume_id=volume_id,
            client=client,
        )
    ).parsed
