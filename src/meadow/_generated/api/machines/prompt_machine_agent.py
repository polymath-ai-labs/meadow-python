from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine_prompt_request import MachinePromptRequest
from ...models.machine_prompt_response import MachinePromptResponse
from ...types import Response


def _get_kwargs(
    machine_id: str,
    *,
    body: MachinePromptRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/prompt".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | MachinePromptResponse:
    if response.status_code == 202:
        response_202 = MachinePromptResponse.from_dict(response.json())

        return response_202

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | MachinePromptResponse]:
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
    body: MachinePromptRequest,
) -> Response[Error | MachinePromptResponse]:
    """Start or continue a coding agent conversation turn on a machine

     Dispatches a prompt to `meadow-agentd` inside the running machine, starting
    a new parallel conversation (`new: true`) or continuing an existing one
    (`conversation_id`). When the machine has a finite lifetime, Meadow may
    extend it by one step within spend limits and TTL caps while the turn runs.
    Prompt text is never logged or persisted in control-plane tables.

    Preview: off by default, behind the `sandbox-agent-conversations` feature flag
    (returns 403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachinePromptRequest): Request body for `POST /v1/machines/{machine_id}/prompt`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachinePromptResponse]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachinePromptRequest,
) -> Error | MachinePromptResponse | None:
    """Start or continue a coding agent conversation turn on a machine

     Dispatches a prompt to `meadow-agentd` inside the running machine, starting
    a new parallel conversation (`new: true`) or continuing an existing one
    (`conversation_id`). When the machine has a finite lifetime, Meadow may
    extend it by one step within spend limits and TTL caps while the turn runs.
    Prompt text is never logged or persisted in control-plane tables.

    Preview: off by default, behind the `sandbox-agent-conversations` feature flag
    (returns 403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachinePromptRequest): Request body for `POST /v1/machines/{machine_id}/prompt`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachinePromptResponse
    """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachinePromptRequest,
) -> Response[Error | MachinePromptResponse]:
    """Start or continue a coding agent conversation turn on a machine

     Dispatches a prompt to `meadow-agentd` inside the running machine, starting
    a new parallel conversation (`new: true`) or continuing an existing one
    (`conversation_id`). When the machine has a finite lifetime, Meadow may
    extend it by one step within spend limits and TTL caps while the turn runs.
    Prompt text is never logged or persisted in control-plane tables.

    Preview: off by default, behind the `sandbox-agent-conversations` feature flag
    (returns 403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachinePromptRequest): Request body for `POST /v1/machines/{machine_id}/prompt`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | MachinePromptResponse]
    """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachinePromptRequest,
) -> Error | MachinePromptResponse | None:
    """Start or continue a coding agent conversation turn on a machine

     Dispatches a prompt to `meadow-agentd` inside the running machine, starting
    a new parallel conversation (`new: true`) or continuing an existing one
    (`conversation_id`). When the machine has a finite lifetime, Meadow may
    extend it by one step within spend limits and TTL caps while the turn runs.
    Prompt text is never logged or persisted in control-plane tables.

    Preview: off by default, behind the `sandbox-agent-conversations` feature flag
    (returns 403 `feature_disabled` while off).

    Scope: `machines`.

    Args:
        machine_id (str):
        body (MachinePromptRequest): Request body for `POST /v1/machines/{machine_id}/prompt`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | MachinePromptResponse
    """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            body=body,
        )
    ).parsed
