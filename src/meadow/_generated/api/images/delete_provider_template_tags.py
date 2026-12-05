from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_template_tags_delete_request import ProviderTemplateTagsDeleteRequest
from ...types import Response


def _get_kwargs(
    provider: str,
    *,
    body: ProviderTemplateTagsDeleteRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/providers/{provider}/templates/tags".format(
            provider=quote(str(provider), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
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
    body: ProviderTemplateTagsDeleteRequest,
) -> Response[Any | Error]:
    """Delete tags from a provider template

     Removes one or more tags from `template` without deleting the underlying builds
    (for E2B, `DELETE /templates/tags`). `template` must name a template Meadow
    built for this project with the project's provider key; any other returns 404.
    A `team/` namespace and a `:tag` suffix are removed before the check, and the
    provider gets the name without them. Each tag must match Docker's tag form.

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a sandbox or a key with `sandbox_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_sandbox_providers` leaves
    out the provider.

    Writes an audit entry. Scope: `admin`. People: `admin` and above.

    Args:
        provider (str):
        body (ProviderTemplateTagsDeleteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: ProviderTemplateTagsDeleteRequest,
) -> Any | Error | None:
    """Delete tags from a provider template

     Removes one or more tags from `template` without deleting the underlying builds
    (for E2B, `DELETE /templates/tags`). `template` must name a template Meadow
    built for this project with the project's provider key; any other returns 404.
    A `team/` namespace and a `:tag` suffix are removed before the check, and the
    provider gets the name without them. Each tag must match Docker's tag form.

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a sandbox or a key with `sandbox_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_sandbox_providers` leaves
    out the provider.

    Writes an audit entry. Scope: `admin`. People: `admin` and above.

    Args:
        provider (str):
        body (ProviderTemplateTagsDeleteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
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
    body: ProviderTemplateTagsDeleteRequest,
) -> Response[Any | Error]:
    """Delete tags from a provider template

     Removes one or more tags from `template` without deleting the underlying builds
    (for E2B, `DELETE /templates/tags`). `template` must name a template Meadow
    built for this project with the project's provider key; any other returns 404.
    A `team/` namespace and a `:tag` suffix are removed before the check, and the
    provider gets the name without them. Each tag must match Docker's tag form.

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a sandbox or a key with `sandbox_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_sandbox_providers` leaves
    out the provider.

    Writes an audit entry. Scope: `admin`. People: `admin` and above.

    Args:
        provider (str):
        body (ProviderTemplateTagsDeleteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: ProviderTemplateTagsDeleteRequest,
) -> Any | Error | None:
    """Delete tags from a provider template

     Removes one or more tags from `template` without deleting the underlying builds
    (for E2B, `DELETE /templates/tags`). `template` must name a template Meadow
    built for this project with the project's provider key; any other returns 404.
    A `team/` namespace and a `:tag` suffix are removed before the check, and the
    provider gets the name without them. Each tag must match Docker's tag form.

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a sandbox or a key with `sandbox_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_sandbox_providers` leaves
    out the provider.

    Writes an audit entry. Scope: `admin`. People: `admin` and above.

    Args:
        provider (str):
        body (ProviderTemplateTagsDeleteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            provider=provider,
            client=client,
            body=body,
        )
    ).parsed
