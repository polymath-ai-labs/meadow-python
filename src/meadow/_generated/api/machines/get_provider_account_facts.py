import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.provider_account_facts import ProviderAccountFacts
from ...types import UNSET, Response, Unset


def _get_kwargs(
    provider: str,
    *,
    region: str | Unset = UNSET,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["region"] = region

    json_start: str | Unset = UNSET
    if not isinstance(start, Unset):
        json_start = start.isoformat()
    params["start"] = json_start

    json_end: str | Unset = UNSET
    if not isinstance(end, Unset):
        json_end = end.isoformat()
    params["end"] = json_end

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/providers/{provider}/account".format(
            provider=quote(str(provider), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | ProviderAccountFacts:
    if response.status_code == 200:
        response_200 = ProviderAccountFacts.from_dict(response.json())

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

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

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
) -> Response[Error | ProviderAccountFacts]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    region: str | Unset = UNSET,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
) -> Response[Error | ProviderAccountFacts]:
    """Read live account facts from a provider

     Calls the provider using the project's stored key and returns read-only
    account facts without creating a machine.

    - `blaxel`: enabled workspace feature flags (`GET /v0/features`), per-region
      capability flags and health (`GET /v0/configuration` and `GET /v0/locations`),
      and shared regional public egress CIDR ranges (`GET /v0/publicIps`, optionally
      filtered by `region`).
    - `e2b`: team-level concurrency and start-rate metrics
      (`GET /teams/{teamID}/metrics` and `/metrics/max`) over `[start, end]`,
      discovering the team id from the project's latest machine event
      (`GET /events/sandboxes?limit=1`). When the project has no recorded machine
      events yet, `team_metrics` is omitted.
    - `deepseek`: the balance of the DeepSeek account the project's first usable
      DeepSeek key belongs to (`GET /user/balance`), in `balance`, with its currency.
      `balance.scope` is `provider_account`: the balance is shared by everyone who
      uses that DeepSeek account, so it is not what this project spent, and Meadow
      never works out a project's charges from it. A key whose `allowed_providers`
      leaves out `deepseek` gets 422 `no_provider_key`.
    - `fal`: the credit balance of the fal account the project's first usable fal
      key belongs to (`GET https://api.fal.ai/v1/account/billing?expand=credits`), in
      `balance`, with its currency. `balance.scope` is `provider_account`. The stored
      fal key must have the `BILLING`, `READONLY` or `FULL` permission preset (the
      basic `API` preset is refused by fal). A key whose `allowed_providers` leaves
      out `fal` gets 422 `no_provider_key`.
    - `luma`: the credit balance of the Luma account behind the project's first usable
      Luma key (`GET /v1/credits` on the Luma Agents API in `CREDITS`, or on the
      Dream Machine API in `USD_CENTS`). `balance.scope` is `provider_account`. A key
      whose `allowed_providers` leaves out `luma` gets 422 `no_provider_key`.
    - `meshapi`: the balance of the Mesh API account the project's first usable
      Mesh API key belongs to (`GET /v1/balance`), in `balance`, in USD.
      `balance.scope` is `provider_account`. A key whose `allowed_providers`
      leaves out `meshapi` gets 422 `no_provider_key`.
    - `experientiallabs`: the credit balance of the Experiential Labs organization
      the project's first usable Experiential Labs key belongs to
      (`GET /api/v1/credits`), in `balance`, in USD (`total_credits` minus
      `total_usage`). `balance.scope` is `provider_account`. A key whose
      `allowed_providers` leaves out `experientiallabs` gets 422 `no_provider_key`.
    - `morse`: the USD balance of the Morse account (or the remaining spend of a
      spend-limited key) the project's first usable Morse key belongs to
      (`GET /v1/key`), in `balance`. `balance.scope` is `provider_account`. A key
      whose `allowed_providers` leaves out `morse` gets 422 `no_provider_key`.
    - `starsling`: the authenticated StarSling credential type (`GET /api/whoami`),
      claimed organizations and plan statuses (`GET /api/orgs` when `orgs:read` is
      granted), and entitled private-beta runner labels (`GET /api/labels`).

    Returns 403 `feature_disabled` while the `provider-account-facts` flag is off,
    404 when the provider is unknown or hidden by its provider flag, 403
    `key_provider_access_denied` when the provider is outside the
    `allowed_machine_providers` of the calling key or of a key above it (Meadow does
    not call the provider), 400 `unsupported`
    when the provider has no account facts reader, and 422 `no_provider_key` when the
    project has no usable key for the provider. A provider that refuses the stored
    key or fails returns 502 `provider_error`; its own error body is never passed on.

    Returns 403 to a key minted into a machine, to a key with `machine_scope: own`,
    and, with code `key_provider_access_denied`, to a key whose
    `allowed_machine_providers` leaves the provider out. E2B team metrics cover the
    whole E2B team, so for `e2b` the route also returns 403 when the project's
    stored key serves another project too, unless the caller is a person with the
    `admin` or `owner` role. In each case Meadow does not call the provider.

    Scope: `machines` for a machine provider; `admin` for `deepseek`, `fal`, `luma`, `meshapi`,
    `experientiallabs`, and `morse`, the scope that manages provider keys, since the balance is
    a fact of the provider account. People: `viewer` and above for a machine
    provider, `admin` and above for `deepseek`, `fal`, `luma`, `meshapi`, `experientiallabs`, and
    `morse`.

    Args:
        provider (str):
        region (str | Unset):
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderAccountFacts]
    """

    kwargs = _get_kwargs(
        provider=provider,
        region=region,
        start=start,
        end=end,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    region: str | Unset = UNSET,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
) -> Error | ProviderAccountFacts | None:
    """Read live account facts from a provider

     Calls the provider using the project's stored key and returns read-only
    account facts without creating a machine.

    - `blaxel`: enabled workspace feature flags (`GET /v0/features`), per-region
      capability flags and health (`GET /v0/configuration` and `GET /v0/locations`),
      and shared regional public egress CIDR ranges (`GET /v0/publicIps`, optionally
      filtered by `region`).
    - `e2b`: team-level concurrency and start-rate metrics
      (`GET /teams/{teamID}/metrics` and `/metrics/max`) over `[start, end]`,
      discovering the team id from the project's latest machine event
      (`GET /events/sandboxes?limit=1`). When the project has no recorded machine
      events yet, `team_metrics` is omitted.
    - `deepseek`: the balance of the DeepSeek account the project's first usable
      DeepSeek key belongs to (`GET /user/balance`), in `balance`, with its currency.
      `balance.scope` is `provider_account`: the balance is shared by everyone who
      uses that DeepSeek account, so it is not what this project spent, and Meadow
      never works out a project's charges from it. A key whose `allowed_providers`
      leaves out `deepseek` gets 422 `no_provider_key`.
    - `fal`: the credit balance of the fal account the project's first usable fal
      key belongs to (`GET https://api.fal.ai/v1/account/billing?expand=credits`), in
      `balance`, with its currency. `balance.scope` is `provider_account`. The stored
      fal key must have the `BILLING`, `READONLY` or `FULL` permission preset (the
      basic `API` preset is refused by fal). A key whose `allowed_providers` leaves
      out `fal` gets 422 `no_provider_key`.
    - `luma`: the credit balance of the Luma account behind the project's first usable
      Luma key (`GET /v1/credits` on the Luma Agents API in `CREDITS`, or on the
      Dream Machine API in `USD_CENTS`). `balance.scope` is `provider_account`. A key
      whose `allowed_providers` leaves out `luma` gets 422 `no_provider_key`.
    - `meshapi`: the balance of the Mesh API account the project's first usable
      Mesh API key belongs to (`GET /v1/balance`), in `balance`, in USD.
      `balance.scope` is `provider_account`. A key whose `allowed_providers`
      leaves out `meshapi` gets 422 `no_provider_key`.
    - `experientiallabs`: the credit balance of the Experiential Labs organization
      the project's first usable Experiential Labs key belongs to
      (`GET /api/v1/credits`), in `balance`, in USD (`total_credits` minus
      `total_usage`). `balance.scope` is `provider_account`. A key whose
      `allowed_providers` leaves out `experientiallabs` gets 422 `no_provider_key`.
    - `morse`: the USD balance of the Morse account (or the remaining spend of a
      spend-limited key) the project's first usable Morse key belongs to
      (`GET /v1/key`), in `balance`. `balance.scope` is `provider_account`. A key
      whose `allowed_providers` leaves out `morse` gets 422 `no_provider_key`.
    - `starsling`: the authenticated StarSling credential type (`GET /api/whoami`),
      claimed organizations and plan statuses (`GET /api/orgs` when `orgs:read` is
      granted), and entitled private-beta runner labels (`GET /api/labels`).

    Returns 403 `feature_disabled` while the `provider-account-facts` flag is off,
    404 when the provider is unknown or hidden by its provider flag, 403
    `key_provider_access_denied` when the provider is outside the
    `allowed_machine_providers` of the calling key or of a key above it (Meadow does
    not call the provider), 400 `unsupported`
    when the provider has no account facts reader, and 422 `no_provider_key` when the
    project has no usable key for the provider. A provider that refuses the stored
    key or fails returns 502 `provider_error`; its own error body is never passed on.

    Returns 403 to a key minted into a machine, to a key with `machine_scope: own`,
    and, with code `key_provider_access_denied`, to a key whose
    `allowed_machine_providers` leaves the provider out. E2B team metrics cover the
    whole E2B team, so for `e2b` the route also returns 403 when the project's
    stored key serves another project too, unless the caller is a person with the
    `admin` or `owner` role. In each case Meadow does not call the provider.

    Scope: `machines` for a machine provider; `admin` for `deepseek`, `fal`, `luma`, `meshapi`,
    `experientiallabs`, and `morse`, the scope that manages provider keys, since the balance is
    a fact of the provider account. People: `viewer` and above for a machine
    provider, `admin` and above for `deepseek`, `fal`, `luma`, `meshapi`, `experientiallabs`, and
    `morse`.

    Args:
        provider (str):
        region (str | Unset):
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderAccountFacts
    """

    return sync_detailed(
        provider=provider,
        client=client,
        region=region,
        start=start,
        end=end,
    ).parsed


