from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_conversation_list import MachineConversationList
from ...types import Response


def _get_kwargs(
    machine_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/machines/{machine_id}/conversations".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MachineConversationList:
    if response.status_code == 200:
        response_200 = MachineConversationList.from_dict(response.json())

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
) -> Response[Error | MachineConversationList]:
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
) -> Response[Error | MachineConversationList]:
    """List parallel agent conversations on a machine

     Lists all coding agent conversation threads recorded on the machine,
    newest first, with non-secret metadata (`id`, `title`, `harness`, `model`,
    `status`, `active_turn_id`, `last_event_seq`).

    Preview: off by default, behind the `sandbox-agent-conversations` feature flag
    (returns 403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineConversationList]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | MachineConversationList | None:
    """List parallel agent conversations on a machine

     Lists all coding agent conversation threads recorded on the machine,
    newest first, with non-secret metadata (`id`, `title`, `harness`, `model`,
    `status`, `active_turn_id`, `last_event_seq`).

    Preview: off by default, behind the `sandbox-agent-conversations` feature flag
    (returns 403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineConversationList
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | MachineConversationList]:
    """List parallel agent conversations on a machine

     Lists all coding agent conversation threads recorded on the machine,
    newest first, with non-secret metadata (`id`, `title`, `harness`, `model`,
    `status`, `active_turn_id`, `last_event_seq`).

    Preview: off by default, behind the `sandbox-agent-conversations` feature flag
    (returns 403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachineConversationList]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Error | MachineConversationList | None:
    """List parallel agent conversations on a machine

     Lists all coding agent conversation threads recorded on the machine,
    newest first, with non-secret metadata (`id`, `title`, `harness`, `model`,
    `status`, `active_turn_id`, `last_event_seq`).

    Preview: off by default, behind the `sandbox-agent-conversations` feature flag
    (returns 403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachineConversationList
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
        )
    ).parsed
