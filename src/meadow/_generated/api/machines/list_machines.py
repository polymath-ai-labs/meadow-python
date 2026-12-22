from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_list import MachineList
from ...models.machine_status import MachineStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: MachineStatus | Unset = UNSET,
    active_only: bool | Unset = False,
    label: list[str] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["active_only"] = active_only

    json_label: list[str] | Unset = UNSET
    if not isinstance(label, Unset):
        json_label = label

    params["label"] = json_label

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/machines",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | MachineList:
    if response.status_code == 200:
        response_200 = MachineList.from_dict(response.json())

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
) -> Response[Error | MachineList]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: MachineStatus | Unset = UNSET,
    active_only: bool | Unset = False,
    label: list[str] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[Error | MachineList]:
    """List machines

     Returns the machines of the key's project, newest first, including ones that
    have ended. Pass `active_only=true` to return only non-terminal machines
    (`queued`, `creating`, `running`, `paused`, `terminating`). Filter by `status`
    and by labels. This call does not reset any machine's idle timer, so it is the
    right call for a dashboard or a poller.

    Scope: `machines`.

    Args:
        status (MachineStatus | Unset): - `queued`: accepted into the opt-in capacity queue with
            zero compute cost and zero
              spend hold until dispatch admission.
            - `creating`: accepted. Meadow is trying providers.
            - `running`: ready for exec, file, port, and SSH calls.
            - `paused`: stopped by `POST /v1/machines/{machine_id}/pause`, with its files
              kept. `POST /v1/machines/{machine_id}/resume` starts it again. Exec, file,
              port, SSH and desktop calls return 409 while it is paused. Treat a status you
              do not know as a new value, not an error.
            - `terminating`: delete was asked for and the provider has not confirmed yet.
            - `terminated`: ended by delete, by `timeout_seconds`, by the idle timeout, or by
              the provider at its own lifetime limit.
            - `failed`: no provider could create it, the queue deadline expired, admission was
              refused, or the provider lost it while it ran. See `failure_reason`.
        active_only (bool | Unset):  Default: False.
        label (list[str] | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineList]
    """

    kwargs = _get_kwargs(
        status=status,
        active_only=active_only,
        label=label,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    status: MachineStatus | Unset = UNSET,
    active_only: bool | Unset = False,
    label: list[str] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Error | MachineList | None:
    """List machines

     Returns the machines of the key's project, newest first, including ones that
    have ended. Pass `active_only=true` to return only non-terminal machines
    (`queued`, `creating`, `running`, `paused`, `terminating`). Filter by `status`
    and by labels. This call does not reset any machine's idle timer, so it is the
    right call for a dashboard or a poller.

    Scope: `machines`.

    Args:
        status (MachineStatus | Unset): - `queued`: accepted into the opt-in capacity queue with
            zero compute cost and zero
              spend hold until dispatch admission.
            - `creating`: accepted. Meadow is trying providers.
            - `running`: ready for exec, file, port, and SSH calls.
            - `paused`: stopped by `POST /v1/machines/{machine_id}/pause`, with its files
              kept. `POST /v1/machines/{machine_id}/resume` starts it again. Exec, file,
              port, SSH and desktop calls return 409 while it is paused. Treat a status you
              do not know as a new value, not an error.
            - `terminating`: delete was asked for and the provider has not confirmed yet.
            - `terminated`: ended by delete, by `timeout_seconds`, by the idle timeout, or by
              the provider at its own lifetime limit.
            - `failed`: no provider could create it, the queue deadline expired, admission was
              refused, or the provider lost it while it ran. See `failure_reason`.
        active_only (bool | Unset):  Default: False.
        label (list[str] | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineList
    """

    return sync_detailed(
        client=client,
        status=status,
        active_only=active_only,
        label=label,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: MachineStatus | Unset = UNSET,
    active_only: bool | Unset = False,
    label: list[str] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[Error | MachineList]:
    """List machines

     Returns the machines of the key's project, newest first, including ones that
    have ended. Pass `active_only=true` to return only non-terminal machines
    (`queued`, `creating`, `running`, `paused`, `terminating`). Filter by `status`
    and by labels. This call does not reset any machine's idle timer, so it is the
    right call for a dashboard or a poller.

    Scope: `machines`.

    Args:
        status (MachineStatus | Unset): - `queued`: accepted into the opt-in capacity queue with
            zero compute cost and zero
              spend hold until dispatch admission.
            - `creating`: accepted. Meadow is trying providers.
            - `running`: ready for exec, file, port, and SSH calls.
            - `paused`: stopped by `POST /v1/machines/{machine_id}/pause`, with its files
              kept. `POST /v1/machines/{machine_id}/resume` starts it again. Exec, file,
              port, SSH and desktop calls return 409 while it is paused. Treat a status you
              do not know as a new value, not an error.
            - `terminating`: delete was asked for and the provider has not confirmed yet.
            - `terminated`: ended by delete, by `timeout_seconds`, by the idle timeout, or by
              the provider at its own lifetime limit.
            - `failed`: no provider could create it, the queue deadline expired, admission was
              refused, or the provider lost it while it ran. See `failure_reason`.
        active_only (bool | Unset):  Default: False.
        label (list[str] | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineList]
    """

    kwargs = _get_kwargs(
        status=status,
        active_only=active_only,
        label=label,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: MachineStatus | Unset = UNSET,
    active_only: bool | Unset = False,
    label: list[str] | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Error | MachineList | None:
    """List machines

     Returns the machines of the key's project, newest first, including ones that
    have ended. Pass `active_only=true` to return only non-terminal machines
    (`queued`, `creating`, `running`, `paused`, `terminating`). Filter by `status`
    and by labels. This call does not reset any machine's idle timer, so it is the
    right call for a dashboard or a poller.

    Scope: `machines`.

    Args:
        status (MachineStatus | Unset): - `queued`: accepted into the opt-in capacity queue with
            zero compute cost and zero
              spend hold until dispatch admission.
            - `creating`: accepted. Meadow is trying providers.
            - `running`: ready for exec, file, port, and SSH calls.
            - `paused`: stopped by `POST /v1/machines/{machine_id}/pause`, with its files
              kept. `POST /v1/machines/{machine_id}/resume` starts it again. Exec, file,
              port, SSH and desktop calls return 409 while it is paused. Treat a status you
              do not know as a new value, not an error.
            - `terminating`: delete was asked for and the provider has not confirmed yet.
            - `terminated`: ended by delete, by `timeout_seconds`, by the idle timeout, or by
              the provider at its own lifetime limit.
            - `failed`: no provider could create it, the queue deadline expired, admission was
              refused, or the provider lost it while it ran. See `failure_reason`.
        active_only (bool | Unset):  Default: False.
        label (list[str] | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineList
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            active_only=active_only,
            label=label,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
