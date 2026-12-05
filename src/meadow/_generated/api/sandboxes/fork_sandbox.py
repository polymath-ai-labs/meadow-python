from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.sandbox_fork import SandboxFork
from ...models.sandbox_fork_create import SandboxForkCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    sandbox_id: str,
    *,
    body: SandboxForkCreate | Unset = UNSET,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 300,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    params: dict[str, Any] = {}

    params["wait"] = wait

    params["wait_timeout_seconds"] = wait_timeout_seconds

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/fork".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
        "params": params,
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | SandboxFork:
    if response.status_code == 202:
        response_202 = SandboxFork.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = Error.from_dict(response.json())

        return response_402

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
) -> Response[Error | SandboxFork]:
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
    body: SandboxForkCreate | Unset = UNSET,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 300,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | SandboxFork]:
    """Fork a running sandbox into new sandboxes

     Copies the running sandbox into `count` new sandboxes, from 1 to 20. The source
    keeps running. Each fork is a new sandbox of its own, created by your key, and
    the answer is a batch, one entry per fork, as `POST /v1/sandboxes` with `count`.

    Modal and E2B fork a sandbox on a configuration that lists the `fork`
    capability in `GET /v1/providers`. Another source, such as a Daytona sandbox,
    returns 400 with code `unsupported` and `details.capability: fork`. Forking on
    Boat, InstaBox, Prime Intellect and Vercel is off for a new account, and
    `GET /v1/providers` does not list `fork` for them: while it is off, a fork of a
    sandbox there returns 403 `feature_disabled`.

    - Modal: Meadow takes a snapshot of the source's files and starts each fork from
      it. A fork has the source's files, and its processes start fresh. Environment
      variables set at create are not copied. Meadow deletes that snapshot once every
      fork is `running` or `failed`. It never appears in `GET /v1/snapshots`.
    - E2B: E2B's own fork call. A fork also has the source's memory and running
      processes. E2B pauses the source briefly for each fork, which drops its open
      connections, such as a streamed command.
    - Boat: Boat's own fork call, behind the `sandbox-fork-boat` flag. Boat forks
      from the source's last completed snapshot, so a fork has the source's files
      as they were at that snapshot, not at the fork call. Boat takes the first
      snapshot some time after create (seen from 13 seconds to over 50 seconds).
      Before it completes, the fork returns 409 with code `fork_source_not_ready`
      and `retry-after`, and no fork is made.

    What a fork gets:

    - The source's provider and provider key. There is no fallback to another
      provider or key.
    - The source's `resources`, and its remaining lifetime as `timeout_seconds`, at
      least 60 seconds. Meadow holds each fork's cost at that size and lifetime, at
      the route's list price, against your key's `limit` and the hard budgets. Each
      fork counts against `max_sandboxes`. The whole batch is checked before any
      provider call: when one fork does not fit, none is made.
    - The source's current network rules. A fork whose rules the provider cannot set
      fails. Each fork starts its own count toward `max_egress_gb`.
    - The source's labels, with yours from the body on top, and `forked_from` set to
      the source's id.
    - The source's `idle_timeout_seconds`.
    - No volumes, unless the body names them. No ports, SSH or `webhook_url`.

    A fork holds whatever secrets the source holds in its files, and on E2B in its
    memory too.

    A source that is not `running` returns 409. So does a source whose network
    `max_egress_gb` blocked, and a Boat source with no completed snapshot yet
    (`fork_source_not_ready`, with `retry-after`). An always-on source, and a source created with
    `agent`, `model_access` or `sandbox_access`, return 400 with code `unsupported`.

    Off by default, behind the `sandbox-fork` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 300.
        idempotency_key (str | Unset):
        body (SandboxForkCreate | Unset): The body of `POST /v1/sandboxes/{sandbox_id}/fork`.
            Every field is optional. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SandboxFork]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        body=body,
        wait=wait,
        wait_timeout_seconds=wait_timeout_seconds,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SandboxForkCreate | Unset = UNSET,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 300,
    idempotency_key: str | Unset = UNSET,
) -> Error | SandboxFork | None:
    """Fork a running sandbox into new sandboxes

     Copies the running sandbox into `count` new sandboxes, from 1 to 20. The source
    keeps running. Each fork is a new sandbox of its own, created by your key, and
    the answer is a batch, one entry per fork, as `POST /v1/sandboxes` with `count`.

    Modal and E2B fork a sandbox on a configuration that lists the `fork`
    capability in `GET /v1/providers`. Another source, such as a Daytona sandbox,
    returns 400 with code `unsupported` and `details.capability: fork`. Forking on
    Boat, InstaBox, Prime Intellect and Vercel is off for a new account, and
    `GET /v1/providers` does not list `fork` for them: while it is off, a fork of a
    sandbox there returns 403 `feature_disabled`.

    - Modal: Meadow takes a snapshot of the source's files and starts each fork from
      it. A fork has the source's files, and its processes start fresh. Environment
      variables set at create are not copied. Meadow deletes that snapshot once every
      fork is `running` or `failed`. It never appears in `GET /v1/snapshots`.
    - E2B: E2B's own fork call. A fork also has the source's memory and running
      processes. E2B pauses the source briefly for each fork, which drops its open
      connections, such as a streamed command.
    - Boat: Boat's own fork call, behind the `sandbox-fork-boat` flag. Boat forks
      from the source's last completed snapshot, so a fork has the source's files
      as they were at that snapshot, not at the fork call. Boat takes the first
      snapshot some time after create (seen from 13 seconds to over 50 seconds).
      Before it completes, the fork returns 409 with code `fork_source_not_ready`
      and `retry-after`, and no fork is made.

    What a fork gets:

    - The source's provider and provider key. There is no fallback to another
      provider or key.
    - The source's `resources`, and its remaining lifetime as `timeout_seconds`, at
      least 60 seconds. Meadow holds each fork's cost at that size and lifetime, at
      the route's list price, against your key's `limit` and the hard budgets. Each
      fork counts against `max_sandboxes`. The whole batch is checked before any
      provider call: when one fork does not fit, none is made.
    - The source's current network rules. A fork whose rules the provider cannot set
      fails. Each fork starts its own count toward `max_egress_gb`.
    - The source's labels, with yours from the body on top, and `forked_from` set to
      the source's id.
    - The source's `idle_timeout_seconds`.
    - No volumes, unless the body names them. No ports, SSH or `webhook_url`.

    A fork holds whatever secrets the source holds in its files, and on E2B in its
    memory too.

    A source that is not `running` returns 409. So does a source whose network
    `max_egress_gb` blocked, and a Boat source with no completed snapshot yet
    (`fork_source_not_ready`, with `retry-after`). An always-on source, and a source created with
    `agent`, `model_access` or `sandbox_access`, return 400 with code `unsupported`.

    Off by default, behind the `sandbox-fork` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 300.
        idempotency_key (str | Unset):
        body (SandboxForkCreate | Unset): The body of `POST /v1/sandboxes/{sandbox_id}/fork`.
            Every field is optional. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SandboxFork
    """

    return sync_detailed(
        sandbox_id=sandbox_id,
        client=client,
        body=body,
        wait=wait,
        wait_timeout_seconds=wait_timeout_seconds,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SandboxForkCreate | Unset = UNSET,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 300,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | SandboxFork]:
    """Fork a running sandbox into new sandboxes

     Copies the running sandbox into `count` new sandboxes, from 1 to 20. The source
    keeps running. Each fork is a new sandbox of its own, created by your key, and
    the answer is a batch, one entry per fork, as `POST /v1/sandboxes` with `count`.

    Modal and E2B fork a sandbox on a configuration that lists the `fork`
    capability in `GET /v1/providers`. Another source, such as a Daytona sandbox,
    returns 400 with code `unsupported` and `details.capability: fork`. Forking on
    Boat, InstaBox, Prime Intellect and Vercel is off for a new account, and
    `GET /v1/providers` does not list `fork` for them: while it is off, a fork of a
    sandbox there returns 403 `feature_disabled`.

    - Modal: Meadow takes a snapshot of the source's files and starts each fork from
      it. A fork has the source's files, and its processes start fresh. Environment
      variables set at create are not copied. Meadow deletes that snapshot once every
      fork is `running` or `failed`. It never appears in `GET /v1/snapshots`.
    - E2B: E2B's own fork call. A fork also has the source's memory and running
      processes. E2B pauses the source briefly for each fork, which drops its open
      connections, such as a streamed command.
    - Boat: Boat's own fork call, behind the `sandbox-fork-boat` flag. Boat forks
      from the source's last completed snapshot, so a fork has the source's files
      as they were at that snapshot, not at the fork call. Boat takes the first
      snapshot some time after create (seen from 13 seconds to over 50 seconds).
      Before it completes, the fork returns 409 with code `fork_source_not_ready`
      and `retry-after`, and no fork is made.

    What a fork gets:

    - The source's provider and provider key. There is no fallback to another
      provider or key.
    - The source's `resources`, and its remaining lifetime as `timeout_seconds`, at
      least 60 seconds. Meadow holds each fork's cost at that size and lifetime, at
      the route's list price, against your key's `limit` and the hard budgets. Each
      fork counts against `max_sandboxes`. The whole batch is checked before any
      provider call: when one fork does not fit, none is made.
    - The source's current network rules. A fork whose rules the provider cannot set
      fails. Each fork starts its own count toward `max_egress_gb`.
    - The source's labels, with yours from the body on top, and `forked_from` set to
      the source's id.
    - The source's `idle_timeout_seconds`.
    - No volumes, unless the body names them. No ports, SSH or `webhook_url`.

    A fork holds whatever secrets the source holds in its files, and on E2B in its
    memory too.

    A source that is not `running` returns 409. So does a source whose network
    `max_egress_gb` blocked, and a Boat source with no completed snapshot yet
    (`fork_source_not_ready`, with `retry-after`). An always-on source, and a source created with
    `agent`, `model_access` or `sandbox_access`, return 400 with code `unsupported`.

    Off by default, behind the `sandbox-fork` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 300.
        idempotency_key (str | Unset):
        body (SandboxForkCreate | Unset): The body of `POST /v1/sandboxes/{sandbox_id}/fork`.
            Every field is optional. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SandboxFork]
    """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        body=body,
        wait=wait,
        wait_timeout_seconds=wait_timeout_seconds,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SandboxForkCreate | Unset = UNSET,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 300,
    idempotency_key: str | Unset = UNSET,
) -> Error | SandboxFork | None:
    """Fork a running sandbox into new sandboxes

     Copies the running sandbox into `count` new sandboxes, from 1 to 20. The source
    keeps running. Each fork is a new sandbox of its own, created by your key, and
    the answer is a batch, one entry per fork, as `POST /v1/sandboxes` with `count`.

    Modal and E2B fork a sandbox on a configuration that lists the `fork`
    capability in `GET /v1/providers`. Another source, such as a Daytona sandbox,
    returns 400 with code `unsupported` and `details.capability: fork`. Forking on
    Boat, InstaBox, Prime Intellect and Vercel is off for a new account, and
    `GET /v1/providers` does not list `fork` for them: while it is off, a fork of a
    sandbox there returns 403 `feature_disabled`.

    - Modal: Meadow takes a snapshot of the source's files and starts each fork from
      it. A fork has the source's files, and its processes start fresh. Environment
      variables set at create are not copied. Meadow deletes that snapshot once every
      fork is `running` or `failed`. It never appears in `GET /v1/snapshots`.
    - E2B: E2B's own fork call. A fork also has the source's memory and running
      processes. E2B pauses the source briefly for each fork, which drops its open
      connections, such as a streamed command.
    - Boat: Boat's own fork call, behind the `sandbox-fork-boat` flag. Boat forks
      from the source's last completed snapshot, so a fork has the source's files
      as they were at that snapshot, not at the fork call. Boat takes the first
      snapshot some time after create (seen from 13 seconds to over 50 seconds).
      Before it completes, the fork returns 409 with code `fork_source_not_ready`
      and `retry-after`, and no fork is made.

    What a fork gets:

    - The source's provider and provider key. There is no fallback to another
      provider or key.
    - The source's `resources`, and its remaining lifetime as `timeout_seconds`, at
      least 60 seconds. Meadow holds each fork's cost at that size and lifetime, at
      the route's list price, against your key's `limit` and the hard budgets. Each
      fork counts against `max_sandboxes`. The whole batch is checked before any
      provider call: when one fork does not fit, none is made.
    - The source's current network rules. A fork whose rules the provider cannot set
      fails. Each fork starts its own count toward `max_egress_gb`.
    - The source's labels, with yours from the body on top, and `forked_from` set to
      the source's id.
    - The source's `idle_timeout_seconds`.
    - No volumes, unless the body names them. No ports, SSH or `webhook_url`.

    A fork holds whatever secrets the source holds in its files, and on E2B in its
    memory too.

    A source that is not `running` returns 409. So does a source whose network
    `max_egress_gb` blocked, and a Boat source with no completed snapshot yet
    (`fork_source_not_ready`, with `retry-after`). An always-on source, and a source created with
    `agent`, `model_access` or `sandbox_access`, return 400 with code `unsupported`.

    Off by default, behind the `sandbox-fork` feature flag. While it is off this
    returns 403 `feature_disabled`.

    Scope: `sandboxes`.

    Args:
        sandbox_id (str):
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 300.
        idempotency_key (str | Unset):
        body (SandboxForkCreate | Unset): The body of `POST /v1/sandboxes/{sandbox_id}/fork`.
            Every field is optional. Unknown fields return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SandboxFork
    """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            body=body,
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
        )
    ).parsed
