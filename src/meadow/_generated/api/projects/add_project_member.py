from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.project_member import ProjectMember
from ...types import Response


def _get_kwargs(
    project_id: str,
    user_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/projects/{project_id}/members/{user_id}".format(
            project_id=quote(str(project_id), safe=""),
            user_id=quote(str(user_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ProjectMember:
    if response.status_code == 200:
        response_200 = ProjectMember.from_dict(response.json())

        return response_200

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
) -> Response[Error | ProjectMember]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProjectMember]:
    """ Add a person to a project

     Adds a person of the account to the project, so they see it while it is
    restricted. Adding a person who is already there returns their row and
    changes nothing. A user id that is not a person in the account returns 404
    `member_not_found`. Removing the person from the account removes the row.

    Scope: `admin`. People: `owner` or `admin`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/projects/$PROJECT_ID/members/$USER_ID" \\
      -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Args:
        project_id (str):
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProjectMember]
     """

    kwargs = _get_kwargs(
        project_id=project_id,
        user_id=user_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProjectMember | None:
    """ Add a person to a project

     Adds a person of the account to the project, so they see it while it is
    restricted. Adding a person who is already there returns their row and
    changes nothing. A user id that is not a person in the account returns 404
    `member_not_found`. Removing the person from the account removes the row.

    Scope: `admin`. People: `owner` or `admin`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/projects/$PROJECT_ID/members/$USER_ID" \\
      -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Args:
        project_id (str):
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProjectMember
     """

    return sync_detailed(
        project_id=project_id,
        user_id=user_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    project_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProjectMember]:
    """ Add a person to a project

     Adds a person of the account to the project, so they see it while it is
    restricted. Adding a person who is already there returns their row and
    changes nothing. A user id that is not a person in the account returns 404
    `member_not_found`. Removing the person from the account removes the row.

    Scope: `admin`. People: `owner` or `admin`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/projects/$PROJECT_ID/members/$USER_ID" \\
      -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Args:
        project_id (str):
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProjectMember]
     """

    kwargs = _get_kwargs(
        project_id=project_id,
        user_id=user_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | ProjectMember | None:
    """ Add a person to a project

     Adds a person of the account to the project, so they see it while it is
    restricted. Adding a person who is already there returns their row and
    changes nothing. A user id that is not a person in the account returns 404
    `member_not_found`. Removing the person from the account removes the row.

    Scope: `admin`. People: `owner` or `admin`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/projects/$PROJECT_ID/members/$USER_ID" \\
      -H "Authorization: Bearer $SESSION_TOKEN"
    ```

    Args:
        project_id (str):
        user_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProjectMember
     """

    return (
        await asyncio_detailed(
            project_id=project_id,
            user_id=user_id,
            client=client,
        )
    ).parsed
