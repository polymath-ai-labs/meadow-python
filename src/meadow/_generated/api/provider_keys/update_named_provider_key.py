from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_key import ProviderKey
from ...models.provider_key_update import ProviderKeyUpdate
from ...models.provider_slug import ProviderSlug
from ...types import Response


def _get_kwargs(
    provider: ProviderSlug,
    name: str,
    *,
    body: ProviderKeyUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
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
    body: ProviderKeyUpdate,
) -> Response[Error | ProviderKey]:
    """ Rename, switch off, limit or move a named key

     Changes a key without its credential: its `name`, `disabled`,
    `allowed_models`, `position` or `allowed_provider_secrets`. A rename keeps the key's `id`, so
    project
    routing that names the key keeps working. A name another key of the provider
    has in the same project returns 409 `provider_key_name_taken`. The key is
    found in the project in context, as on `PUT`.

    Scope: `admin`. People: `owner` and `admin`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/provider-keys/anthropic/keys/batch" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"disabled":true}'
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
        body (ProviderKeyUpdate): A change to a named key that needs no credential. A field left
            out is left as it is.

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
    body: ProviderKeyUpdate,
) -> Error | ProviderKey | None:
    """ Rename, switch off, limit or move a named key

     Changes a key without its credential: its `name`, `disabled`,
    `allowed_models`, `position` or `allowed_provider_secrets`. A rename keeps the key's `id`, so
    project
    routing that names the key keeps working. A name another key of the provider
    has in the same project returns 409 `provider_key_name_taken`. The key is
    found in the project in context, as on `PUT`.

    Scope: `admin`. People: `owner` and `admin`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/provider-keys/anthropic/keys/batch" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"disabled":true}'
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
        body (ProviderKeyUpdate): A change to a named key that needs no credential. A field left
            out is left as it is.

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
    body: ProviderKeyUpdate,
) -> Response[Error | ProviderKey]:
    """ Rename, switch off, limit or move a named key

     Changes a key without its credential: its `name`, `disabled`,
    `allowed_models`, `position` or `allowed_provider_secrets`. A rename keeps the key's `id`, so
    project
    routing that names the key keeps working. A name another key of the provider
    has in the same project returns 409 `provider_key_name_taken`. The key is
    found in the project in context, as on `PUT`.

    Scope: `admin`. People: `owner` and `admin`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/provider-keys/anthropic/keys/batch" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"disabled":true}'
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
        body (ProviderKeyUpdate): A change to a named key that needs no credential. A field left
            out is left as it is.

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
    body: ProviderKeyUpdate,
) -> Error | ProviderKey | None:
    """ Rename, switch off, limit or move a named key

     Changes a key without its credential: its `name`, `disabled`,
    `allowed_models`, `position` or `allowed_provider_secrets`. A rename keeps the key's `id`, so
    project
    routing that names the key keeps working. A name another key of the provider
    has in the same project returns 409 `provider_key_name_taken`. The key is
    found in the project in context, as on `PUT`.

    Scope: `admin`. People: `owner` and `admin`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/provider-keys/anthropic/keys/batch" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"disabled":true}'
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
        body (ProviderKeyUpdate): A change to a named key that needs no credential. A field left
            out is left as it is.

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
