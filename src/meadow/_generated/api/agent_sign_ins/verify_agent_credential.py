from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agent_credential_verification import AgentCredentialVerification
from ...models.agent_credential_verify_request import AgentCredentialVerifyRequest
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: str,
    *,
    body: AgentCredentialVerifyRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/agent-credentials/{id}/verify".format(
            id=quote(str(id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentCredentialVerification | Error:
    if response.status_code == 200:
        response_200 = AgentCredentialVerification.from_dict(response.json())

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
) -> Response[AgentCredentialVerification | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AgentCredentialVerifyRequest | Unset = UNSET,
) -> Response[AgentCredentialVerification | Error]:
    """Verify one of your stored coding agent sign-ins against its provider

     Runs a non-destructive health check for one of your stored user-level coding
    agent sign-ins. No `x-meadow-project` header is required. If Meadow already
    tracks an active cooldown or review hold for that sign-in, Meadow returns
    `rate_limited` immediately without calling the provider. Otherwise Meadow probes
    the upstream provider with a short timeout and classifies the response as
    `valid`, `revoked`, `org_disabled`, `rate_limited`, or `unverified`.

    Only the owning person (or a human-created API key they created with the `admin`
    scope, never a machine-minted key) may verify it. Another person's credential id
    returns 404. Raw tokens and upstream error bodies are never returned or logged.
    Records an `agent_credential.verified` audit log entry with the credential ID
    and status. Only Claude Code uses `model`.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        id (str):
        body (AgentCredentialVerifyRequest | Unset): Optional request body for `POST /v1/agent-
            credentials/{id}/verify`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCredentialVerification | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AgentCredentialVerifyRequest | Unset = UNSET,
) -> AgentCredentialVerification | Error | None:
    """Verify one of your stored coding agent sign-ins against its provider

     Runs a non-destructive health check for one of your stored user-level coding
    agent sign-ins. No `x-meadow-project` header is required. If Meadow already
    tracks an active cooldown or review hold for that sign-in, Meadow returns
    `rate_limited` immediately without calling the provider. Otherwise Meadow probes
    the upstream provider with a short timeout and classifies the response as
    `valid`, `revoked`, `org_disabled`, `rate_limited`, or `unverified`.

    Only the owning person (or a human-created API key they created with the `admin`
    scope, never a machine-minted key) may verify it. Another person's credential id
    returns 404. Raw tokens and upstream error bodies are never returned or logged.
    Records an `agent_credential.verified` audit log entry with the credential ID
    and status. Only Claude Code uses `model`.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        id (str):
        body (AgentCredentialVerifyRequest | Unset): Optional request body for `POST /v1/agent-
            credentials/{id}/verify`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCredentialVerification | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AgentCredentialVerifyRequest | Unset = UNSET,
) -> Response[AgentCredentialVerification | Error]:
    """Verify one of your stored coding agent sign-ins against its provider

     Runs a non-destructive health check for one of your stored user-level coding
    agent sign-ins. No `x-meadow-project` header is required. If Meadow already
    tracks an active cooldown or review hold for that sign-in, Meadow returns
    `rate_limited` immediately without calling the provider. Otherwise Meadow probes
    the upstream provider with a short timeout and classifies the response as
    `valid`, `revoked`, `org_disabled`, `rate_limited`, or `unverified`.

    Only the owning person (or a human-created API key they created with the `admin`
    scope, never a machine-minted key) may verify it. Another person's credential id
    returns 404. Raw tokens and upstream error bodies are never returned or logged.
    Records an `agent_credential.verified` audit log entry with the credential ID
    and status. Only Claude Code uses `model`.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        id (str):
        body (AgentCredentialVerifyRequest | Unset): Optional request body for `POST /v1/agent-
            credentials/{id}/verify`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCredentialVerification | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AgentCredentialVerifyRequest | Unset = UNSET,
) -> AgentCredentialVerification | Error | None:
    """Verify one of your stored coding agent sign-ins against its provider

     Runs a non-destructive health check for one of your stored user-level coding
    agent sign-ins. No `x-meadow-project` header is required. If Meadow already
    tracks an active cooldown or review hold for that sign-in, Meadow returns
    `rate_limited` immediately without calling the provider. Otherwise Meadow probes
    the upstream provider with a short timeout and classifies the response as
    `valid`, `revoked`, `org_disabled`, `rate_limited`, or `unverified`.

    Only the owning person (or a human-created API key they created with the `admin`
    scope, never a machine-minted key) may verify it. Another person's credential id
    returns 404. Raw tokens and upstream error bodies are never returned or logged.
    Records an `agent_credential.verified` audit log entry with the credential ID
    and status. Only Claude Code uses `model`.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        id (str):
        body (AgentCredentialVerifyRequest | Unset): Optional request body for `POST /v1/agent-
            credentials/{id}/verify`. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCredentialVerification | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
