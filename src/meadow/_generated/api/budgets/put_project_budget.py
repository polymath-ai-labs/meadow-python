from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.budget import Budget
from ...models.budget_write import BudgetWrite
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    project_id: str,
    *,
    body: BudgetWrite,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/projects/{project_id}/budget".format(
            project_id=quote(str(project_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Budget | Error:
    if response.status_code == 200:
        response_200 = Budget.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Budget | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BudgetWrite,
) -> Response[Budget | Error]:
    """Set the budget of one project

     Sets or replaces the budget of one project. A budget is an amount
    to watch. By default it only alerts and never refuses a call. With
    `hard_limit: true`, model calls and machine creates in its scope get 402
    `budget_exceeded` once its window reaches `limit_usd`. To limit one key, set
    `limit` on the key. When spend
    in the window first reaches each of `alert_thresholds`, Meadow sends one
    `budget.threshold_crossed` webhook event and one email, once per threshold
    per window. See the `budgetEvent` webhook.

    The body replaces the whole budget. Thresholds already crossed in the current
    window do not alert again. Email addresses in `notification_channel.recipients`
    must belong to verified account members.

    Scope: `admin`.

    Args:
        project_id (str):
        body (BudgetWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Budget | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BudgetWrite,
) -> Budget | Error | None:
    """Set the budget of one project

     Sets or replaces the budget of one project. A budget is an amount
    to watch. By default it only alerts and never refuses a call. With
    `hard_limit: true`, model calls and machine creates in its scope get 402
    `budget_exceeded` once its window reaches `limit_usd`. To limit one key, set
    `limit` on the key. When spend
    in the window first reaches each of `alert_thresholds`, Meadow sends one
    `budget.threshold_crossed` webhook event and one email, once per threshold
    per window. See the `budgetEvent` webhook.

    The body replaces the whole budget. Thresholds already crossed in the current
    window do not alert again. Email addresses in `notification_channel.recipients`
    must belong to verified account members.

    Scope: `admin`.

    Args:
        project_id (str):
        body (BudgetWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Budget | Error
    """

    return sync_detailed(
        project_id=project_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BudgetWrite,
) -> Response[Budget | Error]:
    """Set the budget of one project

     Sets or replaces the budget of one project. A budget is an amount
    to watch. By default it only alerts and never refuses a call. With
    `hard_limit: true`, model calls and machine creates in its scope get 402
    `budget_exceeded` once its window reaches `limit_usd`. To limit one key, set
    `limit` on the key. When spend
    in the window first reaches each of `alert_thresholds`, Meadow sends one
    `budget.threshold_crossed` webhook event and one email, once per threshold
    per window. See the `budgetEvent` webhook.

    The body replaces the whole budget. Thresholds already crossed in the current
    window do not alert again. Email addresses in `notification_channel.recipients`
    must belong to verified account members.

    Scope: `admin`.

    Args:
        project_id (str):
        body (BudgetWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Budget | Error]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    project_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: BudgetWrite,
) -> Budget | Error | None:
    """Set the budget of one project

     Sets or replaces the budget of one project. A budget is an amount
    to watch. By default it only alerts and never refuses a call. With
    `hard_limit: true`, model calls and machine creates in its scope get 402
    `budget_exceeded` once its window reaches `limit_usd`. To limit one key, set
    `limit` on the key. When spend
    in the window first reaches each of `alert_thresholds`, Meadow sends one
    `budget.threshold_crossed` webhook event and one email, once per threshold
    per window. See the `budgetEvent` webhook.

    The body replaces the whole budget. Thresholds already crossed in the current
    window do not alert again. Email addresses in `notification_channel.recipients`
    must belong to verified account members.

    Scope: `admin`.

    Args:
        project_id (str):
        body (BudgetWrite):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Budget | Error
    """

    return (
        await asyncio_detailed(
            project_id=project_id,
            client=client,
            body=body,
        )
    ).parsed
