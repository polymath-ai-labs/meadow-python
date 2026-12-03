from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.project import Project
from ...models.project_create import ProjectCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ProjectCreate,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/projects",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Project:
    if response.status_code == 201:
        response_201 = Project.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 429:
        response_429 = Error.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Project]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ProjectCreate,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Project]:
    """Create a project

     Creates a project in the account. `name` is required. The response carries
    `webhook_secret` once. Store it: it signs the webhook deliveries of this
    project and is not shown again unless you rotate it.

    A new project has no keys. Mint one with `POST /v1/keys` and the new
    `project_id`.

    Rules:

    - `routing` sets defaults for every request made with this project's keys. See
      the `ProjectWrite` schema.
    - `webhook_url` must be an `https` URL whose host resolves now, only to public
      addresses.
    - Unknown fields return 400, also inside `routing`. A misspelled `lock` or
      `only` would otherwise be ignored.
    - Send `Idempotency-Key` so a retry cannot create a second project. A retry
      by the same API key with the same `Idempotency-Key` and body returns the
      first response with `Idempotent-Replayed: true` and **without
      `webhook_secret`**: Meadow never saves a one-time secret. If you lost the
      first response, rotate the secret with `rotate_webhook_secret`.

    Scope: `admin`.

    Args:
        idempotency_key (str | Unset):
        body (ProjectCreate): The body of `createProject`. `name` is required here. On
            `updateProject` every field is optional.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Project]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ProjectCreate,
    idempotency_key: str | Unset = UNSET,
) -> Error | Project | None:
    """Create a project

     Creates a project in the account. `name` is required. The response carries
    `webhook_secret` once. Store it: it signs the webhook deliveries of this
    project and is not shown again unless you rotate it.

    A new project has no keys. Mint one with `POST /v1/keys` and the new
    `project_id`.

    Rules:

    - `routing` sets defaults for every request made with this project's keys. See
      the `ProjectWrite` schema.
    - `webhook_url` must be an `https` URL whose host resolves now, only to public
      addresses.
    - Unknown fields return 400, also inside `routing`. A misspelled `lock` or
      `only` would otherwise be ignored.
    - Send `Idempotency-Key` so a retry cannot create a second project. A retry
      by the same API key with the same `Idempotency-Key` and body returns the
      first response with `Idempotent-Replayed: true` and **without
      `webhook_secret`**: Meadow never saves a one-time secret. If you lost the
      first response, rotate the secret with `rotate_webhook_secret`.

    Scope: `admin`.

    Args:
        idempotency_key (str | Unset):
        body (ProjectCreate): The body of `createProject`. `name` is required here. On
            `updateProject` every field is optional.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Project
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ProjectCreate,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Project]:
    """Create a project

     Creates a project in the account. `name` is required. The response carries
    `webhook_secret` once. Store it: it signs the webhook deliveries of this
    project and is not shown again unless you rotate it.

    A new project has no keys. Mint one with `POST /v1/keys` and the new
    `project_id`.

    Rules:

    - `routing` sets defaults for every request made with this project's keys. See
      the `ProjectWrite` schema.
    - `webhook_url` must be an `https` URL whose host resolves now, only to public
      addresses.
    - Unknown fields return 400, also inside `routing`. A misspelled `lock` or
      `only` would otherwise be ignored.
    - Send `Idempotency-Key` so a retry cannot create a second project. A retry
      by the same API key with the same `Idempotency-Key` and body returns the
      first response with `Idempotent-Replayed: true` and **without
      `webhook_secret`**: Meadow never saves a one-time secret. If you lost the
      first response, rotate the secret with `rotate_webhook_secret`.

    Scope: `admin`.

    Args:
        idempotency_key (str | Unset):
        body (ProjectCreate): The body of `createProject`. `name` is required here. On
            `updateProject` every field is optional.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Project]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ProjectCreate,
    idempotency_key: str | Unset = UNSET,
) -> Error | Project | None:
    """Create a project

     Creates a project in the account. `name` is required. The response carries
    `webhook_secret` once. Store it: it signs the webhook deliveries of this
    project and is not shown again unless you rotate it.

    A new project has no keys. Mint one with `POST /v1/keys` and the new
    `project_id`.

    Rules:

    - `routing` sets defaults for every request made with this project's keys. See
      the `ProjectWrite` schema.
    - `webhook_url` must be an `https` URL whose host resolves now, only to public
      addresses.
    - Unknown fields return 400, also inside `routing`. A misspelled `lock` or
      `only` would otherwise be ignored.
    - Send `Idempotency-Key` so a retry cannot create a second project. A retry
      by the same API key with the same `Idempotency-Key` and body returns the
      first response with `Idempotent-Replayed: true` and **without
      `webhook_secret`**: Meadow never saves a one-time secret. If you lost the
      first response, rotate the secret with `rotate_webhook_secret`.

    Scope: `admin`.

    Args:
        idempotency_key (str | Unset):
        body (ProjectCreate): The body of `createProject`. `name` is required here. On
            `updateProject` every field is optional.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Project
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
