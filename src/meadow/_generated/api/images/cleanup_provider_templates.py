from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_template_cleanup_request import ProviderTemplateCleanupRequest
from ...models.provider_template_cleanup_result import ProviderTemplateCleanupResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    provider: str,
    *,
    body: ProviderTemplateCleanupRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/providers/{provider}/templates/cleanup".format(
            provider=quote(str(provider), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ProviderTemplateCleanupResult:
    if response.status_code == 200:
        response_200 = ProviderTemplateCleanupResult.from_dict(response.json())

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
) -> Response[Error | ProviderTemplateCleanupResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProviderTemplateCleanupRequest | Unset = UNSET,
) -> Response[Error | ProviderTemplateCleanupResult]:
    """Delete unused Meadow-named templates at a machine provider

     Deletes templates named `meadow-*` in the project's provider account (never
    customer-named templates). It considers only templates Meadow built for this
    project with the project's provider key: another project can store the same
    provider key, and its templates are neither deleted nor listed. Templates in
    `keep_template_ids`, updated more recently than `older_than_seconds`, or still
    used by an image that is not deleted or by a live machine are skipped.

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a machine or a key with `machine_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_machine_providers` leaves
    out the provider.

    Writes an audit entry. Scope: `admin`. People: `admin` and above.

    Args:
        provider (str):
        body (ProviderTemplateCleanupRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderTemplateCleanupResult]
    """

    kwargs = _get_kwargs(
        provider=provider,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProviderTemplateCleanupRequest | Unset = UNSET,
) -> Error | ProviderTemplateCleanupResult | None:
    """Delete unused Meadow-named templates at a machine provider

     Deletes templates named `meadow-*` in the project's provider account (never
    customer-named templates). It considers only templates Meadow built for this
    project with the project's provider key: another project can store the same
    provider key, and its templates are neither deleted nor listed. Templates in
    `keep_template_ids`, updated more recently than `older_than_seconds`, or still
    used by an image that is not deleted or by a live machine are skipped.

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a machine or a key with `machine_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_machine_providers` leaves
    out the provider.

    Writes an audit entry. Scope: `admin`. People: `admin` and above.

    Args:
        provider (str):
        body (ProviderTemplateCleanupRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderTemplateCleanupResult
    """

    return sync_detailed(
        provider=provider,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProviderTemplateCleanupRequest | Unset = UNSET,
) -> Response[Error | ProviderTemplateCleanupResult]:
    """Delete unused Meadow-named templates at a machine provider

     Deletes templates named `meadow-*` in the project's provider account (never
    customer-named templates). It considers only templates Meadow built for this
    project with the project's provider key: another project can store the same
    provider key, and its templates are neither deleted nor listed. Templates in
    `keep_template_ids`, updated more recently than `older_than_seconds`, or still
    used by an image that is not deleted or by a live machine are skipped.

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a machine or a key with `machine_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_machine_providers` leaves
    out the provider.

    Writes an audit entry. Scope: `admin`. People: `admin` and above.

    Args:
        provider (str):
        body (ProviderTemplateCleanupRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderTemplateCleanupResult]
    """

    kwargs = _get_kwargs(
        provider=provider,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProviderTemplateCleanupRequest | Unset = UNSET,
) -> Error | ProviderTemplateCleanupResult | None:
    """Delete unused Meadow-named templates at a machine provider

     Deletes templates named `meadow-*` in the project's provider account (never
    customer-named templates). It considers only templates Meadow built for this
    project with the project's provider key: another project can store the same
    provider key, and its templates are neither deleted nor listed. Templates in
    `keep_template_ids`, updated more recently than `older_than_seconds`, or still
    used by an image that is not deleted or by a live machine are skipped.

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a machine or a key with `machine_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_machine_providers` leaves
    out the provider.

    Writes an audit entry. Scope: `admin`. People: `admin` and above.

    Args:
        provider (str):
        body (ProviderTemplateCleanupRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderTemplateCleanupResult
    """

    return (
        await asyncio_detailed(
            provider=provider,
            client=client,
            body=body,
        )
    ).parsed
