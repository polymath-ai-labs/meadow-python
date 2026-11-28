from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.list_usage_requests_response_200 import ListUsageRequestsResponse200
from ...models.list_usage_requests_status import ListUsageRequestsStatus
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


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ListUsageRequestsResponse200:
    if response.status_code == 200:
        response_200 = ListUsageRequestsResponse200.from_dict(response.json())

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
) -> Response[Error | ListUsageRequestsResponse200]:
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
    status: ListUsageRequestsStatus | Unset = UNSET,
    fell_back: bool | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> Response[Error | ListUsageRequestsResponse200]:
    """List recent model calls with tokens and cost

     Returns one record per model call, newest first: the provider and model that
    answered, why Meadow routed it there, tokens by class, the cost, how long it took
    and the ids you need to find the same call at the vendor.

    `id` is the `x-request-id` Meadow returned for the call. `provider_request_id`
    is the vendor's own request id. A record of `kind` `abandoned_attempt` is an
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
        status (ListUsageRequestsStatus | Unset):
        fell_back (bool | Unset):
        request_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListUsageRequestsResponse200]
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
    status: ListUsageRequestsStatus | Unset = UNSET,
    fell_back: bool | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> Error | ListUsageRequestsResponse200 | None:
    """List recent model calls with tokens and cost

     Returns one record per model call, newest first: the provider and model that
    answered, why Meadow routed it there, tokens by class, the cost, how long it took
    and the ids you need to find the same call at the vendor.

    `id` is the `x-request-id` Meadow returned for the call. `provider_request_id`
    is the vendor's own request id. A record of `kind` `abandoned_attempt` is an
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
        status (ListUsageRequestsStatus | Unset):
        fell_back (bool | Unset):
        request_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListUsageRequestsResponse200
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
    status: ListUsageRequestsStatus | Unset = UNSET,
    fell_back: bool | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> Response[Error | ListUsageRequestsResponse200]:
    """List recent model calls with tokens and cost

     Returns one record per model call, newest first: the provider and model that
    answered, why Meadow routed it there, tokens by class, the cost, how long it took
    and the ids you need to find the same call at the vendor.

    `id` is the `x-request-id` Meadow returned for the call. `provider_request_id`
    is the vendor's own request id. A record of `kind` `abandoned_attempt` is an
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
        status (ListUsageRequestsStatus | Unset):
        fell_back (bool | Unset):
        request_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ListUsageRequestsResponse200]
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
    status: ListUsageRequestsStatus | Unset = UNSET,
    fell_back: bool | Unset = UNSET,
    request_id: str | Unset = UNSET,
) -> Error | ListUsageRequestsResponse200 | None:
    """List recent model calls with tokens and cost

     Returns one record per model call, newest first: the provider and model that
    answered, why Meadow routed it there, tokens by class, the cost, how long it took
    and the ids you need to find the same call at the vendor.

    `id` is the `x-request-id` Meadow returned for the call. `provider_request_id`
    is the vendor's own request id. A record of `kind` `abandoned_attempt` is an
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
        status (ListUsageRequestsStatus | Unset):
        fell_back (bool | Unset):
        request_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ListUsageRequestsResponse200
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
            status=status,
            fell_back=fell_back,
            request_id=request_id,
        )
    ).parsed
