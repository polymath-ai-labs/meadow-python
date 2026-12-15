from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.ci_cache_purge_result import CICachePurgeResult
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    github_repo_id: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["github_repo_id"] = github_repo_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/ci/caches",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CICachePurgeResult | Error:
    if response.status_code == 200:
        response_200 = CICachePurgeResult.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CICachePurgeResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    github_repo_id: int | Unset = UNSET,
) -> Response[CICachePurgeResult | Error]:
    """Purge portable CI caches for a repository or project

     Marks matching portable dependency and Docker BuildKit cache entries
    purged in Postgres and deletes their immutable archives from GCS.

    Preview: behind the `ci-portable-caches` feature flag, off by default. Scope: `admin`.

    Args:
        github_repo_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CICachePurgeResult | Error]
    """

    kwargs = _get_kwargs(
        github_repo_id=github_repo_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    github_repo_id: int | Unset = UNSET,
) -> CICachePurgeResult | Error | None:
    """Purge portable CI caches for a repository or project

     Marks matching portable dependency and Docker BuildKit cache entries
    purged in Postgres and deletes their immutable archives from GCS.

    Preview: behind the `ci-portable-caches` feature flag, off by default. Scope: `admin`.

    Args:
        github_repo_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CICachePurgeResult | Error
    """

    return sync_detailed(
        client=client,
        github_repo_id=github_repo_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    github_repo_id: int | Unset = UNSET,
) -> Response[CICachePurgeResult | Error]:
    """Purge portable CI caches for a repository or project

     Marks matching portable dependency and Docker BuildKit cache entries
    purged in Postgres and deletes their immutable archives from GCS.

    Preview: behind the `ci-portable-caches` feature flag, off by default. Scope: `admin`.

    Args:
        github_repo_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CICachePurgeResult | Error]
    """

    kwargs = _get_kwargs(
        github_repo_id=github_repo_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    github_repo_id: int | Unset = UNSET,
) -> CICachePurgeResult | Error | None:
    """Purge portable CI caches for a repository or project

     Marks matching portable dependency and Docker BuildKit cache entries
    purged in Postgres and deletes their immutable archives from GCS.

    Preview: behind the `ci-portable-caches` feature flag, off by default. Scope: `admin`.

    Args:
        github_repo_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CICachePurgeResult | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            github_repo_id=github_repo_id,
        )
    ).parsed
