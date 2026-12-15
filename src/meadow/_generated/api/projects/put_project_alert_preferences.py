from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.project_alert_preferences import ProjectAlertPreferences
from ...models.project_alert_preferences_write import ProjectAlertPreferencesWrite
from ...types import Response


def _get_kwargs(
    project_id: str,
    *,
    body: ProjectAlertPreferencesWrite,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/projects/{project_id}/alert-preferences".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ProjectAlertPreferences:
    if response.status_code == 200:
        response_200 = ProjectAlertPreferences.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = Error.from_dict(response.json())

        return response_409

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
) -> Response[Error | ProjectAlertPreferences]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProjectAlertPreferencesWrite,
) -> Response[Error | ProjectAlertPreferences]:
    """Replace project alert preferences

     Replaces the project's email and webhook master switches and sparse set
    of per-event overrides. Omitted events revert to catalog defaults.
    Requires the current opaque `revision` (`r<version>.c<catalog>`).

    Dashboard `admin` and `owner` roles, or an API key with the `admin`
    scope, may write. Responses carry `Cache-Control: no-store`.

    Args:
        project_id (str):
        body (ProjectAlertPreferencesWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProjectAlertPreferences]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProjectAlertPreferencesWrite,
) -> Error | ProjectAlertPreferences | None:
    """Replace project alert preferences

     Replaces the project's email and webhook master switches and sparse set
    of per-event overrides. Omitted events revert to catalog defaults.
    Requires the current opaque `revision` (`r<version>.c<catalog>`).

    Dashboard `admin` and `owner` roles, or an API key with the `admin`
    scope, may write. Responses carry `Cache-Control: no-store`.

    Args:
        project_id (str):
        body (ProjectAlertPreferencesWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProjectAlertPreferences
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProjectAlertPreferencesWrite,
) -> Response[Error | ProjectAlertPreferences]:
    """Replace project alert preferences

     Replaces the project's email and webhook master switches and sparse set
    of per-event overrides. Omitted events revert to catalog defaults.
    Requires the current opaque `revision` (`r<version>.c<catalog>`).

    Dashboard `admin` and `owner` roles, or an API key with the `admin`
    scope, may write. Responses carry `Cache-Control: no-store`.

    Args:
        project_id (str):
        body (ProjectAlertPreferencesWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProjectAlertPreferences]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProjectAlertPreferencesWrite,
) -> Error | ProjectAlertPreferences | None:
    """Replace project alert preferences

     Replaces the project's email and webhook master switches and sparse set
    of per-event overrides. Omitted events revert to catalog defaults.
    Requires the current opaque `revision` (`r<version>.c<catalog>`).

    Dashboard `admin` and `owner` roles, or an API key with the `admin`
    scope, may write. Responses carry `Cache-Control: no-store`.

    Args:
        project_id (str):
        body (ProjectAlertPreferencesWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProjectAlertPreferences
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
        )
    ).parsed
