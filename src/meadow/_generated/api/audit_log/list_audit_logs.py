from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_audit_logs_response_200 import ListAuditLogsResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    project_id: str | Unset = UNSET,
    actor_key_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params["type"] = type_

    params["project_id"] = project_id

    params["actor_key_id"] = actor_key_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/audit-logs",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListAuditLogsResponse200:
    if response.status_code == 200:
        response_200 = ListAuditLogsResponse200.from_dict(response.json())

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
) -> Response[Error | ListAuditLogsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    project_id: str | Unset = UNSET,
    actor_key_id: str | Unset = UNSET,
) -> Response[Error | ListAuditLogsResponse200]:
    """List changes made to the account

     Returns the record of changes made through the API to keys, projects, provider
    keys and budgets, newest first: who made the change (the API key), what
    changed, when, and the id of the request. An entry is written in the same
    transaction as its change: a change that stands always has its entry, and a
    change whose entry cannot be written is not made and returns 500. Reads and
    model or sandbox calls are not recorded here.

    An entry never holds a key secret, a vendor credential, a webhook secret or a
    webhook address. `details.fields` names what the request set, and
    `details.values` holds the new values of the fields that are safe to show.

    Entries are kept 400 days on the hosted service.

    Scope: `admin`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        type_ (str | Unset):
        project_id (str | Unset):
        actor_key_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAuditLogsResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        type_=type_,
        project_id=project_id,
        actor_key_id=actor_key_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    project_id: str | Unset = UNSET,
    actor_key_id: str | Unset = UNSET,
) -> Error | ListAuditLogsResponse200 | None:
    """List changes made to the account

     Returns the record of changes made through the API to keys, projects, provider
    keys and budgets, newest first: who made the change (the API key), what
    changed, when, and the id of the request. An entry is written in the same
    transaction as its change: a change that stands always has its entry, and a
    change whose entry cannot be written is not made and returns 500. Reads and
    model or sandbox calls are not recorded here.

    An entry never holds a key secret, a vendor credential, a webhook secret or a
    webhook address. `details.fields` names what the request set, and
    `details.values` holds the new values of the fields that are safe to show.

    Entries are kept 400 days on the hosted service.

    Scope: `admin`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        type_ (str | Unset):
        project_id (str | Unset):
        actor_key_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAuditLogsResponse200
    """

    return sync_detailed(
        client=client,
        limit=limit,
        cursor=cursor,
        type_=type_,
        project_id=project_id,
        actor_key_id=actor_key_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    project_id: str | Unset = UNSET,
    actor_key_id: str | Unset = UNSET,
) -> Response[Error | ListAuditLogsResponse200]:
    """List changes made to the account

     Returns the record of changes made through the API to keys, projects, provider
    keys and budgets, newest first: who made the change (the API key), what
    changed, when, and the id of the request. An entry is written in the same
    transaction as its change: a change that stands always has its entry, and a
    change whose entry cannot be written is not made and returns 500. Reads and
    model or sandbox calls are not recorded here.

    An entry never holds a key secret, a vendor credential, a webhook secret or a
    webhook address. `details.fields` names what the request set, and
    `details.values` holds the new values of the fields that are safe to show.

    Entries are kept 400 days on the hosted service.

    Scope: `admin`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        type_ (str | Unset):
        project_id (str | Unset):
        actor_key_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListAuditLogsResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        cursor=cursor,
        type_=type_,
        project_id=project_id,
        actor_key_id=actor_key_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    type_: str | Unset = UNSET,
    project_id: str | Unset = UNSET,
    actor_key_id: str | Unset = UNSET,
) -> Error | ListAuditLogsResponse200 | None:
    """List changes made to the account

     Returns the record of changes made through the API to keys, projects, provider
    keys and budgets, newest first: who made the change (the API key), what
    changed, when, and the id of the request. An entry is written in the same
    transaction as its change: a change that stands always has its entry, and a
    change whose entry cannot be written is not made and returns 500. Reads and
    model or sandbox calls are not recorded here.

    An entry never holds a key secret, a vendor credential, a webhook secret or a
    webhook address. `details.fields` names what the request set, and
    `details.values` holds the new values of the fields that are safe to show.

    Entries are kept 400 days on the hosted service.

    Scope: `admin`.

    Args:
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        type_ (str | Unset):
        project_id (str | Unset):
        actor_key_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListAuditLogsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            cursor=cursor,
            type_=type_,
            project_id=project_id,
            actor_key_id=actor_key_id,
        )
    ).parsed
