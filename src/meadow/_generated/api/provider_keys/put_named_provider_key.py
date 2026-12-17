from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.named_provider_key_write import NamedProviderKeyWrite
from ...models.provider_key import ProviderKey
from ...models.provider_slug import ProviderSlug
from ...types import Response


def _get_kwargs(
    provider: ProviderSlug,
    name: str,
    *,
    body: NamedProviderKeyWrite,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/provider-keys/{provider}/keys/{name}".format(
            provider=quote(str(provider), safe=""),
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ProviderKey:
    if response.status_code == 200:
        response_200 = ProviderKey.from_dict(response.json())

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

    if response.status_code == 502:
        response_502 = Error.from_dict(response.json())

        return response_502

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ProviderKey]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider: ProviderSlug,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: NamedProviderKeyWrite,
) -> Response[Error | ProviderKey]:
    """ Store or replace a named key of a provider

     Stores a credential under a key name in the project in context: the calling API
    key's project, or the project in `x-meadow-project` for a signed-in person. When
    that project has no key of the provider by that name, it is a new key, last in the
    order unless `position` says otherwise. Otherwise it replaces that key's
    credential and the settings the body sends. Meadow checks the credential with the
    provider first, as `PUT /v1/provider-keys/{provider}` does.

    A project holds up to 10 keys of each provider, machine providers included:
    an 11th returns 400 `provider_key_limit_reached`. Names are unique among a
    provider's keys in one project. A machine or image keeps the key that made it
    for its whole life (see `MachineRouting`).

    A signed-in person must send `x-meadow-project` on every provider key route
    but `GET /v1/provider-keys`: without it these routes return 400
    `parameter_missing` for `x-meadow-project`.

    Scope: `admin`. People: `owner` and `admin`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/provider-keys/anthropic/keys/batch" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"credentials":{"api_key":"'"$ANTHROPIC_BATCH_KEY"'"},"allowed_models":["claude-
    haiku-4-5-20251001"]}'
    ```

    Args:
        provider (ProviderSlug): The name of a provider. Model providers and machine providers
            share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`, `wafer`, `modalmodelapis`, `custom`,
            `fal`, `mistral`, `munito`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`,
            `arcee`, `truefoundry`, `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`,
            `morph`, `sail`, `openrelay`. Machine providers: `daytona`, `modal`, `e2b`, `blaxel`,
            `vercel`, `instabox`, `boat`, `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`,
            `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`, `starsling`,
            `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda`, `beam`.
        name (str):
        body (NamedProviderKeyWrite): A credential to store under a key name, with its settings.
            The fields are
            those of `ProviderKeyWrite`, plus the settings below. On a replace, a setting
            left out keeps its value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderKey]
     """

    kwargs = _get_kwargs(
        provider=provider,
        name=name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider: ProviderSlug,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: NamedProviderKeyWrite,
) -> Error | ProviderKey | None:
    """ Store or replace a named key of a provider

     Stores a credential under a key name in the project in context: the calling API
    key's project, or the project in `x-meadow-project` for a signed-in person. When
    that project has no key of the provider by that name, it is a new key, last in the
    order unless `position` says otherwise. Otherwise it replaces that key's
    credential and the settings the body sends. Meadow checks the credential with the
    provider first, as `PUT /v1/provider-keys/{provider}` does.

    A project holds up to 10 keys of each provider, machine providers included:
    an 11th returns 400 `provider_key_limit_reached`. Names are unique among a
    provider's keys in one project. A machine or image keeps the key that made it
    for its whole life (see `MachineRouting`).

    A signed-in person must send `x-meadow-project` on every provider key route
    but `GET /v1/provider-keys`: without it these routes return 400
    `parameter_missing` for `x-meadow-project`.

    Scope: `admin`. People: `owner` and `admin`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/provider-keys/anthropic/keys/batch" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"credentials":{"api_key":"'"$ANTHROPIC_BATCH_KEY"'"},"allowed_models":["claude-
    haiku-4-5-20251001"]}'
    ```

    Args:
        provider (ProviderSlug): The name of a provider. Model providers and machine providers
            share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`, `wafer`, `modalmodelapis`, `custom`,
            `fal`, `mistral`, `munito`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`,
            `arcee`, `truefoundry`, `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`,
            `morph`, `sail`, `openrelay`. Machine providers: `daytona`, `modal`, `e2b`, `blaxel`,
            `vercel`, `instabox`, `boat`, `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`,
            `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`, `starsling`,
            `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda`, `beam`.
        name (str):
        body (NamedProviderKeyWrite): A credential to store under a key name, with its settings.
            The fields are
            those of `ProviderKeyWrite`, plus the settings below. On a replace, a setting
            left out keeps its value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderKey
     """

    return sync_detailed(
        provider=provider,
        name=name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    provider: ProviderSlug,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: NamedProviderKeyWrite,
) -> Response[Error | ProviderKey]:
    """ Store or replace a named key of a provider

     Stores a credential under a key name in the project in context: the calling API
    key's project, or the project in `x-meadow-project` for a signed-in person. When
    that project has no key of the provider by that name, it is a new key, last in the
    order unless `position` says otherwise. Otherwise it replaces that key's
    credential and the settings the body sends. Meadow checks the credential with the
    provider first, as `PUT /v1/provider-keys/{provider}` does.

    A project holds up to 10 keys of each provider, machine providers included:
    an 11th returns 400 `provider_key_limit_reached`. Names are unique among a
    provider's keys in one project. A machine or image keeps the key that made it
    for its whole life (see `MachineRouting`).

    A signed-in person must send `x-meadow-project` on every provider key route
    but `GET /v1/provider-keys`: without it these routes return 400
    `parameter_missing` for `x-meadow-project`.

    Scope: `admin`. People: `owner` and `admin`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/provider-keys/anthropic/keys/batch" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"credentials":{"api_key":"'"$ANTHROPIC_BATCH_KEY"'"},"allowed_models":["claude-
    haiku-4-5-20251001"]}'
    ```

    Args:
        provider (ProviderSlug): The name of a provider. Model providers and machine providers
            share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`, `wafer`, `modalmodelapis`, `custom`,
            `fal`, `mistral`, `munito`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`,
            `arcee`, `truefoundry`, `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`,
            `morph`, `sail`, `openrelay`. Machine providers: `daytona`, `modal`, `e2b`, `blaxel`,
            `vercel`, `instabox`, `boat`, `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`,
            `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`, `starsling`,
            `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda`, `beam`.
        name (str):
        body (NamedProviderKeyWrite): A credential to store under a key name, with its settings.
            The fields are
            those of `ProviderKeyWrite`, plus the settings below. On a replace, a setting
            left out keeps its value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderKey]
     """

    kwargs = _get_kwargs(
        provider=provider,
        name=name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider: ProviderSlug,
    name: str,
    *,
    client: AuthenticatedClient | Client,
    body: NamedProviderKeyWrite,
) -> Error | ProviderKey | None:
    """ Store or replace a named key of a provider

     Stores a credential under a key name in the project in context: the calling API
    key's project, or the project in `x-meadow-project` for a signed-in person. When
    that project has no key of the provider by that name, it is a new key, last in the
    order unless `position` says otherwise. Otherwise it replaces that key's
    credential and the settings the body sends. Meadow checks the credential with the
    provider first, as `PUT /v1/provider-keys/{provider}` does.

    A project holds up to 10 keys of each provider, machine providers included:
    an 11th returns 400 `provider_key_limit_reached`. Names are unique among a
    provider's keys in one project. A machine or image keeps the key that made it
    for its whole life (see `MachineRouting`).

    A signed-in person must send `x-meadow-project` on every provider key route
    but `GET /v1/provider-keys`: without it these routes return 400
    `parameter_missing` for `x-meadow-project`.

    Scope: `admin`. People: `owner` and `admin`.

    ```bash
    curl -sS -X PUT "$MEADOW_BASE_URL/v1/provider-keys/anthropic/keys/batch" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"credentials":{"api_key":"'"$ANTHROPIC_BATCH_KEY"'"},"allowed_models":["claude-
    haiku-4-5-20251001"]}'
    ```

    Args:
        provider (ProviderSlug): The name of a provider. Model providers and machine providers
            share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`, `wafer`, `modalmodelapis`, `custom`,
            `fal`, `mistral`, `munito`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`,
            `arcee`, `truefoundry`, `experientiallabs`, `dotwave`, `morse`, `tinfoil`, `replicate`,
            `morph`, `sail`, `openrelay`. Machine providers: `daytona`, `modal`, `e2b`, `blaxel`,
            `vercel`, `instabox`, `boat`, `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`,
            `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`, `starsling`,
            `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda`, `beam`.
        name (str):
        body (NamedProviderKeyWrite): A credential to store under a key name, with its settings.
            The fields are
            those of `ProviderKeyWrite`, plus the settings below. On a replace, a setting
            left out keeps its value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderKey
     """

    return (
        await asyncio_detailed(
            provider=provider,
            name=name,
            client=client,
            body=body,
        )
    ).parsed
