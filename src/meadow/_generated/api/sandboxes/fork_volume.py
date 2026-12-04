from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.volume import Volume
from ...models.volume_fork import VolumeFork
from ...types import UNSET, Response, Unset


def _get_kwargs(
    volume_id: str,
    *,
    body: VolumeFork,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/volumes/{volume_id}/fork".format(
            volume_id=quote(str(volume_id), safe=""),
        ),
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Volume]:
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
    body: VolumeFork,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Volume]:
    """Fork a Vercel volume into a new volume

     Copies a `ready` Vercel volume into a new volume with Vercel's drive fork. The new
    volume belongs to the same project, provider and provider key, is `ready` at once,
    and takes the source's region. Writes to either volume do not change the other.
    Vercel forks only a drive that a sandbox mounted read-write and wrote to at least
    once; any other source returns 409 and nothing is made.

    The fork is a second drive that Vercel stores and bills on your Vercel account.
    It takes one of the project's 20 volume places before Vercel is called. A
    refusal by Vercel gives the place back. When Vercel does not confirm the fork (a
    timeout or a 5xx), Meadow keeps the place and deletes any drive it may have made
    under the fork's name, retrying in the background, and answers 502. Meadow has no
    price for drive storage, so a key under a dollar limit, or a project with a hard
    budget, gets 403 `key_spend_price_unknown` and nothing is made.

    A volume on any other provider returns 400 `unsupported` with
    `details.capability: volumes`. A volume that is not `ready` returns 409. A name in
    use returns 409, and a full project 403 `project_volume_limit_exceeded`.

    Off by default, behind the `sandbox-volume-advanced` feature flag, and needs
    `volumes-vercel` too. While either is off for your account or project, this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        volume_id (str):
        idempotency_key (str | Unset):
        body (VolumeFork):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Volume]
    """

    kwargs = _get_kwargs(
        volume_id=volume_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    volume_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: VolumeFork,
    idempotency_key: str | Unset = UNSET,
) -> Error | Volume | None:
    """Fork a Vercel volume into a new volume

     Copies a `ready` Vercel volume into a new volume with Vercel's drive fork. The new
    volume belongs to the same project, provider and provider key, is `ready` at once,
    and takes the source's region. Writes to either volume do not change the other.
    Vercel forks only a drive that a sandbox mounted read-write and wrote to at least
    once; any other source returns 409 and nothing is made.

    The fork is a second drive that Vercel stores and bills on your Vercel account.
    It takes one of the project's 20 volume places before Vercel is called. A
    refusal by Vercel gives the place back. When Vercel does not confirm the fork (a
    timeout or a 5xx), Meadow keeps the place and deletes any drive it may have made
    under the fork's name, retrying in the background, and answers 502. Meadow has no
    price for drive storage, so a key under a dollar limit, or a project with a hard
    budget, gets 403 `key_spend_price_unknown` and nothing is made.

    A volume on any other provider returns 400 `unsupported` with
    `details.capability: volumes`. A volume that is not `ready` returns 409. A name in
    use returns 409, and a full project 403 `project_volume_limit_exceeded`.

    Off by default, behind the `sandbox-volume-advanced` feature flag, and needs
    `volumes-vercel` too. While either is off for your account or project, this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        volume_id (str):
        idempotency_key (str | Unset):
        body (VolumeFork):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Volume
    """

    return sync_detailed(
        volume_id=volume_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    volume_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: VolumeFork,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Volume]:
    """Fork a Vercel volume into a new volume

     Copies a `ready` Vercel volume into a new volume with Vercel's drive fork. The new
    volume belongs to the same project, provider and provider key, is `ready` at once,
    and takes the source's region. Writes to either volume do not change the other.
    Vercel forks only a drive that a sandbox mounted read-write and wrote to at least
    once; any other source returns 409 and nothing is made.

    The fork is a second drive that Vercel stores and bills on your Vercel account.
    It takes one of the project's 20 volume places before Vercel is called. A
    refusal by Vercel gives the place back. When Vercel does not confirm the fork (a
    timeout or a 5xx), Meadow keeps the place and deletes any drive it may have made
    under the fork's name, retrying in the background, and answers 502. Meadow has no
    price for drive storage, so a key under a dollar limit, or a project with a hard
    budget, gets 403 `key_spend_price_unknown` and nothing is made.

    A volume on any other provider returns 400 `unsupported` with
    `details.capability: volumes`. A volume that is not `ready` returns 409. A name in
    use returns 409, and a full project 403 `project_volume_limit_exceeded`.

    Off by default, behind the `sandbox-volume-advanced` feature flag, and needs
    `volumes-vercel` too. While either is off for your account or project, this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        volume_id (str):
        idempotency_key (str | Unset):
        body (VolumeFork):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Volume]
    """

    kwargs = _get_kwargs(
        volume_id=volume_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    volume_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: VolumeFork,
    idempotency_key: str | Unset = UNSET,
) -> Error | Volume | None:
    """Fork a Vercel volume into a new volume

     Copies a `ready` Vercel volume into a new volume with Vercel's drive fork. The new
    volume belongs to the same project, provider and provider key, is `ready` at once,
    and takes the source's region. Writes to either volume do not change the other.
    Vercel forks only a drive that a sandbox mounted read-write and wrote to at least
    once; any other source returns 409 and nothing is made.

    The fork is a second drive that Vercel stores and bills on your Vercel account.
    It takes one of the project's 20 volume places before Vercel is called. A
    refusal by Vercel gives the place back. When Vercel does not confirm the fork (a
    timeout or a 5xx), Meadow keeps the place and deletes any drive it may have made
    under the fork's name, retrying in the background, and answers 502. Meadow has no
    price for drive storage, so a key under a dollar limit, or a project with a hard
    budget, gets 403 `key_spend_price_unknown` and nothing is made.

    A volume on any other provider returns 400 `unsupported` with
    `details.capability: volumes`. A volume that is not `ready` returns 409. A name in
    use returns 409, and a full project 403 `project_volume_limit_exceeded`.

    Off by default, behind the `sandbox-volume-advanced` feature flag, and needs
    `volumes-vercel` too. While either is off for your account or project, this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        volume_id (str):
        idempotency_key (str | Unset):
        body (VolumeFork):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Volume
    """

    return (
        await asyncio_detailed(
            volume_id=volume_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
