from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.star_sling_json_object import StarSlingJSONObject
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    org: str | Unset = UNSET,
    job_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["org"] = org

    params["job_id"] = job_id

    params["run_id"] = run_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/providers/starsling/why",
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
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    job_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
) -> Response[Error | StarSlingJSONObject]:
    """Diagnose a failed StarSling job or run

     Calls StarSling `GET /api/why` using the project's stored StarSling key to
    deterministically classify why a CI job or run failed, with evidence and
    suggested actions.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. API keys only.

    Args:
        org (str | Unset):
        job_id (str | Unset):
        run_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StarSlingJSONObject]
    """

    kwargs = _get_kwargs(
        org=org,
        job_id=job_id,
        run_id=run_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    job_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
) -> Error | StarSlingJSONObject | None:
    """Diagnose a failed StarSling job or run

     Calls StarSling `GET /api/why` using the project's stored StarSling key to
    deterministically classify why a CI job or run failed, with evidence and
    suggested actions.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. API keys only.

    Args:
        org (str | Unset):
        job_id (str | Unset):
        run_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StarSlingJSONObject
    """

    return sync_detailed(
        client=client,
        org=org,
        job_id=job_id,
        run_id=run_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    job_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
) -> Response[Error | StarSlingJSONObject]:
    """Diagnose a failed StarSling job or run

     Calls StarSling `GET /api/why` using the project's stored StarSling key to
    deterministically classify why a CI job or run failed, with evidence and
    suggested actions.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. API keys only.

    Args:
        org (str | Unset):
        job_id (str | Unset):
        run_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StarSlingJSONObject]
    """

    kwargs = _get_kwargs(
        org=org,
        job_id=job_id,
        run_id=run_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    org: str | Unset = UNSET,
    job_id: str | Unset = UNSET,
    run_id: str | Unset = UNSET,
) -> Error | StarSlingJSONObject | None:
    """Diagnose a failed StarSling job or run

     Calls StarSling `GET /api/why` using the project's stored StarSling key to
    deterministically classify why a CI job or run failed, with evidence and
    suggested actions.

    Returns 403 `feature_disabled` while `provider-starsling` is off.
    Scope: `machines`. API keys only.

    Args:
        org (str | Unset):
        job_id (str | Unset):
        run_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StarSlingJSONObject
    """

    return (
        await asyncio_detailed(
            client=client,
            org=org,
            job_id=job_id,
            run_id=run_id,
        )
    ).parsed
