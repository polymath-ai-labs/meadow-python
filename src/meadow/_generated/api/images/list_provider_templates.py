from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_template_list import ProviderTemplateList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    provider: str,
    *,
    meadow_only: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["meadow_only"] = meadow_only

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/providers/{provider}/templates".format(
            provider=quote(str(provider), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ProviderTemplateList:
    if response.status_code == 200:
        response_200 = ProviderTemplateList.from_dict(response.json())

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
) -> Response[Error | ProviderTemplateList]:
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
    meadow_only: bool | Unset = False,
) -> Response[Error | ProviderTemplateList]:
    """List templates at a sandbox provider

     Lists the templates in the project's provider account (for E2B, `GET /v2/templates`)
    that Meadow built for this project with the project's provider key. Another
    project can store the same provider key: its templates, snapshot templates and
    templates Meadow did not build are left out. Pass `meadow_only=true` to return
    only templates Meadow named (`meadow-*`).

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a sandbox or a key with `sandbox_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_sandbox_providers` leaves
    out the provider.

    Scope: `sandboxes`. People: `viewer` and above.

    Args:
        provider (str):
        meadow_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderTemplateList]
    """

    kwargs = _get_kwargs(
        provider=provider,
        meadow_only=meadow_only,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    meadow_only: bool | Unset = False,
) -> Error | ProviderTemplateList | None:
    """List templates at a sandbox provider

     Lists the templates in the project's provider account (for E2B, `GET /v2/templates`)
    that Meadow built for this project with the project's provider key. Another
    project can store the same provider key: its templates, snapshot templates and
    templates Meadow did not build are left out. Pass `meadow_only=true` to return
    only templates Meadow named (`meadow-*`).

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a sandbox or a key with `sandbox_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_sandbox_providers` leaves
    out the provider.

    Scope: `sandboxes`. People: `viewer` and above.

    Args:
        provider (str):
        meadow_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderTemplateList
    """

    return sync_detailed(
        provider=provider,
        client=client,
        meadow_only=meadow_only,
    ).parsed


async def asyncio_detailed(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    meadow_only: bool | Unset = False,
) -> Response[Error | ProviderTemplateList]:
    """List templates at a sandbox provider

     Lists the templates in the project's provider account (for E2B, `GET /v2/templates`)
    that Meadow built for this project with the project's provider key. Another
    project can store the same provider key: its templates, snapshot templates and
    templates Meadow did not build are left out. Pass `meadow_only=true` to return
    only templates Meadow named (`meadow-*`).

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a sandbox or a key with `sandbox_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_sandbox_providers` leaves
    out the provider.

    Scope: `sandboxes`. People: `viewer` and above.

    Args:
        provider (str):
        meadow_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderTemplateList]
    """

    kwargs = _get_kwargs(
        provider=provider,
        meadow_only=meadow_only,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    meadow_only: bool | Unset = False,
) -> Error | ProviderTemplateList | None:
    """List templates at a sandbox provider

     Lists the templates in the project's provider account (for E2B, `GET /v2/templates`)
    that Meadow built for this project with the project's provider key. Another
    project can store the same provider key: its templates, snapshot templates and
    templates Meadow did not build are left out. Pass `meadow_only=true` to return
    only templates Meadow named (`meadow-*`).

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a sandbox or a key with `sandbox_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_sandbox_providers` leaves
    out the provider.

    Scope: `sandboxes`. People: `viewer` and above.

    Args:
        provider (str):
        meadow_only (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderTemplateList
    """

    return (
        await asyncio_detailed(
            provider=provider,
            client=client,
            meadow_only=meadow_only,
        )
    ).parsed
