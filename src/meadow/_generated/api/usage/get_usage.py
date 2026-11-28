from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.get_usage_bucket import GetUsageBucket
from ...models.get_usage_group_by import GetUsageGroupBy
from ...models.usage_report import UsageReport
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    bucket: GetUsageBucket | Unset = GetUsageBucket.DAY,
    group_by: GetUsageGroupBy | Unset = GetUsageGroupBy.NONE,
    project_id: str | Unset = UNSET,
    key_id: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    model: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    json_bucket: str | Unset = UNSET
    if not isinstance(bucket, Unset):
        json_bucket = bucket.value

    params["bucket"] = json_bucket

    json_group_by: str | Unset = UNSET
    if not isinstance(group_by, Unset):
        json_group_by = group_by.value

    params["group_by"] = json_group_by

    params["project_id"] = project_id

    params["key_id"] = key_id

    params["provider"] = provider

    params["model"] = model

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/usage",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UsageReport:
    if response.status_code == 200:
        response_200 = UsageReport.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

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
) -> Response[Error | UsageReport]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    bucket: GetUsageBucket | Unset = GetUsageBucket.DAY,
    group_by: GetUsageGroupBy | Unset = GetUsageGroupBy.NONE,
    project_id: str | Unset = UNSET,
    key_id: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    model: str | Unset = UNSET,
) -> Response[Error | UsageReport]:
    """Get usage and cost over a date range

     Returns everything a usage page needs in one answer: totals for the range, a time
    series in hour or day buckets, per-model figures (cost, error rate, latency, how
    often a call fell back to another provider and why, the share of input read from
    cache), per-key totals, and sandbox figures (counts by status, running time and
    cost per provider, GPU time per GPU class, create time).

    `from` is included and `to` is excluded. Both are UTC: a date (`2026-11-24`) or an
    RFC 3339 time. Left out, the range is the 7 days that end now. With
    `bucket=hour` the range may cover 31 days, with `bucket=day` 366 days.

    `group_by` splits the `series` by one field. `totals`, `by_model`, `by_key` and
    `sandboxes` do not depend on it. Sandboxes have no model. With `group_by=model`
    the series holds model calls only, and `totals` still includes sandboxes. With a
    `model` filter every section holds model calls only.

    A key with the `admin` scope sees the whole account. Any other key sees its own
    usage only, as if `key_id` were set to it.

    Cost fields are US dollars. See the Usage tag for what a cost is and when it is
    `null`. OpenAI's analogue is `GET /v1/organization/usage/completions` with
    `GET /v1/organization/costs`, and OpenRouter's is its Activity page.

    Scope: any. Whole-account figures need `admin`.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        bucket (GetUsageBucket | Unset):  Default: GetUsageBucket.DAY.
        group_by (GetUsageGroupBy | Unset):  Default: GetUsageGroupBy.NONE.
        project_id (str | Unset):
        key_id (str | Unset):
        provider (str | Unset):
        model (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UsageReport]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        bucket=bucket,
        group_by=group_by,
        project_id=project_id,
        key_id=key_id,
        provider=provider,
        model=model,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    bucket: GetUsageBucket | Unset = GetUsageBucket.DAY,
    group_by: GetUsageGroupBy | Unset = GetUsageGroupBy.NONE,
    project_id: str | Unset = UNSET,
    key_id: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    model: str | Unset = UNSET,
) -> Error | UsageReport | None:
    """Get usage and cost over a date range

     Returns everything a usage page needs in one answer: totals for the range, a time
    series in hour or day buckets, per-model figures (cost, error rate, latency, how
    often a call fell back to another provider and why, the share of input read from
    cache), per-key totals, and sandbox figures (counts by status, running time and
    cost per provider, GPU time per GPU class, create time).

    `from` is included and `to` is excluded. Both are UTC: a date (`2026-11-24`) or an
    RFC 3339 time. Left out, the range is the 7 days that end now. With
    `bucket=hour` the range may cover 31 days, with `bucket=day` 366 days.

    `group_by` splits the `series` by one field. `totals`, `by_model`, `by_key` and
    `sandboxes` do not depend on it. Sandboxes have no model. With `group_by=model`
    the series holds model calls only, and `totals` still includes sandboxes. With a
    `model` filter every section holds model calls only.

    A key with the `admin` scope sees the whole account. Any other key sees its own
    usage only, as if `key_id` were set to it.

    Cost fields are US dollars. See the Usage tag for what a cost is and when it is
    `null`. OpenAI's analogue is `GET /v1/organization/usage/completions` with
    `GET /v1/organization/costs`, and OpenRouter's is its Activity page.

    Scope: any. Whole-account figures need `admin`.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        bucket (GetUsageBucket | Unset):  Default: GetUsageBucket.DAY.
        group_by (GetUsageGroupBy | Unset):  Default: GetUsageGroupBy.NONE.
        project_id (str | Unset):
        key_id (str | Unset):
        provider (str | Unset):
        model (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UsageReport
    """

    return sync_detailed(
        client=client,
        from_=from_,
        to=to,
        bucket=bucket,
        group_by=group_by,
        project_id=project_id,
        key_id=key_id,
        provider=provider,
        model=model,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    bucket: GetUsageBucket | Unset = GetUsageBucket.DAY,
    group_by: GetUsageGroupBy | Unset = GetUsageGroupBy.NONE,
    project_id: str | Unset = UNSET,
    key_id: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    model: str | Unset = UNSET,
) -> Response[Error | UsageReport]:
    """Get usage and cost over a date range

     Returns everything a usage page needs in one answer: totals for the range, a time
    series in hour or day buckets, per-model figures (cost, error rate, latency, how
    often a call fell back to another provider and why, the share of input read from
    cache), per-key totals, and sandbox figures (counts by status, running time and
    cost per provider, GPU time per GPU class, create time).

    `from` is included and `to` is excluded. Both are UTC: a date (`2026-11-24`) or an
    RFC 3339 time. Left out, the range is the 7 days that end now. With
    `bucket=hour` the range may cover 31 days, with `bucket=day` 366 days.

    `group_by` splits the `series` by one field. `totals`, `by_model`, `by_key` and
    `sandboxes` do not depend on it. Sandboxes have no model. With `group_by=model`
    the series holds model calls only, and `totals` still includes sandboxes. With a
    `model` filter every section holds model calls only.

    A key with the `admin` scope sees the whole account. Any other key sees its own
    usage only, as if `key_id` were set to it.

    Cost fields are US dollars. See the Usage tag for what a cost is and when it is
    `null`. OpenAI's analogue is `GET /v1/organization/usage/completions` with
    `GET /v1/organization/costs`, and OpenRouter's is its Activity page.

    Scope: any. Whole-account figures need `admin`.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        bucket (GetUsageBucket | Unset):  Default: GetUsageBucket.DAY.
        group_by (GetUsageGroupBy | Unset):  Default: GetUsageGroupBy.NONE.
        project_id (str | Unset):
        key_id (str | Unset):
        provider (str | Unset):
        model (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UsageReport]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        bucket=bucket,
        group_by=group_by,
        project_id=project_id,
        key_id=key_id,
        provider=provider,
        model=model,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    bucket: GetUsageBucket | Unset = GetUsageBucket.DAY,
    group_by: GetUsageGroupBy | Unset = GetUsageGroupBy.NONE,
    project_id: str | Unset = UNSET,
    key_id: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    model: str | Unset = UNSET,
) -> Error | UsageReport | None:
    """Get usage and cost over a date range

     Returns everything a usage page needs in one answer: totals for the range, a time
    series in hour or day buckets, per-model figures (cost, error rate, latency, how
    often a call fell back to another provider and why, the share of input read from
    cache), per-key totals, and sandbox figures (counts by status, running time and
    cost per provider, GPU time per GPU class, create time).

    `from` is included and `to` is excluded. Both are UTC: a date (`2026-11-24`) or an
    RFC 3339 time. Left out, the range is the 7 days that end now. With
    `bucket=hour` the range may cover 31 days, with `bucket=day` 366 days.

    `group_by` splits the `series` by one field. `totals`, `by_model`, `by_key` and
    `sandboxes` do not depend on it. Sandboxes have no model. With `group_by=model`
    the series holds model calls only, and `totals` still includes sandboxes. With a
    `model` filter every section holds model calls only.

    A key with the `admin` scope sees the whole account. Any other key sees its own
    usage only, as if `key_id` were set to it.

    Cost fields are US dollars. See the Usage tag for what a cost is and when it is
    `null`. OpenAI's analogue is `GET /v1/organization/usage/completions` with
    `GET /v1/organization/costs`, and OpenRouter's is its Activity page.

    Scope: any. Whole-account figures need `admin`.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        bucket (GetUsageBucket | Unset):  Default: GetUsageBucket.DAY.
        group_by (GetUsageGroupBy | Unset):  Default: GetUsageGroupBy.NONE.
        project_id (str | Unset):
        key_id (str | Unset):
        provider (str | Unset):
        model (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UsageReport
    """

    return (
        await asyncio_detailed(
            client=client,
            from_=from_,
            to=to,
            bucket=bucket,
            group_by=group_by,
            project_id=project_id,
            key_id=key_id,
            provider=provider,
            model=model,
        )
    ).parsed
