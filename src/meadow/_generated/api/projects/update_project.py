from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.project import Project
from ...models.project_update import ProjectUpdate
from ...types import Response


def _get_kwargs(
    project_id: str,
    *,
    body: ProjectUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/projects/{project_id}".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Project:
    if response.status_code == 200:
        response_200 = Project.from_dict(response.json())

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
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ProjectUpdate,
) -> Response[Error | Project]:
    """Update a project

     Changes the name, the webhook address, the routing defaults, the caps
    (`max_sandboxes`, `max_always_on_sandboxes`, `default_output_cap`,
    `max_egress_gb`), `restricted`, `zdr`, `allow_public_ports`,
    `allow_direct_signed_file_urls` and `allow_external_snapshot_shares`, and can
    rotate the webhook secret. Each field's description below says who may set it
    and when it is refused. Fields you leave out stay as they are.

    Rules:

    - `routing` is replaced as a whole. A patch that sends `routing` with one field
      drops every other routing field. Read the project, change the routing object,
      and send all of it.
    - `webhook_url: null` removes the webhook address.
    - `rotate_webhook_secret: true` replaces the webhook secret and returns the new
      one once in `webhook_secret`. The previous secret stays valid for 24 hours.
      See the `sandboxEvent` webhook for how deliveries are signed during that time.
      The rotation and the other fields of the same request are applied together
      or not at all.
    - Unknown fields return 400, also inside `routing`.
    - `only` and `ignore` lists that contradict each other return 400
      `parameter_invalid` naming the `ignore` list: the same entry in both, or a
      bare provider in `ignore` with a `provider:key` entry of that provider in
      `only`.
    - A `provider:key` entry that names a key by its name needs a key of that
      provider with that name that serves this project. Otherwise the call returns
      400 `parameter_invalid` naming the list. Meadow stores the key's id and shows
      its current name.
    - `restricted: true` hides the project from every `member` and `viewer` who
      was not added to it with `addProjectMember`, from the next request on.
      `false` shows it to everyone in the account again. Owners and admins always
      see it, and so does every API key. When the project becomes restricted, the same
      transaction revokes every live key in it that a `member` or `viewer` outside
      it minted, with the keys minted from them. Each gets an `api_key.deleted`
      audit entry with `reason` `project.updated`. Setting `false` again does not
      bring them back.

    Scope: `admin`. People: `owner` or `admin`.

    Args:
        project_id (str):
        body (ProjectUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Project]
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
    body: ProjectUpdate,
) -> Error | Project | None:
    """Update a project

     Changes the name, the webhook address, the routing defaults, the caps
    (`max_sandboxes`, `max_always_on_sandboxes`, `default_output_cap`,
    `max_egress_gb`), `restricted`, `zdr`, `allow_public_ports`,
    `allow_direct_signed_file_urls` and `allow_external_snapshot_shares`, and can
    rotate the webhook secret. Each field's description below says who may set it
    and when it is refused. Fields you leave out stay as they are.

    Rules:

    - `routing` is replaced as a whole. A patch that sends `routing` with one field
      drops every other routing field. Read the project, change the routing object,
      and send all of it.
    - `webhook_url: null` removes the webhook address.
    - `rotate_webhook_secret: true` replaces the webhook secret and returns the new
      one once in `webhook_secret`. The previous secret stays valid for 24 hours.
      See the `sandboxEvent` webhook for how deliveries are signed during that time.
      The rotation and the other fields of the same request are applied together
      or not at all.
    - Unknown fields return 400, also inside `routing`.
    - `only` and `ignore` lists that contradict each other return 400
      `parameter_invalid` naming the `ignore` list: the same entry in both, or a
      bare provider in `ignore` with a `provider:key` entry of that provider in
      `only`.
    - A `provider:key` entry that names a key by its name needs a key of that
      provider with that name that serves this project. Otherwise the call returns
      400 `parameter_invalid` naming the list. Meadow stores the key's id and shows
      its current name.
    - `restricted: true` hides the project from every `member` and `viewer` who
      was not added to it with `addProjectMember`, from the next request on.
      `false` shows it to everyone in the account again. Owners and admins always
      see it, and so does every API key. When the project becomes restricted, the same
      transaction revokes every live key in it that a `member` or `viewer` outside
      it minted, with the keys minted from them. Each gets an `api_key.deleted`
      audit entry with `reason` `project.updated`. Setting `false` again does not
      bring them back.

    Scope: `admin`. People: `owner` or `admin`.

    Args:
        project_id (str):
        body (ProjectUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Project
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
    body: ProjectUpdate,
) -> Response[Error | Project]:
    """Update a project

     Changes the name, the webhook address, the routing defaults, the caps
    (`max_sandboxes`, `max_always_on_sandboxes`, `default_output_cap`,
    `max_egress_gb`), `restricted`, `zdr`, `allow_public_ports`,
    `allow_direct_signed_file_urls` and `allow_external_snapshot_shares`, and can
    rotate the webhook secret. Each field's description below says who may set it
    and when it is refused. Fields you leave out stay as they are.

    Rules:

    - `routing` is replaced as a whole. A patch that sends `routing` with one field
      drops every other routing field. Read the project, change the routing object,
      and send all of it.
    - `webhook_url: null` removes the webhook address.
    - `rotate_webhook_secret: true` replaces the webhook secret and returns the new
      one once in `webhook_secret`. The previous secret stays valid for 24 hours.
      See the `sandboxEvent` webhook for how deliveries are signed during that time.
      The rotation and the other fields of the same request are applied together
      or not at all.
    - Unknown fields return 400, also inside `routing`.
    - `only` and `ignore` lists that contradict each other return 400
      `parameter_invalid` naming the `ignore` list: the same entry in both, or a
      bare provider in `ignore` with a `provider:key` entry of that provider in
      `only`.
    - A `provider:key` entry that names a key by its name needs a key of that
      provider with that name that serves this project. Otherwise the call returns
      400 `parameter_invalid` naming the list. Meadow stores the key's id and shows
      its current name.
    - `restricted: true` hides the project from every `member` and `viewer` who
      was not added to it with `addProjectMember`, from the next request on.
      `false` shows it to everyone in the account again. Owners and admins always
      see it, and so does every API key. When the project becomes restricted, the same
      transaction revokes every live key in it that a `member` or `viewer` outside
      it minted, with the keys minted from them. Each gets an `api_key.deleted`
      audit entry with `reason` `project.updated`. Setting `false` again does not
      bring them back.

    Scope: `admin`. People: `owner` or `admin`.

    Args:
        project_id (str):
        body (ProjectUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Project]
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
    body: ProjectUpdate,
) -> Error | Project | None:
    """Update a project

     Changes the name, the webhook address, the routing defaults, the caps
    (`max_sandboxes`, `max_always_on_sandboxes`, `default_output_cap`,
    `max_egress_gb`), `restricted`, `zdr`, `allow_public_ports`,
    `allow_direct_signed_file_urls` and `allow_external_snapshot_shares`, and can
    rotate the webhook secret. Each field's description below says who may set it
    and when it is refused. Fields you leave out stay as they are.

    Rules:

    - `routing` is replaced as a whole. A patch that sends `routing` with one field
      drops every other routing field. Read the project, change the routing object,
      and send all of it.
    - `webhook_url: null` removes the webhook address.
    - `rotate_webhook_secret: true` replaces the webhook secret and returns the new
      one once in `webhook_secret`. The previous secret stays valid for 24 hours.
      See the `sandboxEvent` webhook for how deliveries are signed during that time.
      The rotation and the other fields of the same request are applied together
      or not at all.
    - Unknown fields return 400, also inside `routing`.
    - `only` and `ignore` lists that contradict each other return 400
      `parameter_invalid` naming the `ignore` list: the same entry in both, or a
      bare provider in `ignore` with a `provider:key` entry of that provider in
      `only`.
    - A `provider:key` entry that names a key by its name needs a key of that
      provider with that name that serves this project. Otherwise the call returns
      400 `parameter_invalid` naming the list. Meadow stores the key's id and shows
      its current name.
    - `restricted: true` hides the project from every `member` and `viewer` who
      was not added to it with `addProjectMember`, from the next request on.
      `false` shows it to everyone in the account again. Owners and admins always
      see it, and so does every API key. When the project becomes restricted, the same
      transaction revokes every live key in it that a `member` or `viewer` outside
      it minted, with the keys minted from them. Each gets an `api_key.deleted`
      audit entry with `reason` `project.updated`. Setting `false` again does not
      bring them back.

    Scope: `admin`. People: `owner` or `admin`.

    Args:
        project_id (str):
        body (ProjectUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Project
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
        )
    ).parsed
