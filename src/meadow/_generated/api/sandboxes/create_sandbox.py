from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.sandbox import Sandbox
from ...models.sandbox_batch import SandboxBatch
from ...models.sandbox_create import SandboxCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: SandboxCreate,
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
        "url": "/v1/sandboxes",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | Sandbox | SandboxBatch:
    if response.status_code == 202:

        def _parse_response_202(data: object) -> Sandbox | SandboxBatch:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_202_type_0 = Sandbox.from_dict(data)

                return response_202_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            response_202_type_1 = SandboxBatch.from_dict(data)

            return response_202_type_1

        response_202 = _parse_response_202(response.json())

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

    if response.status_code == 422:
        response_422 = Error.from_dict(response.json())

        return response_422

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
) -> Response[Error | Sandbox | SandboxBatch]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SandboxCreate,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 300,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Sandbox | SandboxBatch]:
    """ Create a sandbox

     Starts a sandbox from a registry image (`image`) or from an image you built
    (`image_id`). The call returns 202 at once with `status: creating`. Then do one
    of three things:

    - Poll `GET /v1/sandboxes/{sandbox_id}` until `status` is `running` or `failed`.
    - Add `?wait=true` to hold this request until then, for up to
      `wait_timeout_seconds`. If the wait ends first you still get 202 with
      `creating`, and the create continues.
    - Set `webhook_url` and wait for the `sandbox.running` event.

    The status code is 202 in every case, also when `wait=true` returns a sandbox
    that is `running` or `failed`. Read `status` in the body.

    **Provider choice and fallback.** Meadow tries providers in the order given by
    `provider.order`, else the project's `routing.sandboxes.order`, else `daytona`
    then `modal`. It skips providers the account has no key for. If a provider cannot
    meet the request, refuses, has no capacity, or misses
    `provider.create_timeout_seconds`, Meadow tries the next one. Each try is
    recorded in `attempts`. If every provider fails, the sandbox ends as `failed` with
    a `failure_reason`. The HTTP status stays 202 or 200, so read the sandbox body.
    A provider that failed lately on this account can be moved to the end of the
    route while it cools down (`sandbox_health` on `GET /v1/provider-keys`). An
    order you set (`provider.order`, or the project's `routing.sandboxes.order`) is
    tried as written unless its first provider answered quota exceeded or no capacity
    for this account, or failed 3 creates in a row within 10 minutes, and its
    cooldown has not ended. A route with no order moves any provider that is cooling
    down. A route with one provider is never changed. Every move is listed in
    `skipped_providers`. A provider that rejects the stored key (401 or 403) fails
    its attempt at once, the next provider is tried, and the rejection does not count
    against the provider's health.
    On a project with `routing.lock`, a request that sends `provider.order`,
    `provider.only`, `provider.allow_fallbacks`, `provider.create_timeout_seconds`
    or `provider.options` returns 403.

    **Retries.** Send `Idempotency-Key` so a retry cannot create a second sandbox.
    A retry with the same key and body returns 202 with the first sandbox and the
    header `Idempotent-Replayed: true`.

    **Rules.**

    - Send at most one of `image`, `image_id` and `snapshot_id`. With none of them, each
      provider starts its default image, as `image` describes.
    - Unknown fields return 400, and so does a known field set to `null`. The removed
      fields `model_access`, `sandbox_access`, and `provider_options` return 400. To
      let code in the sandbox call Meadow, mint a narrow key with `POST /v1/keys`
      and pass it in `env`.
    - `provider.options` is checked for every provider in the route before any is
      tried, so a bad option fails the request even when another provider could serve
      it.
    - `resources` are honoured on both providers, but the units differ and Meadow
      does not convert them: `cpu` counts virtual CPUs on Daytona and physical
      cores on Modal. On Modal `cpu` and `memory_mb` are hard limits unless you send
      `provider.options.modal.burst: true`. A size or GPU type a provider cannot
      serve skips that provider with an `unsupported` attempt that carries the
      reason. See `resources`.
    - The response does not echo `env` or `webhook_url`. Keep them on your side if
      you need them later. `image` (also for `image_id`), `timeout_seconds`,
      `idle_timeout_seconds` and `network` are returned.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes?wait=true" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -H "Idempotency-Key: $(uuidgen)" \\
      -d '{"image":"python:3.12-slim","timeout_seconds":1800}'
    ```

    Args:
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 300.
        idempotency_key (str | Unset):
        body (SandboxCreate): Send at most one of `image`, `image_id` or `snapshot_id`. With none
            of them, each
            provider starts its default image: `daytonaio/sandbox:0.11.0` on Daytona and
            `python:3.12-slim` on Modal. Unknown fields and `null` values return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Sandbox | SandboxBatch]
     """

    kwargs = _get_kwargs(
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
    *,
    client: AuthenticatedClient | Client,
    body: SandboxCreate,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 300,
    idempotency_key: str | Unset = UNSET,
) -> Error | Sandbox | SandboxBatch | None:
    """ Create a sandbox

     Starts a sandbox from a registry image (`image`) or from an image you built
    (`image_id`). The call returns 202 at once with `status: creating`. Then do one
    of three things:

    - Poll `GET /v1/sandboxes/{sandbox_id}` until `status` is `running` or `failed`.
    - Add `?wait=true` to hold this request until then, for up to
      `wait_timeout_seconds`. If the wait ends first you still get 202 with
      `creating`, and the create continues.
    - Set `webhook_url` and wait for the `sandbox.running` event.

    The status code is 202 in every case, also when `wait=true` returns a sandbox
    that is `running` or `failed`. Read `status` in the body.

    **Provider choice and fallback.** Meadow tries providers in the order given by
    `provider.order`, else the project's `routing.sandboxes.order`, else `daytona`
    then `modal`. It skips providers the account has no key for. If a provider cannot
    meet the request, refuses, has no capacity, or misses
    `provider.create_timeout_seconds`, Meadow tries the next one. Each try is
    recorded in `attempts`. If every provider fails, the sandbox ends as `failed` with
    a `failure_reason`. The HTTP status stays 202 or 200, so read the sandbox body.
    A provider that failed lately on this account can be moved to the end of the
    route while it cools down (`sandbox_health` on `GET /v1/provider-keys`). An
    order you set (`provider.order`, or the project's `routing.sandboxes.order`) is
    tried as written unless its first provider answered quota exceeded or no capacity
    for this account, or failed 3 creates in a row within 10 minutes, and its
    cooldown has not ended. A route with no order moves any provider that is cooling
    down. A route with one provider is never changed. Every move is listed in
    `skipped_providers`. A provider that rejects the stored key (401 or 403) fails
    its attempt at once, the next provider is tried, and the rejection does not count
    against the provider's health.
    On a project with `routing.lock`, a request that sends `provider.order`,
    `provider.only`, `provider.allow_fallbacks`, `provider.create_timeout_seconds`
    or `provider.options` returns 403.

    **Retries.** Send `Idempotency-Key` so a retry cannot create a second sandbox.
    A retry with the same key and body returns 202 with the first sandbox and the
    header `Idempotent-Replayed: true`.

    **Rules.**

    - Send at most one of `image`, `image_id` and `snapshot_id`. With none of them, each
      provider starts its default image, as `image` describes.
    - Unknown fields return 400, and so does a known field set to `null`. The removed
      fields `model_access`, `sandbox_access`, and `provider_options` return 400. To
      let code in the sandbox call Meadow, mint a narrow key with `POST /v1/keys`
      and pass it in `env`.
    - `provider.options` is checked for every provider in the route before any is
      tried, so a bad option fails the request even when another provider could serve
      it.
    - `resources` are honoured on both providers, but the units differ and Meadow
      does not convert them: `cpu` counts virtual CPUs on Daytona and physical
      cores on Modal. On Modal `cpu` and `memory_mb` are hard limits unless you send
      `provider.options.modal.burst: true`. A size or GPU type a provider cannot
      serve skips that provider with an `unsupported` attempt that carries the
      reason. See `resources`.
    - The response does not echo `env` or `webhook_url`. Keep them on your side if
      you need them later. `image` (also for `image_id`), `timeout_seconds`,
      `idle_timeout_seconds` and `network` are returned.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes?wait=true" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -H "Idempotency-Key: $(uuidgen)" \\
      -d '{"image":"python:3.12-slim","timeout_seconds":1800}'
    ```

    Args:
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 300.
        idempotency_key (str | Unset):
        body (SandboxCreate): Send at most one of `image`, `image_id` or `snapshot_id`. With none
            of them, each
            provider starts its default image: `daytonaio/sandbox:0.11.0` on Daytona and
            `python:3.12-slim` on Modal. Unknown fields and `null` values return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Sandbox | SandboxBatch
     """

    return sync_detailed(
        client=client,
        body=body,
        wait=wait,
        wait_timeout_seconds=wait_timeout_seconds,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SandboxCreate,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 300,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Sandbox | SandboxBatch]:
    """ Create a sandbox

     Starts a sandbox from a registry image (`image`) or from an image you built
    (`image_id`). The call returns 202 at once with `status: creating`. Then do one
    of three things:

    - Poll `GET /v1/sandboxes/{sandbox_id}` until `status` is `running` or `failed`.
    - Add `?wait=true` to hold this request until then, for up to
      `wait_timeout_seconds`. If the wait ends first you still get 202 with
      `creating`, and the create continues.
    - Set `webhook_url` and wait for the `sandbox.running` event.

    The status code is 202 in every case, also when `wait=true` returns a sandbox
    that is `running` or `failed`. Read `status` in the body.

    **Provider choice and fallback.** Meadow tries providers in the order given by
    `provider.order`, else the project's `routing.sandboxes.order`, else `daytona`
    then `modal`. It skips providers the account has no key for. If a provider cannot
    meet the request, refuses, has no capacity, or misses
    `provider.create_timeout_seconds`, Meadow tries the next one. Each try is
    recorded in `attempts`. If every provider fails, the sandbox ends as `failed` with
    a `failure_reason`. The HTTP status stays 202 or 200, so read the sandbox body.
    A provider that failed lately on this account can be moved to the end of the
    route while it cools down (`sandbox_health` on `GET /v1/provider-keys`). An
    order you set (`provider.order`, or the project's `routing.sandboxes.order`) is
    tried as written unless its first provider answered quota exceeded or no capacity
    for this account, or failed 3 creates in a row within 10 minutes, and its
    cooldown has not ended. A route with no order moves any provider that is cooling
    down. A route with one provider is never changed. Every move is listed in
    `skipped_providers`. A provider that rejects the stored key (401 or 403) fails
    its attempt at once, the next provider is tried, and the rejection does not count
    against the provider's health.
    On a project with `routing.lock`, a request that sends `provider.order`,
    `provider.only`, `provider.allow_fallbacks`, `provider.create_timeout_seconds`
    or `provider.options` returns 403.

    **Retries.** Send `Idempotency-Key` so a retry cannot create a second sandbox.
    A retry with the same key and body returns 202 with the first sandbox and the
    header `Idempotent-Replayed: true`.

    **Rules.**

    - Send at most one of `image`, `image_id` and `snapshot_id`. With none of them, each
      provider starts its default image, as `image` describes.
    - Unknown fields return 400, and so does a known field set to `null`. The removed
      fields `model_access`, `sandbox_access`, and `provider_options` return 400. To
      let code in the sandbox call Meadow, mint a narrow key with `POST /v1/keys`
      and pass it in `env`.
    - `provider.options` is checked for every provider in the route before any is
      tried, so a bad option fails the request even when another provider could serve
      it.
    - `resources` are honoured on both providers, but the units differ and Meadow
      does not convert them: `cpu` counts virtual CPUs on Daytona and physical
      cores on Modal. On Modal `cpu` and `memory_mb` are hard limits unless you send
      `provider.options.modal.burst: true`. A size or GPU type a provider cannot
      serve skips that provider with an `unsupported` attempt that carries the
      reason. See `resources`.
    - The response does not echo `env` or `webhook_url`. Keep them on your side if
      you need them later. `image` (also for `image_id`), `timeout_seconds`,
      `idle_timeout_seconds` and `network` are returned.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes?wait=true" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -H "Idempotency-Key: $(uuidgen)" \\
      -d '{"image":"python:3.12-slim","timeout_seconds":1800}'
    ```

    Args:
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 300.
        idempotency_key (str | Unset):
        body (SandboxCreate): Send at most one of `image`, `image_id` or `snapshot_id`. With none
            of them, each
            provider starts its default image: `daytonaio/sandbox:0.11.0` on Daytona and
            `python:3.12-slim` on Modal. Unknown fields and `null` values return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Sandbox | SandboxBatch]
     """

    kwargs = _get_kwargs(
        body=body,
        wait=wait,
        wait_timeout_seconds=wait_timeout_seconds,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SandboxCreate,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 300,
    idempotency_key: str | Unset = UNSET,
) -> Error | Sandbox | SandboxBatch | None:
    """ Create a sandbox

     Starts a sandbox from a registry image (`image`) or from an image you built
    (`image_id`). The call returns 202 at once with `status: creating`. Then do one
    of three things:

    - Poll `GET /v1/sandboxes/{sandbox_id}` until `status` is `running` or `failed`.
    - Add `?wait=true` to hold this request until then, for up to
      `wait_timeout_seconds`. If the wait ends first you still get 202 with
      `creating`, and the create continues.
    - Set `webhook_url` and wait for the `sandbox.running` event.

    The status code is 202 in every case, also when `wait=true` returns a sandbox
    that is `running` or `failed`. Read `status` in the body.

    **Provider choice and fallback.** Meadow tries providers in the order given by
    `provider.order`, else the project's `routing.sandboxes.order`, else `daytona`
    then `modal`. It skips providers the account has no key for. If a provider cannot
    meet the request, refuses, has no capacity, or misses
    `provider.create_timeout_seconds`, Meadow tries the next one. Each try is
    recorded in `attempts`. If every provider fails, the sandbox ends as `failed` with
    a `failure_reason`. The HTTP status stays 202 or 200, so read the sandbox body.
    A provider that failed lately on this account can be moved to the end of the
    route while it cools down (`sandbox_health` on `GET /v1/provider-keys`). An
    order you set (`provider.order`, or the project's `routing.sandboxes.order`) is
    tried as written unless its first provider answered quota exceeded or no capacity
    for this account, or failed 3 creates in a row within 10 minutes, and its
    cooldown has not ended. A route with no order moves any provider that is cooling
    down. A route with one provider is never changed. Every move is listed in
    `skipped_providers`. A provider that rejects the stored key (401 or 403) fails
    its attempt at once, the next provider is tried, and the rejection does not count
    against the provider's health.
    On a project with `routing.lock`, a request that sends `provider.order`,
    `provider.only`, `provider.allow_fallbacks`, `provider.create_timeout_seconds`
    or `provider.options` returns 403.

    **Retries.** Send `Idempotency-Key` so a retry cannot create a second sandbox.
    A retry with the same key and body returns 202 with the first sandbox and the
    header `Idempotent-Replayed: true`.

    **Rules.**

    - Send at most one of `image`, `image_id` and `snapshot_id`. With none of them, each
      provider starts its default image, as `image` describes.
    - Unknown fields return 400, and so does a known field set to `null`. The removed
      fields `model_access`, `sandbox_access`, and `provider_options` return 400. To
      let code in the sandbox call Meadow, mint a narrow key with `POST /v1/keys`
      and pass it in `env`.
    - `provider.options` is checked for every provider in the route before any is
      tried, so a bad option fails the request even when another provider could serve
      it.
    - `resources` are honoured on both providers, but the units differ and Meadow
      does not convert them: `cpu` counts virtual CPUs on Daytona and physical
      cores on Modal. On Modal `cpu` and `memory_mb` are hard limits unless you send
      `provider.options.modal.burst: true`. A size or GPU type a provider cannot
      serve skips that provider with an `unsupported` attempt that carries the
      reason. See `resources`.
    - The response does not echo `env` or `webhook_url`. Keep them on your side if
      you need them later. `image` (also for `image_id`), `timeout_seconds`,
      `idle_timeout_seconds` and `network` are returned.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes?wait=true" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -H "Idempotency-Key: $(uuidgen)" \\
      -d '{"image":"python:3.12-slim","timeout_seconds":1800}'
    ```

    Args:
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 300.
        idempotency_key (str | Unset):
        body (SandboxCreate): Send at most one of `image`, `image_id` or `snapshot_id`. With none
            of them, each
            provider starts its default image: `daytonaio/sandbox:0.11.0` on Daytona and
            `python:3.12-slim` on Modal. Unknown fields and `null` values return 400.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Sandbox | SandboxBatch
     """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            wait=wait,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
        )
    ).parsed
