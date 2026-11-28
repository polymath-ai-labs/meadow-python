from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.retention import Retention
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/retention",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Retention:
    if response.status_code == 200:
        response_200 = Retention.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    response_default = Error.from_dict(response.json())

    return response_default


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Retention]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Retention]:
    """Read how long Meadow keeps records

     The server's retention settings: how many days usage records of model calls
    and sandboxes are kept before only daily sums remain (`MEADOW_USAGE_RETENTION_DAYS`),
    and how many days audit log entries are kept (`MEADOW_AUDIT_LOG_RETENTION_DAYS`).
    `null` means kept with no limit. The settings are the same for every account.

    Any key. People: any role.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/retention" -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Retention]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> Error | Retention | None:
    """Read how long Meadow keeps records

     The server's retention settings: how many days usage records of model calls
    and sandboxes are kept before only daily sums remain (`MEADOW_USAGE_RETENTION_DAYS`),
    and how many days audit log entries are kept (`MEADOW_AUDIT_LOG_RETENTION_DAYS`).
    `null` means kept with no limit. The settings are the same for every account.

    Any key. People: any role.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/retention" -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Retention
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[Error | Retention]:
    """Read how long Meadow keeps records

     The server's retention settings: how many days usage records of model calls
    and sandboxes are kept before only daily sums remain (`MEADOW_USAGE_RETENTION_DAYS`),
    and how many days audit log entries are kept (`MEADOW_AUDIT_LOG_RETENTION_DAYS`).
    `null` means kept with no limit. The settings are the same for every account.

    Any key. People: any role.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/retention" -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Retention]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> Error | Retention | None:
    """Read how long Meadow keeps records

     The server's retention settings: how many days usage records of model calls
    and sandboxes are kept before only daily sums remain (`MEADOW_USAGE_RETENTION_DAYS`),
    and how many days audit log entries are kept (`MEADOW_AUDIT_LOG_RETENTION_DAYS`).
    `null` means kept with no limit. The settings are the same for every account.

    Any key. People: any role.

    ```bash
    curl -sS "$MEADOW_BASE_URL/v1/retention" -H "Authorization: Bearer $MEADOW_API_KEY"
    ```

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Retention
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
