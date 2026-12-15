from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.ci_webhook_ack import CIWebhookAck
from ...models.error import Error
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/webhooks/github/ci",
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CIWebhookAck | Error:
    if response.status_code == 202:
        response_202 = CIWebhookAck.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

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
) -> Response[CIWebhookAck | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[CIWebhookAck | Error]:
    """Receive a GitHub Actions CI webhook

     Preview: behind the `ci-github-app` feature flag, off by default.

    GitHub calls this route for `workflow_job` and `installation` events.
    Meadow verifies `X-Hub-Signature-256` with constant-time HMAC-SHA256
    before decoding JSON, deduplicates `X-GitHub-Delivery`, persists the
    delivery and job state in Postgres, and returns `202 Accepted`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CIWebhookAck | Error]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> CIWebhookAck | Error | None:
    """Receive a GitHub Actions CI webhook

     Preview: behind the `ci-github-app` feature flag, off by default.

    GitHub calls this route for `workflow_job` and `installation` events.
    Meadow verifies `X-Hub-Signature-256` with constant-time HMAC-SHA256
    before decoding JSON, deduplicates `X-GitHub-Delivery`, persists the
    delivery and job state in Postgres, and returns `202 Accepted`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CIWebhookAck | Error
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[CIWebhookAck | Error]:
    """Receive a GitHub Actions CI webhook

     Preview: behind the `ci-github-app` feature flag, off by default.

    GitHub calls this route for `workflow_job` and `installation` events.
    Meadow verifies `X-Hub-Signature-256` with constant-time HMAC-SHA256
    before decoding JSON, deduplicates `X-GitHub-Delivery`, persists the
    delivery and job state in Postgres, and returns `202 Accepted`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CIWebhookAck | Error]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> CIWebhookAck | Error | None:
    """Receive a GitHub Actions CI webhook

     Preview: behind the `ci-github-app` feature flag, off by default.

    GitHub calls this route for `workflow_job` and `installation` events.
    Meadow verifies `X-Hub-Signature-256` with constant-time HMAC-SHA256
    before decoding JSON, deduplicates `X-GitHub-Delivery`, persists the
    delivery and job state in Postgres, and returns `202 Accepted`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CIWebhookAck | Error
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
