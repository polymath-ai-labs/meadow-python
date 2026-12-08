from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.star_sling_json_object import StarSlingJSONObject
from ...types import UNSET, Response, Unset


def _get_kwargs(
    target_id: str,
    *,
    org: str | Unset = UNSET,
    job: str | Unset = UNSET,
    grep: str | Unset = UNSET,
    since: str | Unset = UNSET,
    timestamps: bool | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["org"] = org

    params["job"] = job

    params["grep"] = grep

    params["since"] = since

    params["timestamps"] = timestamps

    params["cursor"] = cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/providers/starsling/logs/{target_id}".format(
            target_id=quote(str(target_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | StarSlingJSONObject:
    if response.status_code == 200:
        response_200 = StarSlingJSONObject.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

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
) -> Response[Error | StarSlingJSONObject]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    target_id: str,
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    job: str | Unset = UNSET,
    grep: str | Unset = UNSET,
    since: str | Unset = UNSET,
    timestamps: bool | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Error | StarSlingJSONObject]:
    """Read filtered StarSling job log lines

     Calls StarSling `GET /api/logs/{id}` using the project's stored StarSling key.
    Supports server-side RE2 regex filtering (`grep`), trailing window (`since`),
    per-job narrowing (`job`), timestamps, and cursor pagination.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. API keys only.

    Args:
        target_id (str):
        org (str | Unset):
        job (str | Unset):
        grep (str | Unset):
        since (str | Unset):
        timestamps (bool | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StarSlingJSONObject]
    """

    kwargs = _get_kwargs(
        target_id=target_id,
        org=org,
        job=job,
        grep=grep,
        since=since,
        timestamps=timestamps,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    target_id: str,
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    job: str | Unset = UNSET,
    grep: str | Unset = UNSET,
    since: str | Unset = UNSET,
    timestamps: bool | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Error | StarSlingJSONObject | None:
    """Read filtered StarSling job log lines

     Calls StarSling `GET /api/logs/{id}` using the project's stored StarSling key.
    Supports server-side RE2 regex filtering (`grep`), trailing window (`since`),
    per-job narrowing (`job`), timestamps, and cursor pagination.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. API keys only.

    Args:
        target_id (str):
        org (str | Unset):
        job (str | Unset):
        grep (str | Unset):
        since (str | Unset):
        timestamps (bool | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StarSlingJSONObject
    """

    return sync_detailed(
        target_id=target_id,
        client=client,
        org=org,
        job=job,
        grep=grep,
        since=since,
        timestamps=timestamps,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    target_id: str,
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    job: str | Unset = UNSET,
    grep: str | Unset = UNSET,
    since: str | Unset = UNSET,
    timestamps: bool | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[Error | StarSlingJSONObject]:
    """Read filtered StarSling job log lines

     Calls StarSling `GET /api/logs/{id}` using the project's stored StarSling key.
    Supports server-side RE2 regex filtering (`grep`), trailing window (`since`),
    per-job narrowing (`job`), timestamps, and cursor pagination.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. API keys only.

    Args:
        target_id (str):
        org (str | Unset):
        job (str | Unset):
        grep (str | Unset):
        since (str | Unset):
        timestamps (bool | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StarSlingJSONObject]
    """

    kwargs = _get_kwargs(
        target_id=target_id,
        org=org,
        job=job,
        grep=grep,
        since=since,
        timestamps=timestamps,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    target_id: str,
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    job: str | Unset = UNSET,
    grep: str | Unset = UNSET,
    since: str | Unset = UNSET,
    timestamps: bool | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Error | StarSlingJSONObject | None:
    """Read filtered StarSling job log lines

     Calls StarSling `GET /api/logs/{id}` using the project's stored StarSling key.
    Supports server-side RE2 regex filtering (`grep`), trailing window (`since`),
    per-job narrowing (`job`), timestamps, and cursor pagination.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. API keys only.

    Args:
        target_id (str):
        org (str | Unset):
        job (str | Unset):
        grep (str | Unset):
        since (str | Unset):
        timestamps (bool | Unset):
        cursor (str | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StarSlingJSONObject
    """

    return (
        await asyncio_detailed(
            target_id=target_id,
            client=client,
            org=org,
            job=job,
            grep=grep,
            since=since,
            timestamps=timestamps,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
