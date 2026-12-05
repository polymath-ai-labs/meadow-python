from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    project_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/projects/{project_id}".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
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
) -> Response[Any | Error]:
    """Delete a project

     Deletes the project and revokes every API key in it. This cannot be undone.
    The project is gone for every route: reading, changing or deleting it again
    returns 404, and no key can be minted into it. Its keys are kept as revoked
    keys: `GET /v1/keys/{key_id}` and `GET /v1/keys` still return them, with
    `revoked_at` set and `project_id` naming the deleted project, and their
    secrets get 401 `api_key_revoked` like any revoked key. A key revoked before
    keeps its first `revoked_at`. The keys minted from the project's keys are
    revoked too, in every project, as `DELETE /v1/keys/{key_id}` revokes the keys
    minted from a key. Each key that was not revoked gets an `api_key.deleted`
    audit entry with `reason` `project.deleted` and the key's own `project_id`.

    The call returns 409, with a message that names the reason, while any of these
    holds. A refused delete removes nothing.

    - The project is the account's last one: `error.code` is `last_project`. An
      account keeps at least one project. Create another project first.
    - The project has sandboxes that are not `terminated` or `failed`, or sandboxes
      Meadow is still removing at the provider. A sandbox whose create failed without
      a clear answer from the provider can block the delete until that sandbox's own
      lifetime would have ended.
    - The project has images, or image builds Meadow is still removing at the
      provider. Delete the images first.
    - The project has build contexts that have not expired. They expire 24 hours
      after their last use and cannot be deleted by hand.
    - The project's keys and the keys minted from them hold every admin key of the
      account that is neither revoked nor expired: `error.code` is
      `last_admin_key`. An admin key that an API key mints is minted from that
      key, so create the new admin key in another project from the dashboard.
    - A key in the project has a limit, and a live key in another project counts
      against it: `error.code` is `project_has_dependent_keys`. Revoke those keys
      first.

    Scope: `admin`.

    Args:
        project_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete a project

     Deletes the project and revokes every API key in it. This cannot be undone.
    The project is gone for every route: reading, changing or deleting it again
    returns 404, and no key can be minted into it. Its keys are kept as revoked
    keys: `GET /v1/keys/{key_id}` and `GET /v1/keys` still return them, with
    `revoked_at` set and `project_id` naming the deleted project, and their
    secrets get 401 `api_key_revoked` like any revoked key. A key revoked before
    keeps its first `revoked_at`. The keys minted from the project's keys are
    revoked too, in every project, as `DELETE /v1/keys/{key_id}` revokes the keys
    minted from a key. Each key that was not revoked gets an `api_key.deleted`
    audit entry with `reason` `project.deleted` and the key's own `project_id`.

    The call returns 409, with a message that names the reason, while any of these
    holds. A refused delete removes nothing.

    - The project is the account's last one: `error.code` is `last_project`. An
      account keeps at least one project. Create another project first.
    - The project has sandboxes that are not `terminated` or `failed`, or sandboxes
      Meadow is still removing at the provider. A sandbox whose create failed without
      a clear answer from the provider can block the delete until that sandbox's own
      lifetime would have ended.
    - The project has images, or image builds Meadow is still removing at the
      provider. Delete the images first.
    - The project has build contexts that have not expired. They expire 24 hours
      after their last use and cannot be deleted by hand.
    - The project's keys and the keys minted from them hold every admin key of the
      account that is neither revoked nor expired: `error.code` is
      `last_admin_key`. An admin key that an API key mints is minted from that
      key, so create the new admin key in another project from the dashboard.
    - A key in the project has a limit, and a live key in another project counts
      against it: `error.code` is `project_has_dependent_keys`. Revoke those keys
      first.

    Scope: `admin`.

    Args:
        project_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete a project

     Deletes the project and revokes every API key in it. This cannot be undone.
    The project is gone for every route: reading, changing or deleting it again
    returns 404, and no key can be minted into it. Its keys are kept as revoked
    keys: `GET /v1/keys/{key_id}` and `GET /v1/keys` still return them, with
    `revoked_at` set and `project_id` naming the deleted project, and their
    secrets get 401 `api_key_revoked` like any revoked key. A key revoked before
    keeps its first `revoked_at`. The keys minted from the project's keys are
    revoked too, in every project, as `DELETE /v1/keys/{key_id}` revokes the keys
    minted from a key. Each key that was not revoked gets an `api_key.deleted`
    audit entry with `reason` `project.deleted` and the key's own `project_id`.

    The call returns 409, with a message that names the reason, while any of these
    holds. A refused delete removes nothing.

    - The project is the account's last one: `error.code` is `last_project`. An
      account keeps at least one project. Create another project first.
    - The project has sandboxes that are not `terminated` or `failed`, or sandboxes
      Meadow is still removing at the provider. A sandbox whose create failed without
      a clear answer from the provider can block the delete until that sandbox's own
      lifetime would have ended.
    - The project has images, or image builds Meadow is still removing at the
      provider. Delete the images first.
    - The project has build contexts that have not expired. They expire 24 hours
      after their last use and cannot be deleted by hand.
    - The project's keys and the keys minted from them hold every admin key of the
      account that is neither revoked nor expired: `error.code` is
      `last_admin_key`. An admin key that an API key mints is minted from that
      key, so create the new admin key in another project from the dashboard.
    - A key in the project has a limit, and a live key in another project counts
      against it: `error.code` is `project_has_dependent_keys`. Revoke those keys
      first.

    Scope: `admin`.

    Args:
        project_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete a project

     Deletes the project and revokes every API key in it. This cannot be undone.
    The project is gone for every route: reading, changing or deleting it again
    returns 404, and no key can be minted into it. Its keys are kept as revoked
    keys: `GET /v1/keys/{key_id}` and `GET /v1/keys` still return them, with
    `revoked_at` set and `project_id` naming the deleted project, and their
    secrets get 401 `api_key_revoked` like any revoked key. A key revoked before
    keeps its first `revoked_at`. The keys minted from the project's keys are
    revoked too, in every project, as `DELETE /v1/keys/{key_id}` revokes the keys
    minted from a key. Each key that was not revoked gets an `api_key.deleted`
    audit entry with `reason` `project.deleted` and the key's own `project_id`.

    The call returns 409, with a message that names the reason, while any of these
    holds. A refused delete removes nothing.

    - The project is the account's last one: `error.code` is `last_project`. An
      account keeps at least one project. Create another project first.
    - The project has sandboxes that are not `terminated` or `failed`, or sandboxes
      Meadow is still removing at the provider. A sandbox whose create failed without
      a clear answer from the provider can block the delete until that sandbox's own
      lifetime would have ended.
    - The project has images, or image builds Meadow is still removing at the
      provider. Delete the images first.
    - The project has build contexts that have not expired. They expire 24 hours
      after their last use and cannot be deleted by hand.
    - The project's keys and the keys minted from them hold every admin key of the
      account that is neither revoked nor expired: `error.code` is
      `last_admin_key`. An admin key that an API key mints is minted from that
      key, so create the new admin key in another project from the dashboard.
    - A key in the project has a limit, and a live key in another project counts
      against it: `error.code` is `project_has_dependent_keys`. Revoke those keys
      first.

    Scope: `admin`.

    Args:
        project_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
        )
    ).parsed
