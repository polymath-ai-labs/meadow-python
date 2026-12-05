from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.call_outcome import CallOutcome
from ...models.error import Error
from ...models.list_usage_requests_status import ListUsageRequestsStatus
from ...models.usage_request_list import UsageRequestList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    project_id: str | Unset = UNSET,
    key_id: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    model: str | Unset = UNSET,
    outcome: CallOutcome | Unset = UNSET,
    status: ListUsageRequestsStatus | Unset = UNSET,
    fell_back: bool | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params["limit"] = limit

    params["cursor"] = cursor

    params["project_id"] = project_id

    params["key_id"] = key_id

    params["provider"] = provider

    params["model"] = model

    json_outcome: str | Unset = UNSET
    if not isinstance(outcome, Unset):
        json_outcome = outcome.value

    params["outcome"] = json_outcome

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["fell_back"] = fell_back

    params["request_id"] = request_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/usage/requests",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | UsageRequestList:
    if response.status_code == 200:
        response_200 = UsageRequestList.from_dict(response.json())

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
) -> Response[Error | UsageRequestList]:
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
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    project_id: str | Unset = UNSET,
    key_id: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    model: str | Unset = UNSET,
    outcome: CallOutcome | Unset = UNSET,
    status: ListUsageRequestsStatus | Unset = UNSET,
    fell_back: bool | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> Response[Error | UsageRequestList]:
    """List recent model calls with tokens and cost

     Returns one record per model call, newest first: the provider and model that
    answered, why Meadow routed it there, tokens by class, the cost, how long it took
    and the ids you need to find the same call at the provider.

    `id` is the `x-request-id` Meadow returned for the call. `provider_request_id`
    is the provider's own request id. `outcome` says whether the call worked; `status`
    is only the status Meadow answered, and a stream committed early answers 200
    before it knows. A record of `kind` `abandoned_attempt` is an
    attempt at a provider that may have billed you although another provider, or
    nobody, answered: its tokens and cost are unknown. It shares its `id` with the
    call it belongs to.

    `from` is included and `to` is excluded. Left out, the range is the 24 hours that
    end now. A key with the `admin` scope sees the whole account, any other key its
    own calls only. No request or response content is recorded.

    Scope: any. Whole-account records need `admin`.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        project_id (str | Unset):
        key_id (str | Unset):
        provider (str | Unset):
        model (str | Unset):
        outcome (CallOutcome | Unset): How the call ended. Read this, never the HTTP status, to
            learn whether a call
            worked: a stream committed early answers 200 before any provider event and can
            still fail.

            - `succeeded`: the call worked. `error_code` is `null`.
            - `failed`: the call failed. `error_code` says why: Meadow's code, or
              `provider_error` for a provider's error passed on as written, or
              `stream_failed` for a provider stream that broke after it started.
            - `cut_by_limit`: a key limit, a budget or an in-flight limit refused it.
            - `cut_by_meadow`: Meadow ended it: a restart or deploy, the stream cap, or a
              provider that sent nothing for too long (the `stream_cut` event).
            - `cancelled_by_client`: the caller left or stopped reading first.

            On an `abandoned_attempt` record the outcome is the try's own: `failed`, or
            `cancelled_by_client` when the caller left after Meadow sent it, or
            `cut_by_meadow` when Meadow stopped during the call. A failed call keeps the
            cost a provider billed for it.
             Example: succeeded.
        status (ListUsageRequestsStatus | Unset):
        fell_back (bool | Unset):
        request_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UsageRequestList]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        limit=limit,
        cursor=cursor,
        project_id=project_id,
        key_id=key_id,
        provider=provider,
        model=model,
        outcome=outcome,
        status=status,
        fell_back=fell_back,
        request_id=request_id,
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
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    project_id: str | Unset = UNSET,
    key_id: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    model: str | Unset = UNSET,
    outcome: CallOutcome | Unset = UNSET,
    status: ListUsageRequestsStatus | Unset = UNSET,
    fell_back: bool | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> Error | UsageRequestList | None:
    """List recent model calls with tokens and cost

     Returns one record per model call, newest first: the provider and model that
    answered, why Meadow routed it there, tokens by class, the cost, how long it took
    and the ids you need to find the same call at the provider.

    `id` is the `x-request-id` Meadow returned for the call. `provider_request_id`
    is the provider's own request id. `outcome` says whether the call worked; `status`
    is only the status Meadow answered, and a stream committed early answers 200
    before it knows. A record of `kind` `abandoned_attempt` is an
    attempt at a provider that may have billed you although another provider, or
    nobody, answered: its tokens and cost are unknown. It shares its `id` with the
    call it belongs to.

    `from` is included and `to` is excluded. Left out, the range is the 24 hours that
    end now. A key with the `admin` scope sees the whole account, any other key its
    own calls only. No request or response content is recorded.

    Scope: any. Whole-account records need `admin`.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        project_id (str | Unset):
        key_id (str | Unset):
        provider (str | Unset):
        model (str | Unset):
        outcome (CallOutcome | Unset): How the call ended. Read this, never the HTTP status, to
            learn whether a call
            worked: a stream committed early answers 200 before any provider event and can
            still fail.

            - `succeeded`: the call worked. `error_code` is `null`.
            - `failed`: the call failed. `error_code` says why: Meadow's code, or
              `provider_error` for a provider's error passed on as written, or
              `stream_failed` for a provider stream that broke after it started.
            - `cut_by_limit`: a key limit, a budget or an in-flight limit refused it.
            - `cut_by_meadow`: Meadow ended it: a restart or deploy, the stream cap, or a
              provider that sent nothing for too long (the `stream_cut` event).
            - `cancelled_by_client`: the caller left or stopped reading first.

            On an `abandoned_attempt` record the outcome is the try's own: `failed`, or
            `cancelled_by_client` when the caller left after Meadow sent it, or
            `cut_by_meadow` when Meadow stopped during the call. A failed call keeps the
            cost a provider billed for it.
             Example: succeeded.
        status (ListUsageRequestsStatus | Unset):
        fell_back (bool | Unset):
        request_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UsageRequestList
    """

    return sync_detailed(
        client=client,
        from_=from_,
        to=to,
        limit=limit,
        cursor=cursor,
        project_id=project_id,
        key_id=key_id,
        provider=provider,
        model=model,
        outcome=outcome,
        status=status,
        fell_back=fell_back,
        request_id=request_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    project_id: str | Unset = UNSET,
    key_id: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    model: str | Unset = UNSET,
    outcome: CallOutcome | Unset = UNSET,
    status: ListUsageRequestsStatus | Unset = UNSET,
    fell_back: bool | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> Response[Error | UsageRequestList]:
    """List recent model calls with tokens and cost

     Returns one record per model call, newest first: the provider and model that
    answered, why Meadow routed it there, tokens by class, the cost, how long it took
    and the ids you need to find the same call at the provider.

    `id` is the `x-request-id` Meadow returned for the call. `provider_request_id`
    is the provider's own request id. `outcome` says whether the call worked; `status`
    is only the status Meadow answered, and a stream committed early answers 200
    before it knows. A record of `kind` `abandoned_attempt` is an
    attempt at a provider that may have billed you although another provider, or
    nobody, answered: its tokens and cost are unknown. It shares its `id` with the
    call it belongs to.

    `from` is included and `to` is excluded. Left out, the range is the 24 hours that
    end now. A key with the `admin` scope sees the whole account, any other key its
    own calls only. No request or response content is recorded.

    Scope: any. Whole-account records need `admin`.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        project_id (str | Unset):
        key_id (str | Unset):
        provider (str | Unset):
        model (str | Unset):
        outcome (CallOutcome | Unset): How the call ended. Read this, never the HTTP status, to
            learn whether a call
            worked: a stream committed early answers 200 before any provider event and can
            still fail.

            - `succeeded`: the call worked. `error_code` is `null`.
            - `failed`: the call failed. `error_code` says why: Meadow's code, or
              `provider_error` for a provider's error passed on as written, or
              `stream_failed` for a provider stream that broke after it started.
            - `cut_by_limit`: a key limit, a budget or an in-flight limit refused it.
            - `cut_by_meadow`: Meadow ended it: a restart or deploy, the stream cap, or a
              provider that sent nothing for too long (the `stream_cut` event).
            - `cancelled_by_client`: the caller left or stopped reading first.

            On an `abandoned_attempt` record the outcome is the try's own: `failed`, or
            `cancelled_by_client` when the caller left after Meadow sent it, or
            `cut_by_meadow` when Meadow stopped during the call. A failed call keeps the
            cost a provider billed for it.
             Example: succeeded.
        status (ListUsageRequestsStatus | Unset):
        fell_back (bool | Unset):
        request_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UsageRequestList]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        limit=limit,
        cursor=cursor,
        project_id=project_id,
        key_id=key_id,
        provider=provider,
        model=model,
        outcome=outcome,
        status=status,
        fell_back=fell_back,
        request_id=request_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    project_id: str | Unset = UNSET,
    key_id: str | Unset = UNSET,
    provider: str | Unset = UNSET,
    model: str | Unset = UNSET,
    outcome: CallOutcome | Unset = UNSET,
    status: ListUsageRequestsStatus | Unset = UNSET,
    fell_back: bool | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> Error | UsageRequestList | None:
    """List recent model calls with tokens and cost

     Returns one record per model call, newest first: the provider and model that
    answered, why Meadow routed it there, tokens by class, the cost, how long it took
    and the ids you need to find the same call at the provider.

    `id` is the `x-request-id` Meadow returned for the call. `provider_request_id`
    is the provider's own request id. `outcome` says whether the call worked; `status`
    is only the status Meadow answered, and a stream committed early answers 200
    before it knows. A record of `kind` `abandoned_attempt` is an
    attempt at a provider that may have billed you although another provider, or
    nobody, answered: its tokens and cost are unknown. It shares its `id` with the
    call it belongs to.

    `from` is included and `to` is excluded. Left out, the range is the 24 hours that
    end now. A key with the `admin` scope sees the whole account, any other key its
    own calls only. No request or response content is recorded.

    Scope: any. Whole-account records need `admin`.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        project_id (str | Unset):
        key_id (str | Unset):
        provider (str | Unset):
        model (str | Unset):
        outcome (CallOutcome | Unset): How the call ended. Read this, never the HTTP status, to
            learn whether a call
            worked: a stream committed early answers 200 before any provider event and can
            still fail.

            - `succeeded`: the call worked. `error_code` is `null`.
            - `failed`: the call failed. `error_code` says why: Meadow's code, or
              `provider_error` for a provider's error passed on as written, or
              `stream_failed` for a provider stream that broke after it started.
            - `cut_by_limit`: a key limit, a budget or an in-flight limit refused it.
            - `cut_by_meadow`: Meadow ended it: a restart or deploy, the stream cap, or a
              provider that sent nothing for too long (the `stream_cut` event).
            - `cancelled_by_client`: the caller left or stopped reading first.

            On an `abandoned_attempt` record the outcome is the try's own: `failed`, or
            `cancelled_by_client` when the caller left after Meadow sent it, or
            `cut_by_meadow` when Meadow stopped during the call. A failed call keeps the
            cost a provider billed for it.
             Example: succeeded.
        status (ListUsageRequestsStatus | Unset):
        fell_back (bool | Unset):
        request_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UsageRequestList
    """

    return (
        await asyncio_detailed(
            client=client,
            from_=from_,
            to=to,
            limit=limit,
            cursor=cursor,
            project_id=project_id,
            key_id=key_id,
            provider=provider,
            model=model,
            outcome=outcome,
            status=status,
            fell_back=fell_back,
            request_id=request_id,
        )
    ).parsed
