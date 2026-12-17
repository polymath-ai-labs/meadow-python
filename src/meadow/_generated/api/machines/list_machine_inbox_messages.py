from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_inbox_message_list import MachineInboxMessageList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    machine_id: str,
    *,
    limit: int | Unset = 50,
    include_acked: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["include_acked"] = include_acked

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/machines/{machine_id}/inbox".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MachineInboxMessageList:
    if response.status_code == 200:
        response_200 = MachineInboxMessageList.from_dict(response.json())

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
) -> Response[Error | MachineInboxMessageList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    include_acked: bool | Unset = False,
) -> Response[Error | MachineInboxMessageList]:
    """List unacknowledged inbox messages for a machine

     Lists non-expired inbox messages for a machine in creation order. By default,
    returns only unacknowledged (`pending` and `delivered`) messages so agents
    can catch up after a reconnect. Pass `include_acked=true` to include
    acknowledged messages.

    When zero data retention (ZDR) is enabled on the project, key or machine, this
    route answers `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member).

    Args:
        machine_id (str):
        limit (int | Unset):  Default: 50.
        include_acked (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineInboxMessageList]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        limit=limit,
        include_acked=include_acked,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    include_acked: bool | Unset = False,
) -> Error | MachineInboxMessageList | None:
    """List unacknowledged inbox messages for a machine

     Lists non-expired inbox messages for a machine in creation order. By default,
    returns only unacknowledged (`pending` and `delivered`) messages so agents
    can catch up after a reconnect. Pass `include_acked=true` to include
    acknowledged messages.

    When zero data retention (ZDR) is enabled on the project, key or machine, this
    route answers `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member).

    Args:
        machine_id (str):
        limit (int | Unset):  Default: 50.
        include_acked (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineInboxMessageList
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        limit=limit,
        include_acked=include_acked,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    include_acked: bool | Unset = False,
) -> Response[Error | MachineInboxMessageList]:
    """List unacknowledged inbox messages for a machine

     Lists non-expired inbox messages for a machine in creation order. By default,
    returns only unacknowledged (`pending` and `delivered`) messages so agents
    can catch up after a reconnect. Pass `include_acked=true` to include
    acknowledged messages.

    When zero data retention (ZDR) is enabled on the project, key or machine, this
    route answers `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member).

    Args:
        machine_id (str):
        limit (int | Unset):  Default: 50.
        include_acked (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineInboxMessageList]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        limit=limit,
        include_acked=include_acked,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 50,
    include_acked: bool | Unset = False,
) -> Error | MachineInboxMessageList | None:
    """List unacknowledged inbox messages for a machine

     Lists non-expired inbox messages for a machine in creation order. By default,
    returns only unacknowledged (`pending` and `delivered`) messages so agents
    can catch up after a reconnect. Pass `include_acked=true` to include
    acknowledged messages.

    When zero data retention (ZDR) is enabled on the project, key or machine, this
    route answers `403` `zdr_disallowed`.

    Scope: `machines` (or signed-in project member).

    Args:
        machine_id (str):
        limit (int | Unset):  Default: 50.
        include_acked (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineInboxMessageList
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            limit=limit,
            include_acked=include_acked,
        )
    ).parsed
