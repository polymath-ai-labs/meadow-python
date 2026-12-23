from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agent import Agent
from ...models.agent_credential import AgentCredential
from ...models.agent_credential_put import AgentCredentialPut
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    agent: Agent,
    *,
    body: AgentCredentialPut,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/agent-credentials/{agent}".format(
            agent=quote(str(agent), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> AgentCredential | Error:
    if response.status_code == 200:
        response_200 = AgentCredential.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AgentCredential | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    agent: Agent,
    *,
    client: AuthenticatedClient | Client,
    body: AgentCredentialPut,
) -> Response[AgentCredential | Error]:
    """Store or replace your default user-level sign-in for an agent

     Stores your personal sign-in under the name `default`, encrypted, in place of
    any earlier one with that name. No `x-meadow-project` header is required. Once
    stored, you can use it across every project you belong to in this account.
    Meadow never returns the secret. Machines that already started keep the copy
    they were given. Use `PUT /v1/agent-credentials/{agent}/{name}` to store under
    another name.

    For `claude-code`, run `claude setup-token` on your own machine, sign in
    with the Claude account the machines should use, and send the token it
    prints as `credential`. Meadow checks that it starts with `sk-ant-oat` and
    has the shape of such a token. It does not call Anthropic to check it.

    For `antigravity`, sign in on your own machine with file-based token storage
    in a fresh home directory, so the login Meadow holds does not touch your
    system keyring:

    ```bash
    mkdir -p "$HOME/.agy-meadow" && HOME="$HOME/.agy-meadow" AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1 agy
    ```

    Complete the sign-in, then send the content of
    `$HOME/.agy-meadow/.gemini/antigravity-cli/antigravity-oauth-token` as
    `credential`. Meadow checks that the file is JSON with a `token.refresh_token`
    and does not call Google to check it. Each person can store at most one
    `antigravity` sign-in per account.

    For `codex`, sign in on your own machine with a fresh Codex home, so the login
    Meadow holds is separate from the one on your laptop:

    ```bash
    CODEX_HOME="$HOME/.codex-meadow" codex login
    ```

    Choose Sign in with ChatGPT, then send the content of
    `$HOME/.codex-meadow/auth.json` as `credential`. If Codex keeps your login in the
    system keyring, no `auth.json` is written: set
    `cli_auth_credentials_store = "file"` in that home's `config.toml` and sign in
    again. Meadow checks that the file is JSON with a ChatGPT refresh token. It does
    not call OpenAI to check it.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).
        body (AgentCredentialPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCredential | Error]
    """

    kwargs = _get_kwargs(
        agent=agent,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    agent: Agent,
    *,
    client: AuthenticatedClient | Client,
    body: AgentCredentialPut,
) -> AgentCredential | Error | None:
    """Store or replace your default user-level sign-in for an agent

     Stores your personal sign-in under the name `default`, encrypted, in place of
    any earlier one with that name. No `x-meadow-project` header is required. Once
    stored, you can use it across every project you belong to in this account.
    Meadow never returns the secret. Machines that already started keep the copy
    they were given. Use `PUT /v1/agent-credentials/{agent}/{name}` to store under
    another name.

    For `claude-code`, run `claude setup-token` on your own machine, sign in
    with the Claude account the machines should use, and send the token it
    prints as `credential`. Meadow checks that it starts with `sk-ant-oat` and
    has the shape of such a token. It does not call Anthropic to check it.

    For `antigravity`, sign in on your own machine with file-based token storage
    in a fresh home directory, so the login Meadow holds does not touch your
    system keyring:

    ```bash
    mkdir -p "$HOME/.agy-meadow" && HOME="$HOME/.agy-meadow" AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1 agy
    ```

    Complete the sign-in, then send the content of
    `$HOME/.agy-meadow/.gemini/antigravity-cli/antigravity-oauth-token` as
    `credential`. Meadow checks that the file is JSON with a `token.refresh_token`
    and does not call Google to check it. Each person can store at most one
    `antigravity` sign-in per account.

    For `codex`, sign in on your own machine with a fresh Codex home, so the login
    Meadow holds is separate from the one on your laptop:

    ```bash
    CODEX_HOME="$HOME/.codex-meadow" codex login
    ```

    Choose Sign in with ChatGPT, then send the content of
    `$HOME/.codex-meadow/auth.json` as `credential`. If Codex keeps your login in the
    system keyring, no `auth.json` is written: set
    `cli_auth_credentials_store = "file"` in that home's `config.toml` and sign in
    again. Meadow checks that the file is JSON with a ChatGPT refresh token. It does
    not call OpenAI to check it.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).
        body (AgentCredentialPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCredential | Error
    """

    return sync_detailed(
        agent=agent,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    agent: Agent,
    *,
    client: AuthenticatedClient | Client,
    body: AgentCredentialPut,
) -> Response[AgentCredential | Error]:
    """Store or replace your default user-level sign-in for an agent

     Stores your personal sign-in under the name `default`, encrypted, in place of
    any earlier one with that name. No `x-meadow-project` header is required. Once
    stored, you can use it across every project you belong to in this account.
    Meadow never returns the secret. Machines that already started keep the copy
    they were given. Use `PUT /v1/agent-credentials/{agent}/{name}` to store under
    another name.

    For `claude-code`, run `claude setup-token` on your own machine, sign in
    with the Claude account the machines should use, and send the token it
    prints as `credential`. Meadow checks that it starts with `sk-ant-oat` and
    has the shape of such a token. It does not call Anthropic to check it.

    For `antigravity`, sign in on your own machine with file-based token storage
    in a fresh home directory, so the login Meadow holds does not touch your
    system keyring:

    ```bash
    mkdir -p "$HOME/.agy-meadow" && HOME="$HOME/.agy-meadow" AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1 agy
    ```

    Complete the sign-in, then send the content of
    `$HOME/.agy-meadow/.gemini/antigravity-cli/antigravity-oauth-token` as
    `credential`. Meadow checks that the file is JSON with a `token.refresh_token`
    and does not call Google to check it. Each person can store at most one
    `antigravity` sign-in per account.

    For `codex`, sign in on your own machine with a fresh Codex home, so the login
    Meadow holds is separate from the one on your laptop:

    ```bash
    CODEX_HOME="$HOME/.codex-meadow" codex login
    ```

    Choose Sign in with ChatGPT, then send the content of
    `$HOME/.codex-meadow/auth.json` as `credential`. If Codex keeps your login in the
    system keyring, no `auth.json` is written: set
    `cli_auth_credentials_store = "file"` in that home's `config.toml` and sign in
    again. Meadow checks that the file is JSON with a ChatGPT refresh token. It does
    not call OpenAI to check it.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).
        body (AgentCredentialPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentCredential | Error]
    """

    kwargs = _get_kwargs(
        agent=agent,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    agent: Agent,
    *,
    client: AuthenticatedClient | Client,
    body: AgentCredentialPut,
) -> AgentCredential | Error | None:
    """Store or replace your default user-level sign-in for an agent

     Stores your personal sign-in under the name `default`, encrypted, in place of
    any earlier one with that name. No `x-meadow-project` header is required. Once
    stored, you can use it across every project you belong to in this account.
    Meadow never returns the secret. Machines that already started keep the copy
    they were given. Use `PUT /v1/agent-credentials/{agent}/{name}` to store under
    another name.

    For `claude-code`, run `claude setup-token` on your own machine, sign in
    with the Claude account the machines should use, and send the token it
    prints as `credential`. Meadow checks that it starts with `sk-ant-oat` and
    has the shape of such a token. It does not call Anthropic to check it.

    For `antigravity`, sign in on your own machine with file-based token storage
    in a fresh home directory, so the login Meadow holds does not touch your
    system keyring:

    ```bash
    mkdir -p "$HOME/.agy-meadow" && HOME="$HOME/.agy-meadow" AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1 agy
    ```

    Complete the sign-in, then send the content of
    `$HOME/.agy-meadow/.gemini/antigravity-cli/antigravity-oauth-token` as
    `credential`. Meadow checks that the file is JSON with a `token.refresh_token`
    and does not call Google to check it. Each person can store at most one
    `antigravity` sign-in per account.

    For `codex`, sign in on your own machine with a fresh Codex home, so the login
    Meadow holds is separate from the one on your laptop:

    ```bash
    CODEX_HOME="$HOME/.codex-meadow" codex login
    ```

    Choose Sign in with ChatGPT, then send the content of
    `$HOME/.codex-meadow/auth.json` as `credential`. If Codex keeps your login in the
    system keyring, no `auth.json` is written: set
    `cli_auth_credentials_store = "file"` in that home's `config.toml` and sign in
    again. Meadow checks that the file is JSON with a ChatGPT refresh token. It does
    not call OpenAI to check it.

    Scope: `admin` (for API keys), or a signed-in account member, admin or owner.

    Args:
        agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the
            OpenAI Codex CLI. `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's
            Antigravity CLI (`agy`).
        body (AgentCredentialPut): Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentCredential | Error
    """

    return (
        await asyncio_detailed(
            agent=agent,
            client=client,
            body=body,
        )
    ).parsed
