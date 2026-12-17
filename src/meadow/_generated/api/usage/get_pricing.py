from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.pricing_table import PricingTable
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/pricing",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PricingTable:
    if response.status_code == 200:
        response_200 = PricingTable.from_dict(response.json())

        return response_200

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | PricingTable]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | PricingTable]:
    """Read the list prices Meadow holds

     Returns the list prices Meadow holds. They are list prices, not a bill. Meadow
    uses the model prices to put a cost at list price on a model call: the same
    table, at the same `version`, that `price_version` on `GET /v1/usage` names.
    The machine prices are shown here and nowhere else: a machine's cost in
    `GET /v1/usage` and on the machine is only what the provider reports billing.
    It needs no key. When called with a valid API key or dashboard session whose
    account or project has `deepseek-peak-pricing` enabled, `deepseek` is omitted
    from `unpriced_providers` on that caller's response; unauthenticated requests
    and accounts with the flag off still see `deepseek` in `unpriced_providers`.
    A session with an explicit `X-Meadow-Account` must select a valid membership.
    OpenRouter's model list is public in the same way and
    carries each model's prices as decimal strings
    (https://openrouter.ai/docs/api-reference/models/get-models).

    Prices are decimal strings in US dollars, written as the provider's page shows
    them: per million tokens for a model, per hour for a machine. Each entry names
    the page it was read from (`source`) and the day (`checked`). `confirmed` is
    false when no call has been compared with the provider's bill.

    `prices_as_of` gives, for each provider, the day every one of its entries was last
    compared with the provider's page. A provider whose date is more than
    `stale_after_days` days old, or that has entries and no date, is listed in
    `stale_providers` (and its deprecated alias `stale_vendors`). Its prices may be
    out of date: check them on the provider's page before you rely on them. The same
    30-day rule fails Meadow's own price check.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PricingTable]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | PricingTable | None:
    """Read the list prices Meadow holds

     Returns the list prices Meadow holds. They are list prices, not a bill. Meadow
    uses the model prices to put a cost at list price on a model call: the same
    table, at the same `version`, that `price_version` on `GET /v1/usage` names.
    The machine prices are shown here and nowhere else: a machine's cost in
    `GET /v1/usage` and on the machine is only what the provider reports billing.
    It needs no key. When called with a valid API key or dashboard session whose
    account or project has `deepseek-peak-pricing` enabled, `deepseek` is omitted
    from `unpriced_providers` on that caller's response; unauthenticated requests
    and accounts with the flag off still see `deepseek` in `unpriced_providers`.
    A session with an explicit `X-Meadow-Account` must select a valid membership.
    OpenRouter's model list is public in the same way and
    carries each model's prices as decimal strings
    (https://openrouter.ai/docs/api-reference/models/get-models).

    Prices are decimal strings in US dollars, written as the provider's page shows
    them: per million tokens for a model, per hour for a machine. Each entry names
    the page it was read from (`source`) and the day (`checked`). `confirmed` is
    false when no call has been compared with the provider's bill.

    `prices_as_of` gives, for each provider, the day every one of its entries was last
    compared with the provider's page. A provider whose date is more than
    `stale_after_days` days old, or that has entries and no date, is listed in
    `stale_providers` (and its deprecated alias `stale_vendors`). Its prices may be
    out of date: check them on the provider's page before you rely on them. The same
    30-day rule fails Meadow's own price check.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PricingTable
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | PricingTable]:
    """Read the list prices Meadow holds

     Returns the list prices Meadow holds. They are list prices, not a bill. Meadow
    uses the model prices to put a cost at list price on a model call: the same
    table, at the same `version`, that `price_version` on `GET /v1/usage` names.
    The machine prices are shown here and nowhere else: a machine's cost in
    `GET /v1/usage` and on the machine is only what the provider reports billing.
    It needs no key. When called with a valid API key or dashboard session whose
    account or project has `deepseek-peak-pricing` enabled, `deepseek` is omitted
    from `unpriced_providers` on that caller's response; unauthenticated requests
    and accounts with the flag off still see `deepseek` in `unpriced_providers`.
    A session with an explicit `X-Meadow-Account` must select a valid membership.
    OpenRouter's model list is public in the same way and
    carries each model's prices as decimal strings
    (https://openrouter.ai/docs/api-reference/models/get-models).

    Prices are decimal strings in US dollars, written as the provider's page shows
    them: per million tokens for a model, per hour for a machine. Each entry names
    the page it was read from (`source`) and the day (`checked`). `confirmed` is
    false when no call has been compared with the provider's bill.

    `prices_as_of` gives, for each provider, the day every one of its entries was last
    compared with the provider's page. A provider whose date is more than
    `stale_after_days` days old, or that has entries and no date, is listed in
    `stale_providers` (and its deprecated alias `stale_vendors`). Its prices may be
    out of date: check them on the provider's page before you rely on them. The same
    30-day rule fails Meadow's own price check.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PricingTable]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | PricingTable | None:
    """Read the list prices Meadow holds

     Returns the list prices Meadow holds. They are list prices, not a bill. Meadow
    uses the model prices to put a cost at list price on a model call: the same
    table, at the same `version`, that `price_version` on `GET /v1/usage` names.
    The machine prices are shown here and nowhere else: a machine's cost in
    `GET /v1/usage` and on the machine is only what the provider reports billing.
    It needs no key. When called with a valid API key or dashboard session whose
    account or project has `deepseek-peak-pricing` enabled, `deepseek` is omitted
    from `unpriced_providers` on that caller's response; unauthenticated requests
    and accounts with the flag off still see `deepseek` in `unpriced_providers`.
    A session with an explicit `X-Meadow-Account` must select a valid membership.
    OpenRouter's model list is public in the same way and
    carries each model's prices as decimal strings
    (https://openrouter.ai/docs/api-reference/models/get-models).

    Prices are decimal strings in US dollars, written as the provider's page shows
    them: per million tokens for a model, per hour for a machine. Each entry names
    the page it was read from (`source`) and the day (`checked`). `confirmed` is
    false when no call has been compared with the provider's bill.

    `prices_as_of` gives, for each provider, the day every one of its entries was last
    compared with the provider's page. A provider whose date is more than
    `stale_after_days` days old, or that has entries and no date, is listed in
    `stale_providers` (and its deprecated alias `stale_vendors`). Its prices may be
    out of date: check them on the provider's page before you rely on them. The same
    30-day rule fails Meadow's own price check.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PricingTable
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
