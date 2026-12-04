from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.volume import Volume
from ...models.volume_create import VolumeCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: VolumeCreate,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/volumes",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Volume:
    if response.status_code == 201:
        response_201 = Volume.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Volume]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: VolumeCreate,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Volume]:
    """Create a volume

     Makes a named volume for files that outlive a sandbox. It belongs to no provider
    at first (`status` `unbound`). The first create that mounts it, with `volumes` on
    `POST /v1/sandboxes`, binds it to one provider and key before any sandbox
    starts. From then on it mounts only there. Names are unique in the project among
    volumes that are not deleted. A name in use returns 409. A project holds at most
    20 volumes that are not deleted; the 21st returns 403
    `project_volume_limit_exceeded`.

    Scope: `sandboxes`.

    Args:
        idempotency_key (str | Unset):
        body (VolumeCreate): The body of `POST /v1/volumes`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Volume]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: VolumeCreate,
    idempotency_key: str | Unset = UNSET,
) -> Error | Volume | None:
    """Create a volume

     Makes a named volume for files that outlive a sandbox. It belongs to no provider
    at first (`status` `unbound`). The first create that mounts it, with `volumes` on
    `POST /v1/sandboxes`, binds it to one provider and key before any sandbox
    starts. From then on it mounts only there. Names are unique in the project among
    volumes that are not deleted. A name in use returns 409. A project holds at most
    20 volumes that are not deleted; the 21st returns 403
    `project_volume_limit_exceeded`.

    Scope: `sandboxes`.

    Args:
        idempotency_key (str | Unset):
        body (VolumeCreate): The body of `POST /v1/volumes`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Volume
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: VolumeCreate,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Volume]:
    """Create a volume

     Makes a named volume for files that outlive a sandbox. It belongs to no provider
    at first (`status` `unbound`). The first create that mounts it, with `volumes` on
    `POST /v1/sandboxes`, binds it to one provider and key before any sandbox
    starts. From then on it mounts only there. Names are unique in the project among
    volumes that are not deleted. A name in use returns 409. A project holds at most
    20 volumes that are not deleted; the 21st returns 403
    `project_volume_limit_exceeded`.

    Scope: `sandboxes`.

    Args:
        idempotency_key (str | Unset):
        body (VolumeCreate): The body of `POST /v1/volumes`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Volume]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: VolumeCreate,
    idempotency_key: str | Unset = UNSET,
) -> Error | Volume | None:
    """Create a volume

     Makes a named volume for files that outlive a sandbox. It belongs to no provider
    at first (`status` `unbound`). The first create that mounts it, with `volumes` on
    `POST /v1/sandboxes`, binds it to one provider and key before any sandbox
    starts. From then on it mounts only there. Names are unique in the project among
    volumes that are not deleted. A name in use returns 409. A project holds at most
    20 volumes that are not deleted; the 21st returns 403
    `project_volume_limit_exceeded`.

    Scope: `sandboxes`.

    Args:
        idempotency_key (str | Unset):
        body (VolumeCreate): The body of `POST /v1/volumes`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Volume
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