async def asyncio_detailed(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    region: str | Unset = UNSET,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
) -> Response[Error | ProviderAccountFacts]:
    """Read live account facts from a provider

     Calls the provider using the project's stored key and returns read-only
    account facts without creating a machine.

    - `blaxel`: enabled workspace feature flags (`GET /v0/features`), per-region
      capability flags and health (`GET /v0/configuration` and `GET /v0/locations`),
      and shared regional public egress CIDR ranges (`GET /v0/publicIps`, optionally
      filtered by `region`).
    - `e2b`: team-level concurrency and start-rate metrics
      (`GET /teams/{teamID}/metrics` and `/metrics/max`) over `[start, end]`,
      discovering the team id from the project's latest machine event
      (`GET /events/sandboxes?limit=1`). When the project has no recorded machine
      events yet, `team_metrics` is omitted.
    - `deepseek`: the balance of the DeepSeek account the project's first usable
      DeepSeek key belongs to (`GET /user/balance`), in `balance`, with its currency.
      `balance.scope` is `provider_account`: the balance is shared by everyone who
      uses that DeepSeek account, so it is not what this project spent, and Meadow
      never works out a project's charges from it. A key whose `allowed_providers`
      leaves out `deepseek` gets 422 `no_provider_key`.
    - `fal`: the credit balance of the fal account the project's first usable fal
      key belongs to (`GET https://api.fal.ai/v1/account/billing?expand=credits`), in
      `balance`, with its currency. `balance.scope` is `provider_account`. The stored
      fal key must have the `BILLING`, `READONLY` or `FULL` permission preset (the
      basic `API` preset is refused by fal). A key whose `allowed_providers` leaves
      out `fal` gets 422 `no_provider_key`.
    - `luma`: the credit balance of the Luma account behind the project's first usable
      Luma key (`GET /v1/credits` on the Luma Agents API in `CREDITS`, or on the
      Dream Machine API in `USD_CENTS`). `balance.scope` is `provider_account`. A key
      whose `allowed_providers` leaves out `luma` gets 422 `no_provider_key`.
    - `meshapi`: the balance of the Mesh API account the project's first usable
      Mesh API key belongs to (`GET /v1/balance`), in `balance`, in USD.
      `balance.scope` is `provider_account`. A key whose `allowed_providers`
      leaves out `meshapi` gets 422 `no_provider_key`.
    - `experientiallabs`: the credit balance of the Experiential Labs organization
      the project's first usable Experiential Labs key belongs to
      (`GET /api/v1/credits`), in `balance`, in USD (`total_credits` minus
      `total_usage`). `balance.scope` is `provider_account`. A key whose
      `allowed_providers` leaves out `experientiallabs` gets 422 `no_provider_key`.
    - `morse`: the USD balance of the Morse account (or the remaining spend of a
      spend-limited key) the project's first usable Morse key belongs to
      (`GET /v1/key`), in `balance`. `balance.scope` is `provider_account`. A key
      whose `allowed_providers` leaves out `morse` gets 422 `no_provider_key`.
    - `starsling`: the authenticated StarSling credential type (`GET /api/whoami`),
      claimed organizations and plan statuses (`GET /api/orgs` when `orgs:read` is
      granted), and entitled private-beta runner labels (`GET /api/labels`).

    Returns 403 `feature_disabled` while the `provider-account-facts` flag is off,
    404 when the provider is unknown or hidden by its provider flag, 403
    `key_provider_access_denied` when the provider is outside the
    `allowed_machine_providers` of the calling key or of a key above it (Meadow does
    not call the provider), 400 `unsupported`
    when the provider has no account facts reader, and 422 `no_provider_key` when the
    project has no usable key for the provider. A provider that refuses the stored
    key or fails returns 502 `provider_error`; its own error body is never passed on.

    Returns 403 to a key minted into a machine, to a key with `machine_scope: own`,
    and, with code `key_provider_access_denied`, to a key whose
    `allowed_machine_providers` leaves the provider out. E2B team metrics cover the
    whole E2B team, so for `e2b` the route also returns 403 when the project's
    stored key serves another project too, unless the caller is a person with the
    `admin` or `owner` role. In each case Meadow does not call the provider.

    Scope: `machines` for a machine provider; `admin` for `deepseek`, `fal`, `luma`, `meshapi`,
    `experientiallabs`, and `morse`, the scope that manages provider keys, since the balance is
    a fact of the provider account. People: `viewer` and above for a machine
    provider, `admin` and above for `deepseek`, `fal`, `luma`, `meshapi`, `experientiallabs`, and
    `morse`.

    Args:
        provider (str):
        region (str | Unset):
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ProviderAccountFacts]
    """

    kwargs = _get_kwargs(
        provider=provider,
        region=region,
        start=start,
        end=end,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    provider: str,
    *,
    client: AuthenticatedClient | Client,
    region: str | Unset = UNSET,
    start: datetime.datetime | Unset = UNSET,
    end: datetime.datetime | Unset = UNSET,
) -> Error | ProviderAccountFacts | None:
    """Read live account facts from a provider

     Calls the provider using the project's stored key and returns read-only
    account facts without creating a machine.

    - `blaxel`: enabled workspace feature flags (`GET /v0/features`), per-region
      capability flags and health (`GET /v0/configuration` and `GET /v0/locations`),
      and shared regional public egress CIDR ranges (`GET /v0/publicIps`, optionally
      filtered by `region`).
    - `e2b`: team-level concurrency and start-rate metrics
      (`GET /teams/{teamID}/metrics` and `/metrics/max`) over `[start, end]`,
      discovering the team id from the project's latest machine event
      (`GET /events/sandboxes?limit=1`). When the project has no recorded machine
      events yet, `team_metrics` is omitted.
    - `deepseek`: the balance of the DeepSeek account the project's first usable
      DeepSeek key belongs to (`GET /user/balance`), in `balance`, with its currency.
      `balance.scope` is `provider_account`: the balance is shared by everyone who
      uses that DeepSeek account, so it is not what this project spent, and Meadow
      never works out a project's charges from it. A key whose `allowed_providers`
      leaves out `deepseek` gets 422 `no_provider_key`.
    - `fal`: the credit balance of the fal account the project's first usable fal
      key belongs to (`GET https://api.fal.ai/v1/account/billing?expand=credits`), in
      `balance`, with its currency. `balance.scope` is `provider_account`. The stored
      fal key must have the `BILLING`, `READONLY` or `FULL` permission preset (the
      basic `API` preset is refused by fal). A key whose `allowed_providers` leaves
      out `fal` gets 422 `no_provider_key`.
    - `luma`: the credit balance of the Luma account behind the project's first usable
      Luma key (`GET /v1/credits` on the Luma Agents API in `CREDITS`, or on the
      Dream Machine API in `USD_CENTS`). `balance.scope` is `provider_account`. A key
      whose `allowed_providers` leaves out `luma` gets 422 `no_provider_key`.
    - `meshapi`: the balance of the Mesh API account the project's first usable
      Mesh API key belongs to (`GET /v1/balance`), in `balance`, in USD.
      `balance.scope` is `provider_account`. A key whose `allowed_providers`
      leaves out `meshapi` gets 422 `no_provider_key`.
    - `experientiallabs`: the credit balance of the Experiential Labs organization
      the project's first usable Experiential Labs key belongs to
      (`GET /api/v1/credits`), in `balance`, in USD (`total_credits` minus
      `total_usage`). `balance.scope` is `provider_account`. A key whose
      `allowed_providers` leaves out `experientiallabs` gets 422 `no_provider_key`.
    - `morse`: the USD balance of the Morse account (or the remaining spend of a
      spend-limited key) the project's first usable Morse key belongs to
      (`GET /v1/key`), in `balance`. `balance.scope` is `provider_account`. A key
      whose `allowed_providers` leaves out `morse` gets 422 `no_provider_key`.
    - `starsling`: the authenticated StarSling credential type (`GET /api/whoami`),
      claimed organizations and plan statuses (`GET /api/orgs` when `orgs:read` is
      granted), and entitled private-beta runner labels (`GET /api/labels`).

    Returns 403 `feature_disabled` while the `provider-account-facts` flag is off,
    404 when the provider is unknown or hidden by its provider flag, 403
    `key_provider_access_denied` when the provider is outside the
    `allowed_machine_providers` of the calling key or of a key above it (Meadow does
    not call the provider), 400 `unsupported`
    when the provider has no account facts reader, and 422 `no_provider_key` when the
    project has no usable key for the provider. A provider that refuses the stored
    key or fails returns 502 `provider_error`; its own error body is never passed on.

    Returns 403 to a key minted into a machine, to a key with `machine_scope: own`,
    and, with code `key_provider_access_denied`, to a key whose
    `allowed_machine_providers` leaves the provider out. E2B team metrics cover the
    whole E2B team, so for `e2b` the route also returns 403 when the project's
    stored key serves another project too, unless the caller is a person with the
    `admin` or `owner` role. In each case Meadow does not call the provider.

    Scope: `machines` for a machine provider; `admin` for `deepseek`, `fal`, `luma`, `meshapi`,
    `experientiallabs`, and `morse`, the scope that manages provider keys, since the balance is
    a fact of the provider account. People: `viewer` and above for a machine
    provider, `admin` and above for `deepseek`, `fal`, `luma`, `meshapi`, `experientiallabs`, and
    `morse`.

    Args:
        provider (str):
        region (str | Unset):
        start (datetime.datetime | Unset):
        end (datetime.datetime | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ProviderAccountFacts
    """

    return (
        await asyncio_detailed(
            provider=provider,
            client=client,
            region=region,
            start=start,
            end=end,
        )
    ).parsed
