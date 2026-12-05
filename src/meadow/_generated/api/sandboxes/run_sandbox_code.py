from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.code_run_request import CodeRunRequest
from ...models.code_run_result import CodeRunResult
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    *,
    body: CodeRunRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/code".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> CodeRunResult | Error:
    if response.status_code == 200:
        response_200 = CodeRunResult.from_dict(response.json())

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
) -> Response[CodeRunResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CodeRunRequest,
) -> Response[CodeRunResult | Error]:
    """Run code in the sandbox's code interpreter

     Runs `code` in a kept interpreter and waits for it to end. Variables and imports
    stay for the next call in the same context. Without `context_id` or
    `new_context`, the code runs in the provider's default context for `language`:
    on E2B it keeps state between calls; on Daytona it is stateless (`code-run`).
    `new_context: true` makes a context, runs the code in it and returns its
    `context_id`; send that id on later calls. On Daytona a context is Python only.
    A context lives until the sandbox ends.

    The sandbox must have been created with `capabilities: ["code_interpreter"]`
    (E2B and Daytona); any other sandbox returns 400 `unsupported`. The code
    interpreter on Blaxel is off for a new account: while it is off, a create
    that asks for `code_interpreter` leaves Blaxel out of the route, and returns
    403 `feature_disabled` when no other provider is left. Code that raises
    still answers 200, with `error` set. A `context_id` the sandbox does not have
    returns 404.

    Limits: `code` at most 262144 bytes; `timeout_seconds` from 1 to 600, default 60.
    `stdout` and `stderr` keep the first 1 MiB each, an image result over 2 MiB of
    base64 is dropped and named in that result's `omitted`, and all results together
    keep the first 8 MiB. Any cut sets `truncated`. Meadow does not log, store or
    replay the code or its output; an `Idempotency-Key` is not replayed here.

    Behind the `sandbox-code-interpreter` feature flag: while it is off for the
    account, this route and a create that asks for `code_interpreter` return 403
    `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (CodeRunRequest): The body of `POST /v1/sandboxes/{sandbox_id}/code`. Unknown fields
            return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodeRunResult | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CodeRunRequest,
) -> CodeRunResult | Error | None:
    """Run code in the sandbox's code interpreter

     Runs `code` in a kept interpreter and waits for it to end. Variables and imports
    stay for the next call in the same context. Without `context_id` or
    `new_context`, the code runs in the provider's default context for `language`:
    on E2B it keeps state between calls; on Daytona it is stateless (`code-run`).
    `new_context: true` makes a context, runs the code in it and returns its
    `context_id`; send that id on later calls. On Daytona a context is Python only.
    A context lives until the sandbox ends.

    The sandbox must have been created with `capabilities: ["code_interpreter"]`
    (E2B and Daytona); any other sandbox returns 400 `unsupported`. The code
    interpreter on Blaxel is off for a new account: while it is off, a create
    that asks for `code_interpreter` leaves Blaxel out of the route, and returns
    403 `feature_disabled` when no other provider is left. Code that raises
    still answers 200, with `error` set. A `context_id` the sandbox does not have
    returns 404.

    Limits: `code` at most 262144 bytes; `timeout_seconds` from 1 to 600, default 60.
    `stdout` and `stderr` keep the first 1 MiB each, an image result over 2 MiB of
    base64 is dropped and named in that result's `omitted`, and all results together
    keep the first 8 MiB. Any cut sets `truncated`. Meadow does not log, store or
    replay the code or its output; an `Idempotency-Key` is not replayed here.

    Behind the `sandbox-code-interpreter` feature flag: while it is off for the
    account, this route and a create that asks for `code_interpreter` return 403
    `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (CodeRunRequest): The body of `POST /v1/sandboxes/{sandbox_id}/code`. Unknown fields
            return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodeRunResult | Error
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CodeRunRequest,
) -> Response[CodeRunResult | Error]:
    """Run code in the sandbox's code interpreter

     Runs `code` in a kept interpreter and waits for it to end. Variables and imports
    stay for the next call in the same context. Without `context_id` or
    `new_context`, the code runs in the provider's default context for `language`:
    on E2B it keeps state between calls; on Daytona it is stateless (`code-run`).
    `new_context: true` makes a context, runs the code in it and returns its
    `context_id`; send that id on later calls. On Daytona a context is Python only.
    A context lives until the sandbox ends.

    The sandbox must have been created with `capabilities: ["code_interpreter"]`
    (E2B and Daytona); any other sandbox returns 400 `unsupported`. The code
    interpreter on Blaxel is off for a new account: while it is off, a create
    that asks for `code_interpreter` leaves Blaxel out of the route, and returns
    403 `feature_disabled` when no other provider is left. Code that raises
    still answers 200, with `error` set. A `context_id` the sandbox does not have
    returns 404.

    Limits: `code` at most 262144 bytes; `timeout_seconds` from 1 to 600, default 60.
    `stdout` and `stderr` keep the first 1 MiB each, an image result over 2 MiB of
    base64 is dropped and named in that result's `omitted`, and all results together
    keep the first 8 MiB. Any cut sets `truncated`. Meadow does not log, store or
    replay the code or its output; an `Idempotency-Key` is not replayed here.

    Behind the `sandbox-code-interpreter` feature flag: while it is off for the
    account, this route and a create that asks for `code_interpreter` return 403
    `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (CodeRunRequest): The body of `POST /v1/sandboxes/{sandbox_id}/code`. Unknown fields
            return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodeRunResult | Error]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CodeRunRequest,
) -> CodeRunResult | Error | None:
    """Run code in the sandbox's code interpreter

     Runs `code` in a kept interpreter and waits for it to end. Variables and imports
    stay for the next call in the same context. Without `context_id` or
    `new_context`, the code runs in the provider's default context for `language`:
    on E2B it keeps state between calls; on Daytona it is stateless (`code-run`).
    `new_context: true` makes a context, runs the code in it and returns its
    `context_id`; send that id on later calls. On Daytona a context is Python only.
    A context lives until the sandbox ends.

    The sandbox must have been created with `capabilities: ["code_interpreter"]`
    (E2B and Daytona); any other sandbox returns 400 `unsupported`. The code
    interpreter on Blaxel is off for a new account: while it is off, a create
    that asks for `code_interpreter` leaves Blaxel out of the route, and returns
    403 `feature_disabled` when no other provider is left. Code that raises
    still answers 200, with `error` set. A `context_id` the sandbox does not have
    returns 404.

    Limits: `code` at most 262144 bytes; `timeout_seconds` from 1 to 600, default 60.
    `stdout` and `stderr` keep the first 1 MiB each, an image result over 2 MiB of
    base64 is dropped and named in that result's `omitted`, and all results together
    keep the first 8 MiB. Any cut sets `truncated`. Meadow does not log, store or
    replay the code or its output; an `Idempotency-Key` is not replayed here.

    Behind the `sandbox-code-interpreter` feature flag: while it is off for the
    account, this route and a create that asks for `code_interpreter` return 403
    `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        body (CodeRunRequest): The body of `POST /v1/sandboxes/{sandbox_id}/code`. Unknown fields
            return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodeRunResult | Error
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            body=body,
        )
    ).parsed
