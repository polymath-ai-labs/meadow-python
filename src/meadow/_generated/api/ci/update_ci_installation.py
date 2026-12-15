from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.ci_installation import CIInstallation
from ...models.error import Error
from ...models.update_ci_installation_request import UpdateCIInstallationRequest
from ...types import Response


def _get_kwargs(
    installation_id: str,
    *,
    body: UpdateCIInstallationRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/ci/installations/{installation_id}".format(
            installation_id=quote(str(installation_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CIInstallation | Error:
    if response.status_code == 200:
        response_200 = CIInstallation.from_dict(response.json())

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
) -> Response[CIInstallation | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    installation_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateCIInstallationRequest,
) -> Response[CIInstallation | Error]:
    """Update a CI installation

     Updates pause state, enabled flag, provider policy, isolation policy,
    concurrency cap, or spend-key reference for one CI repository binding.

    Preview: behind the `ci-github-app` feature flag, off by default. Scope: `admin`.

    Args:
        installation_id (str):
        body (UpdateCIInstallationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CIInstallation | Error]
    """

    kwargs = _get_kwargs(
        installation_id=installation_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    installation_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateCIInstallationRequest,
) -> CIInstallation | Error | None:
    """Update a CI installation

     Updates pause state, enabled flag, provider policy, isolation policy,
    concurrency cap, or spend-key reference for one CI repository binding.

    Preview: behind the `ci-github-app` feature flag, off by default. Scope: `admin`.

    Args:
        installation_id (str):
        body (UpdateCIInstallationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CIInstallation | Error
    """

    return sync_detailed(
        installation_id=installation_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    installation_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateCIInstallationRequest,
) -> Response[CIInstallation | Error]:
    """Update a CI installation

     Updates pause state, enabled flag, provider policy, isolation policy,
    concurrency cap, or spend-key reference for one CI repository binding.

    Preview: behind the `ci-github-app` feature flag, off by default. Scope: `admin`.

    Args:
        installation_id (str):
        body (UpdateCIInstallationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CIInstallation | Error]
    """

    kwargs = _get_kwargs(
        installation_id=installation_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    installation_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateCIInstallationRequest,
) -> CIInstallation | Error | None:
    """Update a CI installation

     Updates pause state, enabled flag, provider policy, isolation policy,
    concurrency cap, or spend-key reference for one CI repository binding.

    Preview: behind the `ci-github-app` feature flag, off by default. Scope: `admin`.

    Args:
        installation_id (str):
        body (UpdateCIInstallationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CIInstallation | Error
    """

    return (
        await asyncio_detailed(
            installation_id=installation_id,
            client=client,
            body=body,
        )
    ).parsed
