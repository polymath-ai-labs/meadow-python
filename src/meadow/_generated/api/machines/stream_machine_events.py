from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    machine_id: str,
    *,
    convo: str | Unset = UNSET,
    after_seq: int | Unset = 0,
    follow: bool | Unset = False,
    last_event_id: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(last_event_id, Unset):
        headers["Last-Event-ID"] = last_event_id

    params: dict[str, Any] = {}

    params["convo"] = convo

    params["after_seq"] = after_seq

    params["follow"] = follow

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/machines/{machine_id}/events".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | str:
    if response.status_code == 200:
        response_200 = response.text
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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | str]:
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
    convo: str | Unset = UNSET,
    after_seq: int | Unset = 0,
    follow: bool | Unset = False,
    last_event_id: str | Unset = UNSET,
) -> Response[Error | str]:
    """Stream machine lifecycle status or coding agent events (SSE)

     Streams Server-Sent Events (`text/event-stream`) for an authorized machine.

    By default (when `convo`, `after_seq`, and `follow` are omitted), this route
    streams machine lifecycle transitions (`queued`, `creating`, `running`, `paused`,
    `terminating`, `terminated`, `failed`) as `event: status` frames carrying a
    `MachineStatusSnapshot` payload. The stream emits the current stored snapshot
    immediately unless `Last-Event-ID` already matches it, emits periodic comment
    keepalives (`: keepalive`), does not update `last_activity_at`, and closes
    cleanly after emitting a terminal status (`terminated` or `failed`) or reaching
    the bounded stream lifetime.

    When `convo`, `after_seq`, or `follow` is passed, this route streams normalized
    coding agent conversation events (`turn_started`, `assistant_delta`, `tool_call`,
    `tool_result`, `steer_queued`, `steer_applied`, `turn_completed`,
    `turn_interrupted`, `error`, `ttl_extended`) from `meadow-agentd` behind the
    `sandbox-agent-conversations` feature flag (API key only). Prompt text and
    secrets are never logged by the control plane.

    Scope: `machines`.

    Args:
        machine_id (str):
        convo (str | Unset):
        after_seq (int | Unset):  Default: 0.
        follow (bool | Unset):  Default: False.
        last_event_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        convo=convo,
        after_seq=after_seq,
        follow=follow,
        last_event_id=last_event_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    convo: str | Unset = UNSET,
    after_seq: int | Unset = 0,
    follow: bool | Unset = False,
    last_event_id: str | Unset = UNSET,
) -> Error | str | None:
    """Stream machine lifecycle status or coding agent events (SSE)

     Streams Server-Sent Events (`text/event-stream`) for an authorized machine.

    By default (when `convo`, `after_seq`, and `follow` are omitted), this route
    streams machine lifecycle transitions (`queued`, `creating`, `running`, `paused`,
    `terminating`, `terminated`, `failed`) as `event: status` frames carrying a
    `MachineStatusSnapshot` payload. The stream emits the current stored snapshot
    immediately unless `Last-Event-ID` already matches it, emits periodic comment
    keepalives (`: keepalive`), does not update `last_activity_at`, and closes
    cleanly after emitting a terminal status (`terminated` or `failed`) or reaching
    the bounded stream lifetime.

    When `convo`, `after_seq`, or `follow` is passed, this route streams normalized
    coding agent conversation events (`turn_started`, `assistant_delta`, `tool_call`,
    `tool_result`, `steer_queued`, `steer_applied`, `turn_completed`,
    `turn_interrupted`, `error`, `ttl_extended`) from `meadow-agentd` behind the
    `sandbox-agent-conversations` feature flag (API key only). Prompt text and
    secrets are never logged by the control plane.

    Scope: `machines`.

    Args:
        machine_id (str):
        convo (str | Unset):
        after_seq (int | Unset):  Default: 0.
        follow (bool | Unset):  Default: False.
        last_event_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        convo=convo,
        after_seq=after_seq,
        follow=follow,
        last_event_id=last_event_id,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    convo: str | Unset = UNSET,
    after_seq: int | Unset = 0,
    follow: bool | Unset = False,
    last_event_id: str | Unset = UNSET,
) -> Response[Error | str]:
    """Stream machine lifecycle status or coding agent events (SSE)

     Streams Server-Sent Events (`text/event-stream`) for an authorized machine.

    By default (when `convo`, `after_seq`, and `follow` are omitted), this route
    streams machine lifecycle transitions (`queued`, `creating`, `running`, `paused`,
    `terminating`, `terminated`, `failed`) as `event: status` frames carrying a
    `MachineStatusSnapshot` payload. The stream emits the current stored snapshot
    immediately unless `Last-Event-ID` already matches it, emits periodic comment
    keepalives (`: keepalive`), does not update `last_activity_at`, and closes
    cleanly after emitting a terminal status (`terminated` or `failed`) or reaching
    the bounded stream lifetime.

    When `convo`, `after_seq`, or `follow` is passed, this route streams normalized
    coding agent conversation events (`turn_started`, `assistant_delta`, `tool_call`,
    `tool_result`, `steer_queued`, `steer_applied`, `turn_completed`,
    `turn_interrupted`, `error`, `ttl_extended`) from `meadow-agentd` behind the
    `sandbox-agent-conversations` feature flag (API key only). Prompt text and
    secrets are never logged by the control plane.

    Scope: `machines`.

    Args:
        machine_id (str):
        convo (str | Unset):
        after_seq (int | Unset):  Default: 0.
        follow (bool | Unset):  Default: False.
        last_event_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | str]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        convo=convo,
        after_seq=after_seq,
        follow=follow,
        last_event_id=last_event_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    convo: str | Unset = UNSET,
    after_seq: int | Unset = 0,
    follow: bool | Unset = False,
    last_event_id: str | Unset = UNSET,
) -> Error | str | None:
    """Stream machine lifecycle status or coding agent events (SSE)

     Streams Server-Sent Events (`text/event-stream`) for an authorized machine.

    By default (when `convo`, `after_seq`, and `follow` are omitted), this route
    streams machine lifecycle transitions (`queued`, `creating`, `running`, `paused`,
    `terminating`, `terminated`, `failed`) as `event: status` frames carrying a
    `MachineStatusSnapshot` payload. The stream emits the current stored snapshot
    immediately unless `Last-Event-ID` already matches it, emits periodic comment
    keepalives (`: keepalive`), does not update `last_activity_at`, and closes
    cleanly after emitting a terminal status (`terminated` or `failed`) or reaching
    the bounded stream lifetime.

    When `convo`, `after_seq`, or `follow` is passed, this route streams normalized
    coding agent conversation events (`turn_started`, `assistant_delta`, `tool_call`,
    `tool_result`, `steer_queued`, `steer_applied`, `turn_completed`,
    `turn_interrupted`, `error`, `ttl_extended`) from `meadow-agentd` behind the
    `sandbox-agent-conversations` feature flag (API key only). Prompt text and
    secrets are never logged by the control plane.

    Scope: `machines`.

    Args:
        machine_id (str):
        convo (str | Unset):
        after_seq (int | Unset):  Default: 0.
        follow (bool | Unset):  Default: False.
        last_event_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | str
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            convo=convo,
            after_seq=after_seq,
            follow=follow,
            last_event_id=last_event_id,
        )
    ).parsed
