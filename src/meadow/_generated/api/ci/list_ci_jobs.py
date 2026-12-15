from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.ci_job_list import CIJobList
from ...models.error import Error
from ...models.list_ci_jobs_status import ListCiJobsStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    installation_id: str | Unset = UNSET,
    status: ListCiJobsStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["installation_id"] = installation_id

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/ci/jobs",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CIJobList | Error:
    if response.status_code == 200:
        response_200 = CIJobList.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[CIJobList | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    installation_id: str | Unset = UNSET,
    status: ListCiJobsStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[CIJobList | Error]:
    """List CI jobs

     Lists GitHub Actions CI jobs tracked by Meadow for the project in
    context, including provider, queue time, duration, cache hit, cost,
    fallback explanation, and machine cleanup state.

    Preview: behind the `ci-github-app` feature flag, off by default. Scope: `machines`.

    Args:
        installation_id (str | Unset):
        status (ListCiJobsStatus | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CIJobList | Error]
    """

    kwargs = _get_kwargs(
        installation_id=installation_id,
        status=status,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    installation_id: str | Unset = UNSET,
    status: ListCiJobsStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> CIJobList | Error | None:
    """List CI jobs

     Lists GitHub Actions CI jobs tracked by Meadow for the project in
    context, including provider, queue time, duration, cache hit, cost,
    fallback explanation, and machine cleanup state.

    Preview: behind the `ci-github-app` feature flag, off by default. Scope: `machines`.

    Args:
        installation_id (str | Unset):
        status (ListCiJobsStatus | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CIJobList | Error
    """

    return sync_detailed(
        client=client,
        installation_id=installation_id,
        status=status,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    installation_id: str | Unset = UNSET,
    status: ListCiJobsStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[CIJobList | Error]:
    """List CI jobs

     Lists GitHub Actions CI jobs tracked by Meadow for the project in
    context, including provider, queue time, duration, cache hit, cost,
    fallback explanation, and machine cleanup state.

    Preview: behind the `ci-github-app` feature flag, off by default. Scope: `machines`.

    Args:
        installation_id (str | Unset):
        status (ListCiJobsStatus | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CIJobList | Error]
    """

    kwargs = _get_kwargs(
        installation_id=installation_id,
        status=status,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    installation_id: str | Unset = UNSET,
    status: ListCiJobsStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> CIJobList | Error | None:
    """List CI jobs

     Lists GitHub Actions CI jobs tracked by Meadow for the project in
    context, including provider, queue time, duration, cache hit, cost,
    fallback explanation, and machine cleanup state.

    Preview: behind the `ci-github-app` feature flag, off by default. Scope: `machines`.

    Args:
        installation_id (str | Unset):
        status (ListCiJobsStatus | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CIJobList | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            installation_id=installation_id,
            status=status,
            limit=limit,
        )
    ).parsed
