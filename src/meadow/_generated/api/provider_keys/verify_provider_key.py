from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_key import ProviderKey
from ...models.provider_slug import ProviderSlug
from ...types import Response


def _get_kwargs(
    provider: ProviderSlug,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/provider-keys/{provider}/verify".format(
            provider=quote(str(provider), safe=""),
        ),
    }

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
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProviderKey]:
    """Check a stored provider credential again

     Runs the check `PUT /v1/provider-keys/{provider}` runs, on the credential of the
    provider's first key, so you need not paste it again. When the provider accepts it, `verified_at`
    is set to now and the provider key is returned. When the provider refuses it, the
    call returns 400 `provider_credentials_rejected` and the stored credential and its
    `verified_at` are left as they were. If the provider cannot be reached the call
    returns 502, and you can retry. A credential replaced while the check ran returns
    409: check again.

    For `custom` with `xai_relay_token`, Meadow checks `GET /health` without credentials.
    This leaves `verified_at` unset.

    A Bedrock key stored as `api_key` is not checked with AWS: Meadow checks only its
    `region`, sets `verified_at` and returns 200. A 200 for it does not show that
    AWS accepts the key.

    Scope: `admin`. People: `owner` and `admin`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/provider-keys/anthropic/verify" -H "Authorization: Bearer
    $MEADOW_API_KEY"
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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderKey]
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
) -> Error | ProviderKey | None:
    """Check a stored provider credential again

     Runs the check `PUT /v1/provider-keys/{provider}` runs, on the credential of the
    provider's first key, so you need not paste it again. When the provider accepts it, `verified_at`
    is set to now and the provider key is returned. When the provider refuses it, the
    call returns 400 `provider_credentials_rejected` and the stored credential and its
    `verified_at` are left as they were. If the provider cannot be reached the call
    returns 502, and you can retry. A credential replaced while the check ran returns
    409: check again.

    For `custom` with `xai_relay_token`, Meadow checks `GET /health` without credentials.
    This leaves `verified_at` unset.

    A Bedrock key stored as `api_key` is not checked with AWS: Meadow checks only its
    `region`, sets `verified_at` and returns 200. A 200 for it does not show that
    AWS accepts the key.

    Scope: `admin`. People: `owner` and `admin`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/provider-keys/anthropic/verify" -H "Authorization: Bearer
    $MEADOW_API_KEY"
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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderKey
    """

    return sync_detailed(
        provider=provider,
        client=client,
    ).parsed


async def asyncio_detailed(
    provider: ProviderSlug,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | ProviderKey]:
    """Check a stored provider credential again

     Runs the check `PUT /v1/provider-keys/{provider}` runs, on the credential of the
    provider's first key, so you need not paste it again. When the provider accepts it, `verified_at`
    is set to now and the provider key is returned. When the provider refuses it, the
    call returns 400 `provider_credentials_rejected` and the stored credential and its
    `verified_at` are left as they were. If the provider cannot be reached the call
    returns 502, and you can retry. A credential replaced while the check ran returns
    409: check again.

    For `custom` with `xai_relay_token`, Meadow checks `GET /health` without credentials.
    This leaves `verified_at` unset.

    A Bedrock key stored as `api_key` is not checked with AWS: Meadow checks only its
    `region`, sets `verified_at` and returns 200. A 200 for it does not show that
    AWS accepts the key.

    Scope: `admin`. People: `owner` and `admin`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/provider-keys/anthropic/verify" -H "Authorization: Bearer
    $MEADOW_API_KEY"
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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderKey]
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
) -> Error | ProviderKey | None:
    """Check a stored provider credential again

     Runs the check `PUT /v1/provider-keys/{provider}` runs, on the credential of the
    provider's first key, so you need not paste it again. When the provider accepts it, `verified_at`
    is set to now and the provider key is returned. When the provider refuses it, the
    call returns 400 `provider_credentials_rejected` and the stored credential and its
    `verified_at` are left as they were. If the provider cannot be reached the call
    returns 502, and you can retry. A credential replaced while the check ran returns
    409: check again.

    For `custom` with `xai_relay_token`, Meadow checks `GET /health` without credentials.
    This leaves `verified_at` unset.

    A Bedrock key stored as `api_key` is not checked with AWS: Meadow checks only its
    `region`, sets `verified_at` and returns 200. A 200 for it does not show that
    AWS accepts the key.

    Scope: `admin`. People: `owner` and `admin`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/provider-keys/anthropic/verify" -H "Authorization: Bearer
    $MEADOW_API_KEY"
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

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderKey
    """

    return (
        await asyncio_detailed(
            provider=provider,
            client=client,
        )
    ).parsed
