from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.access_request_create import AccessRequestCreate
from ...models.access_request_received import AccessRequestReceived
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: AccessRequestCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/access-requests",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AccessRequestReceived | Error:
    if response.status_code == 202:
        response_202 = AccessRequestReceived.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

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
) -> Response[AccessRequestReceived | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AccessRequestCreate,
) -> Response[AccessRequestReceived | Error]:
    """ Ask for access to the private beta

     It needs no key and no session, and it is the only public write.
    The Meadow website calls it from its server when someone fills in the access
    form. It stores the request for Meadow's operators, who approve it with
    `meadowd access approve`. It grants nothing, sends no email, and writes no audit
    entry. An approval is audited.

    Every valid request gets the same answer, 202 `{"status":"received"}`, whether
    the address is new, already asked, was approved, or belongs to an account. An
    address that asked 3 times in the last hour gets the same answer and nothing is
    stored. Those repeats consume no additional slots. The hourly limit is 300 in total.
    Visitors with a verified dashboard signature also have a limit of 10
    attempts per hour. Either limit returns 429
    `access_request_rate_limited` with `Retry-After` for all addresses.

    A bad field gets 400 naming the field in `error.param`. The answer never repeats
    a value from the request. The body is at most 4 KiB. Any `Authorization` or
    `Idempotency-Key` header is ignored.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/access-requests" -H "Content-Type: application/json" \\
      -d '{"email": "ada@example.com", "name": "Ada", "company": "Analytical Engines", "use_case":
    "Agents that run tests in machines", "needs": "both"}'
    ```

    Args:
        body (AccessRequestCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccessRequestReceived | Error]
     """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AccessRequestCreate,
) -> AccessRequestReceived | Error | None:
    """ Ask for access to the private beta

     It needs no key and no session, and it is the only public write.
    The Meadow website calls it from its server when someone fills in the access
    form. It stores the request for Meadow's operators, who approve it with
    `meadowd access approve`. It grants nothing, sends no email, and writes no audit
    entry. An approval is audited.

    Every valid request gets the same answer, 202 `{"status":"received"}`, whether
    the address is new, already asked, was approved, or belongs to an account. An
    address that asked 3 times in the last hour gets the same answer and nothing is
    stored. Those repeats consume no additional slots. The hourly limit is 300 in total.
    Visitors with a verified dashboard signature also have a limit of 10
    attempts per hour. Either limit returns 429
    `access_request_rate_limited` with `Retry-After` for all addresses.

    A bad field gets 400 naming the field in `error.param`. The answer never repeats
    a value from the request. The body is at most 4 KiB. Any `Authorization` or
    `Idempotency-Key` header is ignored.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/access-requests" -H "Content-Type: application/json" \\
      -d '{"email": "ada@example.com", "name": "Ada", "company": "Analytical Engines", "use_case":
    "Agents that run tests in machines", "needs": "both"}'
    ```

    Args:
        body (AccessRequestCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccessRequestReceived | Error
     """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AccessRequestCreate,
) -> Response[AccessRequestReceived | Error]:
    """ Ask for access to the private beta

     It needs no key and no session, and it is the only public write.
    The Meadow website calls it from its server when someone fills in the access
    form. It stores the request for Meadow's operators, who approve it with
    `meadowd access approve`. It grants nothing, sends no email, and writes no audit
    entry. An approval is audited.

    Every valid request gets the same answer, 202 `{"status":"received"}`, whether
    the address is new, already asked, was approved, or belongs to an account. An
    address that asked 3 times in the last hour gets the same answer and nothing is
    stored. Those repeats consume no additional slots. The hourly limit is 300 in total.
    Visitors with a verified dashboard signature also have a limit of 10
    attempts per hour. Either limit returns 429
    `access_request_rate_limited` with `Retry-After` for all addresses.

    A bad field gets 400 naming the field in `error.param`. The answer never repeats
    a value from the request. The body is at most 4 KiB. Any `Authorization` or
    `Idempotency-Key` header is ignored.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/access-requests" -H "Content-Type: application/json" \\
      -d '{"email": "ada@example.com", "name": "Ada", "company": "Analytical Engines", "use_case":
    "Agents that run tests in machines", "needs": "both"}'
    ```

    Args:
        body (AccessRequestCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccessRequestReceived | Error]
     """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AccessRequestCreate,
) -> AccessRequestReceived | Error | None:
    """ Ask for access to the private beta

     It needs no key and no session, and it is the only public write.
    The Meadow website calls it from its server when someone fills in the access
    form. It stores the request for Meadow's operators, who approve it with
    `meadowd access approve`. It grants nothing, sends no email, and writes no audit
    entry. An approval is audited.

    Every valid request gets the same answer, 202 `{"status":"received"}`, whether
    the address is new, already asked, was approved, or belongs to an account. An
    address that asked 3 times in the last hour gets the same answer and nothing is
    stored. Those repeats consume no additional slots. The hourly limit is 300 in total.
    Visitors with a verified dashboard signature also have a limit of 10
    attempts per hour. Either limit returns 429
    `access_request_rate_limited` with `Retry-After` for all addresses.

    A bad field gets 400 naming the field in `error.param`. The answer never repeats
    a value from the request. The body is at most 4 KiB. Any `Authorization` or
    `Idempotency-Key` header is ignored.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/access-requests" -H "Content-Type: application/json" \\
      -d '{"email": "ada@example.com", "name": "Ada", "company": "Analytical Engines", "use_case":
    "Agents that run tests in machines", "needs": "both"}'
    ```

    Args:
        body (AccessRequestCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccessRequestReceived | Error
     """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
