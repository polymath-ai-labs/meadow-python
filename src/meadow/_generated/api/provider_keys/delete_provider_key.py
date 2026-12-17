from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_slug import ProviderSlug
from ...types import Response


def _get_kwargs(
    provider: ProviderSlug,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v1/provider-keys/{provider}".format(
            provider=quote(str(provider), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | Error:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider: ProviderSlug,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete a provider credential

     Removes the provider's first key (the key at position 1). The provider's other
    keys stay and move up. Model calls and new machines stop using that key at
    once.

    A `daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`, `munito`,
    `blacksmith`, `hyperbrowser`, `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`,
    `starsling`, `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda` or `beam` key that
    still has machines starting, running or
    stopping on it is not deleted: the call returns 409 `provider_key_in_use`, and
    the message says how many. Disable the key instead (`PATCH
    /v1/provider-keys/{provider}/keys/{name}` with `{"disabled": true}`): no new
    machine starts on it and the running ones stay reachable. Delete it once they
    have ended. A key that holds a volume that is not deleted also returns 409
    `provider_key_in_use`: delete the volumes first. Images built with the key do
    not block the delete, and stop working once the key is deleted.

    Returns 404 when no credential is stored for the provider.

    Scope: `admin`.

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        provider=provider,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider: ProviderSlug,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete a provider credential

     Removes the provider's first key (the key at position 1). The provider's other
    keys stay and move up. Model calls and new machines stop using that key at
    once.

    A `daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`, `munito`,
    `blacksmith`, `hyperbrowser`, `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`,
    `starsling`, `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda` or `beam` key that
    still has machines starting, running or
    stopping on it is not deleted: the call returns 409 `provider_key_in_use`, and
    the message says how many. Disable the key instead (`PATCH
    /v1/provider-keys/{provider}/keys/{name}` with `{"disabled": true}`): no new
    machine starts on it and the running ones stay reachable. Delete it once they
    have ended. A key that holds a volume that is not deleted also returns 409
    `provider_key_in_use`: delete the volumes first. Images built with the key do
    not block the delete, and stop working once the key is deleted.

    Returns 404 when no credential is stored for the provider.

    Scope: `admin`.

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        provider=provider,
        client=client,
    ).parsed


async def asyncio_detailed(
    provider: ProviderSlug,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | Error]:
    """Delete a provider credential

     Removes the provider's first key (the key at position 1). The provider's other
    keys stay and move up. Model calls and new machines stop using that key at
    once.

    A `daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`, `munito`,
    `blacksmith`, `hyperbrowser`, `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`,
    `starsling`, `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda` or `beam` key that
    still has machines starting, running or
    stopping on it is not deleted: the call returns 409 `provider_key_in_use`, and
    the message says how many. Disable the key instead (`PATCH
    /v1/provider-keys/{provider}/keys/{name}` with `{"disabled": true}`): no new
    machine starts on it and the running ones stay reachable. Delete it once they
    have ended. A key that holds a volume that is not deleted also returns 409
    `provider_key_in_use`: delete the volumes first. Images built with the key do
    not block the delete, and stop working once the key is deleted.

    Returns 404 when no credential is stored for the provider.

    Scope: `admin`.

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
    """

    kwargs = _get_kwargs(
        provider=provider,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider: ProviderSlug,
    *,
    client: AuthenticatedClient | Client,
) -> Any | Error | None:
    """Delete a provider credential

     Removes the provider's first key (the key at position 1). The provider's other
    keys stay and move up. Model calls and new machines stop using that key at
    once.

    A `daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`, `munito`,
    `blacksmith`, `hyperbrowser`, `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`,
    `starsling`, `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda` or `beam` key that
    still has machines starting, running or
    stopping on it is not deleted: the call returns 409 `provider_key_in_use`, and
    the message says how many. Disable the key instead (`PATCH
    /v1/provider-keys/{provider}/keys/{name}` with `{"disabled": true}`): no new
    machine starts on it and the running ones stay reachable. Delete it once they
    have ended. A key that holds a volume that is not deleted also returns 409
    `provider_key_in_use`: delete the volumes first. Images built with the key do
    not block the delete, and stop working once the key is deleted.

    Returns 404 when no credential is stored for the provider.

    Scope: `admin`.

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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            provider=provider,
            client=client,
        )
    ).parsed
