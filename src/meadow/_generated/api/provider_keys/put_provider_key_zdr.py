from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_key import ProviderKey
from ...models.provider_key_zdr_attestation_write import ProviderKeyZDRAttestationWrite
from ...models.provider_slug import ProviderSlug
from ...types import Response


def _get_kwargs(
    provider: ProviderSlug,
    name: str,
    *,
    body: ProviderKeyZDRAttestationWrite,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/provider-keys/{provider}/keys/{name}/zdr".format(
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
    body: ProviderKeyZDRAttestationWrite,
) -> Response[Error | ProviderKey]:
    """Attest a key's zero data retention

     Stores your statement that the provider account this key belongs to keeps
    no request or response content for the calls in `covers`. It
    replaces any earlier attestation of the key. Meadow keeps no request or
    response content either way; the provider's retention is set by your own
    account with that provider. A key with an attestation may serve a zero data
    retention (ZDR) call inside `covers`.

    `terms_version` must be the current version of the attestation sentence,
    `2026-12-04`, or the call returns 400 `zdr_terms_outdated` naming it. The
    sentence depends on `basis`, and OpenRouter has its own:

    - `contract`: "I confirm that the provider account this key belongs to has a
      contract with the provider that gives zero data retention for the calls
      this attestation covers, and that I may make this statement for that
      account."
    - `account_setting`: "I confirm that zero data retention is turned on in the
      settings of the provider account this key belongs to, for the calls this
      attestation covers, and that I will remove this attestation before it is
      turned off."
    - `provider_terms`: "I confirm that the provider's own published terms say
      it keeps no request or response content for the calls this attestation
      covers, and that the provider account this key belongs to has not opted in
      to any storage or logging those terms describe."
    - OpenRouter: "I confirm that the OpenRouter account this key belongs to is
      set to ZDR only, that Input & Output Logging is off, and that Broadcast is
      off, and that I will remove this attestation before any of them changes."

    Each sentence ends: "I understand that Meadow relies on this statement, that
    Meadow keeps no request or response content, and that the provider's
    retention is set by my own account with that provider."

    Refused with 400 `zdr_attestation_refused`: a `deepseek` or `luma` key; a `google`
    (Gemini API) or `openlake` key with a basis other than `contract`; an `openrouter` key with
    a basis other than `account_setting`; a `fal` or `experientiallabs` key with a basis
    other than `account_setting` or `contract`; a machine provider's key; `covers`
    with only `covered_models`.

    Where the stored credential can read the setting, Meadow checks it now and
    about once a day: xAI's `x-zero-data-retention` header on the model list,
    Bedrock's account data retention mode and model invocation logging (access
    keys with `bedrock:GetAccountDataRetention` and
    `bedrock:GetModelInvocationLoggingConfiguration`), and Vertex AI's cache
    config. A setting that contradicts the attestation marks it `contradicted`
    and emails the account's owners and admins. Meadow cannot read the settings
    of OpenAI, Anthropic, Azure, Google or OpenRouter with the stored key, so
    their keys never show `verified`.

    Behind the feature flag `zero-data-retention`; 403 `feature_disabled` while it
    is off. Scope: `admin`. People: `owner`.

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
        body (ProviderKeyZDRAttestationWrite): A zero data retention attestation for one provider
            key.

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
    body: ProviderKeyZDRAttestationWrite,
) -> Error | ProviderKey | None:
    """Attest a key's zero data retention

     Stores your statement that the provider account this key belongs to keeps
    no request or response content for the calls in `covers`. It
    replaces any earlier attestation of the key. Meadow keeps no request or
    response content either way; the provider's retention is set by your own
    account with that provider. A key with an attestation may serve a zero data
    retention (ZDR) call inside `covers`.

    `terms_version` must be the current version of the attestation sentence,
    `2026-12-04`, or the call returns 400 `zdr_terms_outdated` naming it. The
    sentence depends on `basis`, and OpenRouter has its own:

    - `contract`: "I confirm that the provider account this key belongs to has a
      contract with the provider that gives zero data retention for the calls
      this attestation covers, and that I may make this statement for that
      account."
    - `account_setting`: "I confirm that zero data retention is turned on in the
      settings of the provider account this key belongs to, for the calls this
      attestation covers, and that I will remove this attestation before it is
      turned off."
    - `provider_terms`: "I confirm that the provider's own published terms say
      it keeps no request or response content for the calls this attestation
      covers, and that the provider account this key belongs to has not opted in
      to any storage or logging those terms describe."
    - OpenRouter: "I confirm that the OpenRouter account this key belongs to is
      set to ZDR only, that Input & Output Logging is off, and that Broadcast is
      off, and that I will remove this attestation before any of them changes."

    Each sentence ends: "I understand that Meadow relies on this statement, that
    Meadow keeps no request or response content, and that the provider's
    retention is set by my own account with that provider."

    Refused with 400 `zdr_attestation_refused`: a `deepseek` or `luma` key; a `google`
    (Gemini API) or `openlake` key with a basis other than `contract`; an `openrouter` key with
    a basis other than `account_setting`; a `fal` or `experientiallabs` key with a basis
    other than `account_setting` or `contract`; a machine provider's key; `covers`
    with only `covered_models`.

    Where the stored credential can read the setting, Meadow checks it now and
    about once a day: xAI's `x-zero-data-retention` header on the model list,
    Bedrock's account data retention mode and model invocation logging (access
    keys with `bedrock:GetAccountDataRetention` and
    `bedrock:GetModelInvocationLoggingConfiguration`), and Vertex AI's cache
    config. A setting that contradicts the attestation marks it `contradicted`
    and emails the account's owners and admins. Meadow cannot read the settings
    of OpenAI, Anthropic, Azure, Google or OpenRouter with the stored key, so
    their keys never show `verified`.

    Behind the feature flag `zero-data-retention`; 403 `feature_disabled` while it
    is off. Scope: `admin`. People: `owner`.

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
        body (ProviderKeyZDRAttestationWrite): A zero data retention attestation for one provider
            key.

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
    body: ProviderKeyZDRAttestationWrite,
) -> Response[Error | ProviderKey]:
    """Attest a key's zero data retention

     Stores your statement that the provider account this key belongs to keeps
    no request or response content for the calls in `covers`. It
    replaces any earlier attestation of the key. Meadow keeps no request or
    response content either way; the provider's retention is set by your own
    account with that provider. A key with an attestation may serve a zero data
    retention (ZDR) call inside `covers`.

    `terms_version` must be the current version of the attestation sentence,
    `2026-12-04`, or the call returns 400 `zdr_terms_outdated` naming it. The
    sentence depends on `basis`, and OpenRouter has its own:

    - `contract`: "I confirm that the provider account this key belongs to has a
      contract with the provider that gives zero data retention for the calls
      this attestation covers, and that I may make this statement for that
      account."
    - `account_setting`: "I confirm that zero data retention is turned on in the
      settings of the provider account this key belongs to, for the calls this
      attestation covers, and that I will remove this attestation before it is
      turned off."
    - `provider_terms`: "I confirm that the provider's own published terms say
      it keeps no request or response content for the calls this attestation
      covers, and that the provider account this key belongs to has not opted in
      to any storage or logging those terms describe."
    - OpenRouter: "I confirm that the OpenRouter account this key belongs to is
      set to ZDR only, that Input & Output Logging is off, and that Broadcast is
      off, and that I will remove this attestation before any of them changes."

    Each sentence ends: "I understand that Meadow relies on this statement, that
    Meadow keeps no request or response content, and that the provider's
    retention is set by my own account with that provider."

    Refused with 400 `zdr_attestation_refused`: a `deepseek` or `luma` key; a `google`
    (Gemini API) or `openlake` key with a basis other than `contract`; an `openrouter` key with
    a basis other than `account_setting`; a `fal` or `experientiallabs` key with a basis
    other than `account_setting` or `contract`; a machine provider's key; `covers`
    with only `covered_models`.

    Where the stored credential can read the setting, Meadow checks it now and
    about once a day: xAI's `x-zero-data-retention` header on the model list,
    Bedrock's account data retention mode and model invocation logging (access
    keys with `bedrock:GetAccountDataRetention` and
    `bedrock:GetModelInvocationLoggingConfiguration`), and Vertex AI's cache
    config. A setting that contradicts the attestation marks it `contradicted`
    and emails the account's owners and admins. Meadow cannot read the settings
    of OpenAI, Anthropic, Azure, Google or OpenRouter with the stored key, so
    their keys never show `verified`.

    Behind the feature flag `zero-data-retention`; 403 `feature_disabled` while it
    is off. Scope: `admin`. People: `owner`.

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
        body (ProviderKeyZDRAttestationWrite): A zero data retention attestation for one provider
            key.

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
    body: ProviderKeyZDRAttestationWrite,
) -> Error | ProviderKey | None:
    """Attest a key's zero data retention

     Stores your statement that the provider account this key belongs to keeps
    no request or response content for the calls in `covers`. It
    replaces any earlier attestation of the key. Meadow keeps no request or
    response content either way; the provider's retention is set by your own
    account with that provider. A key with an attestation may serve a zero data
    retention (ZDR) call inside `covers`.

    `terms_version` must be the current version of the attestation sentence,
    `2026-12-04`, or the call returns 400 `zdr_terms_outdated` naming it. The
    sentence depends on `basis`, and OpenRouter has its own:

    - `contract`: "I confirm that the provider account this key belongs to has a
      contract with the provider that gives zero data retention for the calls
      this attestation covers, and that I may make this statement for that
      account."
    - `account_setting`: "I confirm that zero data retention is turned on in the
      settings of the provider account this key belongs to, for the calls this
      attestation covers, and that I will remove this attestation before it is
      turned off."
    - `provider_terms`: "I confirm that the provider's own published terms say
      it keeps no request or response content for the calls this attestation
      covers, and that the provider account this key belongs to has not opted in
      to any storage or logging those terms describe."
    - OpenRouter: "I confirm that the OpenRouter account this key belongs to is
      set to ZDR only, that Input & Output Logging is off, and that Broadcast is
      off, and that I will remove this attestation before any of them changes."

    Each sentence ends: "I understand that Meadow relies on this statement, that
    Meadow keeps no request or response content, and that the provider's
    retention is set by my own account with that provider."

    Refused with 400 `zdr_attestation_refused`: a `deepseek` or `luma` key; a `google`
    (Gemini API) or `openlake` key with a basis other than `contract`; an `openrouter` key with
    a basis other than `account_setting`; a `fal` or `experientiallabs` key with a basis
    other than `account_setting` or `contract`; a machine provider's key; `covers`
    with only `covered_models`.

    Where the stored credential can read the setting, Meadow checks it now and
    about once a day: xAI's `x-zero-data-retention` header on the model list,
    Bedrock's account data retention mode and model invocation logging (access
    keys with `bedrock:GetAccountDataRetention` and
    `bedrock:GetModelInvocationLoggingConfiguration`), and Vertex AI's cache
    config. A setting that contradicts the attestation marks it `contradicted`
    and emails the account's owners and admins. Meadow cannot read the settings
    of OpenAI, Anthropic, Azure, Google or OpenRouter with the stored key, so
    their keys never show `verified`.

    Behind the feature flag `zero-data-retention`; 403 `feature_disabled` while it
    is off. Scope: `admin`. People: `owner`.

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
        body (ProviderKeyZDRAttestationWrite): A zero data retention attestation for one provider
            key.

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
