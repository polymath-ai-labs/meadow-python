from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_template_tags_assign_request import ProviderTemplateTagsAssignRequest
from ...models.provider_template_tags_assign_result import ProviderTemplateTagsAssignResult
from ...types import Response


def _get_kwargs(
    provider: str,
    *,
    body: ProviderTemplateTagsAssignRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/providers/{provider}/templates/tags".format(
            provider=quote(str(provider), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ProviderTemplateTagsAssignResult:
    if response.status_code == 200:
        response_200 = ProviderTemplateTagsAssignResult.from_dict(response.json())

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
) -> Response[Error | ProviderTemplateTagsAssignResult]:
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
    body: ProviderTemplateTagsAssignRequest,
) -> Response[Error | ProviderTemplateTagsAssignResult]:
    """Assign tags to a provider template build

     Assigns one or more tags to `target` (`name:tag` or `name:build_id`; for E2B,
    `POST /templates/tags`). `target` must name a template Meadow built for this
    project with the project's provider key; any other returns 404. A `team/`
    namespace is removed before the check, and the provider gets the reference
    without it. Each tag, and the part of `target` after the colon, must match
    Docker's tag form: a letter, digit or underscore, then at most 127 letters,
    digits, underscores, dots and hyphens.

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a machine or a key with `machine_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_machine_providers` leaves
    out the provider.

    Writes an audit entry. Scope: `admin`. People: `admin` and above.

    Args:
        provider (str):
        body (ProviderTemplateTagsAssignRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderTemplateTagsAssignResult]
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
    body: ProviderTemplateTagsAssignRequest,
) -> Error | ProviderTemplateTagsAssignResult | None:
    """Assign tags to a provider template build

     Assigns one or more tags to `target` (`name:tag` or `name:build_id`; for E2B,
    `POST /templates/tags`). `target` must name a template Meadow built for this
    project with the project's provider key; any other returns 404. A `team/`
    namespace is removed before the check, and the provider gets the reference
    without it. Each tag, and the part of `target` after the colon, must match
    Docker's tag form: a letter, digit or underscore, then at most 127 letters,
    digits, underscores, dots and hyphens.

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a machine or a key with `machine_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_machine_providers` leaves
    out the provider.

    Writes an audit entry. Scope: `admin`. People: `admin` and above.

    Args:
        provider (str):
        body (ProviderTemplateTagsAssignRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderTemplateTagsAssignResult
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
    body: ProviderTemplateTagsAssignRequest,
) -> Response[Error | ProviderTemplateTagsAssignResult]:
    """Assign tags to a provider template build

     Assigns one or more tags to `target` (`name:tag` or `name:build_id`; for E2B,
    `POST /templates/tags`). `target` must name a template Meadow built for this
    project with the project's provider key; any other returns 404. A `team/`
    namespace is removed before the check, and the provider gets the reference
    without it. Each tag, and the part of `target` after the colon, must match
    Docker's tag form: a letter, digit or underscore, then at most 127 letters,
    digits, underscores, dots and hyphens.

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a machine or a key with `machine_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_machine_providers` leaves
    out the provider.

    Writes an audit entry. Scope: `admin`. People: `admin` and above.

    Args:
        provider (str):
        body (ProviderTemplateTagsAssignRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderTemplateTagsAssignResult]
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
    body: ProviderTemplateTagsAssignRequest,
) -> Error | ProviderTemplateTagsAssignResult | None:
    """Assign tags to a provider template build

     Assigns one or more tags to `target` (`name:tag` or `name:build_id`; for E2B,
    `POST /templates/tags`). `target` must name a template Meadow built for this
    project with the project's provider key; any other returns 404. A `team/`
    namespace is removed before the check, and the provider gets the reference
    without it. Each tag, and the part of `target` after the colon, must match
    Docker's tag form: a letter, digit or underscore, then at most 127 letters,
    digits, underscores, dots and hyphens.

    Returns 403 `feature_disabled` while `e2b-template-management` is off, 403 for a
    key minted into a machine or a key with `machine_scope: "own"`, and 403
    `key_provider_access_denied` for a key whose `allowed_machine_providers` leaves
    out the provider.

    Writes an audit entry. Scope: `admin`. People: `admin` and above.

    Args:
        provider (str):
        body (ProviderTemplateTagsAssignRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderTemplateTagsAssignResult
    """

    return (
        await asyncio_detailed(
            provider=provider,
            client=client,
            body=body,
        )
    ).parsed
