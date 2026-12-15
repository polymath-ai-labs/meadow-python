from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.ci_installation import CIInstallation
from ...models.create_ci_installation_request import CreateCIInstallationRequest
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CreateCIInstallationRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/ci/installations",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CIInstallation | Error:
    if response.status_code == 201:
        response_201 = CIInstallation.from_dict(response.json())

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

    if response.status_code == 501:
        response_501 = Error.from_dict(response.json())

        return response_501

    if response.status_code == 503:
        response_503 = Error.from_dict(response.json())

        return response_503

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
    *,
    client: AuthenticatedClient | Client,
    body: CreateCIInstallationRequest,
) -> Response[CIInstallation | Error]:
    """Bind a GitHub repository for CI runners

     Binds a GitHub App installation and repository to the project in context
    with provider routing, isolation policy, concurrency cap, and optional
    spend-key reference.

    The caller must prove GitHub installation and repository admin authority
    with `github_user_token` or `github_oauth_code`. Meadow verifies both
    the caller's GitHub authority and the GitHub App's access to the target
    repository before storing the binding. Meadow never logs or stores the
    GitHub user token or OAuth code.

    Preview: behind the `ci-github-app` feature flag, off by default. Scope: `admin`.

    Args:
        body (CreateCIInstallationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CIInstallation | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCIInstallationRequest,
) -> CIInstallation | Error | None:
    """Bind a GitHub repository for CI runners

     Binds a GitHub App installation and repository to the project in context
    with provider routing, isolation policy, concurrency cap, and optional
    spend-key reference.

    The caller must prove GitHub installation and repository admin authority
    with `github_user_token` or `github_oauth_code`. Meadow verifies both
    the caller's GitHub authority and the GitHub App's access to the target
    repository before storing the binding. Meadow never logs or stores the
    GitHub user token or OAuth code.

    Preview: behind the `ci-github-app` feature flag, off by default. Scope: `admin`.

    Args:
        body (CreateCIInstallationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CIInstallation | Error
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCIInstallationRequest,
) -> Response[CIInstallation | Error]:
    """Bind a GitHub repository for CI runners

     Binds a GitHub App installation and repository to the project in context
    with provider routing, isolation policy, concurrency cap, and optional
    spend-key reference.

    The caller must prove GitHub installation and repository admin authority
    with `github_user_token` or `github_oauth_code`. Meadow verifies both
    the caller's GitHub authority and the GitHub App's access to the target
    repository before storing the binding. Meadow never logs or stores the
    GitHub user token or OAuth code.

    Preview: behind the `ci-github-app` feature flag, off by default. Scope: `admin`.

    Args:
        body (CreateCIInstallationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CIInstallation | Error]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCIInstallationRequest,
) -> CIInstallation | Error | None:
    """Bind a GitHub repository for CI runners

     Binds a GitHub App installation and repository to the project in context
    with provider routing, isolation policy, concurrency cap, and optional
    spend-key reference.

    The caller must prove GitHub installation and repository admin authority
    with `github_user_token` or `github_oauth_code`. Meadow verifies both
    the caller's GitHub authority and the GitHub App's access to the target
    repository before storing the binding. Meadow never logs or stores the
    GitHub user token or OAuth code.

    Preview: behind the `ci-github-app` feature flag, off by default. Scope: `admin`.

    Args:
        body (CreateCIInstallationRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CIInstallation | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
