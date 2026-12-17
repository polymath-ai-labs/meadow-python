from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.image import Image
from ...models.image_create import ImageCreate
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ImageCreate,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 600,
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
        "url": "/v1/images",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Image:
    if response.status_code == 200:
        response_200 = Image.from_dict(response.json())

        return response_200

    if response.status_code == 202:
        response_202 = Image.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Image]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ImageCreate,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 600,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Image]:
    """ Register or build an image

     Builds an image on each machine provider from Dockerfile text, or registers an
    image that already exists at a provider, so that machines can start from it
    with `image_id`, or with the image id in `image`. A build returns at once. Each provider's build
    has its own status in `builds`. Poll `GET /v1/images/{image_id}`, or pass
    `?wait=true` to hold the request until every build is `ready` or `failed`.

    The same Dockerfile text and build context always give the same image `id`
    within a project. Calling this again for an image that exists returns it with
    200 and builds nothing, so a caller that starts the same environment many times
    builds once. `name` is a label and is not part of the identity.

    If the Dockerfile copies local files (`COPY`, `ADD`), upload them first with
    `POST /v1/build-contexts` and pass the returned id as `build_context_id`.

    To register an image that already exists in your provider account, send
    `builds` instead of `dockerfile`: one entry per provider, each with
    `provider_image_ref`, a Daytona snapshot name or id, or a Modal image id
    (`im-...`). Meadow checks each one with the provider key the project's machine
    route uses for that provider, and answers 400 when the provider has no such
    image or it is not ready. Registered builds are `ready` at once and carry
    `registered: true`. The same references always give the same image `id` within
    a project, and a repeated call returns it with 200. A machine from a registered
    image runs only on the providers it names. Deleting it deletes only Meadow's
    record: Meadow did not make the provider's image, so it never deletes it. An
    E2B `provider_image_ref` with a `:tag` or `:build_id` suffix returns 403
    `feature_disabled` while `e2b-template-management` is off.

    Rules:

    - Give exactly one of `dockerfile`, `preset`, and `builds`. The Dockerfile limit is 512 KiB.
    - The `worker` preset builds an Ubuntu 24.04 recipe for Linux on amd64.
      Omit `build_context_id` with a preset.
    - Meadow rejects requests to install agents. Use your own image for agents.
    - Set `with_docker` to install Docker. Start the daemon separately.
    - `builds` cannot be combined with `dockerfile`, `preset`, `with_agents`, `with_docker`,
    `build_context_id`, `registry_auth`, `rebuild` or `build_on`.
    - `build_on` picks the providers to build on now. Left out, Meadow builds on every
      provider in the project's machine order that the account has a key for. A provider
      that is not built here builds on first use by a machine, which counts toward
      that machine's create timeout.
    - On a project with `routing.lock`, sending `build_on` returns 403.
    - A Dockerfile build on E2B is off for a new account. While it is off, a
      `build_on` that names `e2b` returns 403 `feature_disabled`, and a call without
      `build_on` builds on the other providers and skips E2B.
    - `rebuild: true` builds again and keeps the same `id`. The previous build's
      provider image is removed, unless a machine created from this image is still
      `creating`, `running`, or `terminating`.
    - `registry_auth` for an image that already exists needs `rebuild: true`: its
      builds would not use the new login. Without it the call returns 400 with
      `param` `registry_auth` and the stored login is not changed.
    - A project runs at most 4 E2B builds at once. A call that would start a
      fifth returns 429 `image_builds_busy` and records nothing.
    - Daytona does not support `registry_auth` on a build. A build that sends it
      fails on Daytona.
    - A machine from `image_id` gets the size it asks for on both providers. Daytona
      fixes resources on a snapshot, so Meadow keeps one Daytona snapshot per image
      and size, and the first machine of a new size waits for that snapshot to be
      made. See `image_id` on `POST /v1/machines`.
    - Unknown fields return 400.

    Scope: `machines`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/images?wait=true" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"name":"tools-example","dockerfile":"FROM python:3.12-slim\\nRUN pip install --no-cache-dir
    httpx==0.27.2\\n"}'
    ```

    Register a Daytona snapshot and a Modal image that already exist:

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/images" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"name":"ci-runner","builds":[{"provider":"daytona","provider_image_ref":"ci-
    runner-2026-12"},{"provider":"modal","provider_image_ref":"im-0000000000009F9F"}]}'
    ```

    Args:
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 600.
        idempotency_key (str | Unset):
        body (ImageCreate): Exactly one of `dockerfile` (build), `preset` (worker recipe), and
            `builds` (register) is required.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Image]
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
    body: ImageCreate,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 600,
    idempotency_key: str | Unset = UNSET,
) -> Error | Image | None:
    """ Register or build an image

     Builds an image on each machine provider from Dockerfile text, or registers an
    image that already exists at a provider, so that machines can start from it
    with `image_id`, or with the image id in `image`. A build returns at once. Each provider's build
    has its own status in `builds`. Poll `GET /v1/images/{image_id}`, or pass
    `?wait=true` to hold the request until every build is `ready` or `failed`.

    The same Dockerfile text and build context always give the same image `id`
    within a project. Calling this again for an image that exists returns it with
    200 and builds nothing, so a caller that starts the same environment many times
    builds once. `name` is a label and is not part of the identity.

    If the Dockerfile copies local files (`COPY`, `ADD`), upload them first with
    `POST /v1/build-contexts` and pass the returned id as `build_context_id`.

    To register an image that already exists in your provider account, send
    `builds` instead of `dockerfile`: one entry per provider, each with
    `provider_image_ref`, a Daytona snapshot name or id, or a Modal image id
    (`im-...`). Meadow checks each one with the provider key the project's machine
    route uses for that provider, and answers 400 when the provider has no such
    image or it is not ready. Registered builds are `ready` at once and carry
    `registered: true`. The same references always give the same image `id` within
    a project, and a repeated call returns it with 200. A machine from a registered
    image runs only on the providers it names. Deleting it deletes only Meadow's
    record: Meadow did not make the provider's image, so it never deletes it. An
    E2B `provider_image_ref` with a `:tag` or `:build_id` suffix returns 403
    `feature_disabled` while `e2b-template-management` is off.

    Rules:

    - Give exactly one of `dockerfile`, `preset`, and `builds`. The Dockerfile limit is 512 KiB.
    - The `worker` preset builds an Ubuntu 24.04 recipe for Linux on amd64.
      Omit `build_context_id` with a preset.
    - Meadow rejects requests to install agents. Use your own image for agents.
    - Set `with_docker` to install Docker. Start the daemon separately.
    - `builds` cannot be combined with `dockerfile`, `preset`, `with_agents`, `with_docker`,
    `build_context_id`, `registry_auth`, `rebuild` or `build_on`.
    - `build_on` picks the providers to build on now. Left out, Meadow builds on every
      provider in the project's machine order that the account has a key for. A provider
      that is not built here builds on first use by a machine, which counts toward
      that machine's create timeout.
    - On a project with `routing.lock`, sending `build_on` returns 403.
    - A Dockerfile build on E2B is off for a new account. While it is off, a
      `build_on` that names `e2b` returns 403 `feature_disabled`, and a call without
      `build_on` builds on the other providers and skips E2B.
    - `rebuild: true` builds again and keeps the same `id`. The previous build's
      provider image is removed, unless a machine created from this image is still
      `creating`, `running`, or `terminating`.
    - `registry_auth` for an image that already exists needs `rebuild: true`: its
      builds would not use the new login. Without it the call returns 400 with
      `param` `registry_auth` and the stored login is not changed.
    - A project runs at most 4 E2B builds at once. A call that would start a
      fifth returns 429 `image_builds_busy` and records nothing.
    - Daytona does not support `registry_auth` on a build. A build that sends it
      fails on Daytona.
    - A machine from `image_id` gets the size it asks for on both providers. Daytona
      fixes resources on a snapshot, so Meadow keeps one Daytona snapshot per image
      and size, and the first machine of a new size waits for that snapshot to be
      made. See `image_id` on `POST /v1/machines`.
    - Unknown fields return 400.

    Scope: `machines`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/images?wait=true" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"name":"tools-example","dockerfile":"FROM python:3.12-slim\\nRUN pip install --no-cache-dir
    httpx==0.27.2\\n"}'
    ```

    Register a Daytona snapshot and a Modal image that already exist:

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/images" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"name":"ci-runner","builds":[{"provider":"daytona","provider_image_ref":"ci-
    runner-2026-12"},{"provider":"modal","provider_image_ref":"im-0000000000009F9F"}]}'
    ```

    Args:
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 600.
        idempotency_key (str | Unset):
        body (ImageCreate): Exactly one of `dockerfile` (build), `preset` (worker recipe), and
            `builds` (register) is required.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Image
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
    body: ImageCreate,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 600,
    idempotency_key: str | Unset = UNSET,
) -> Response[Error | Image]:
    """ Register or build an image

     Builds an image on each machine provider from Dockerfile text, or registers an
    image that already exists at a provider, so that machines can start from it
    with `image_id`, or with the image id in `image`. A build returns at once. Each provider's build
    has its own status in `builds`. Poll `GET /v1/images/{image_id}`, or pass
    `?wait=true` to hold the request until every build is `ready` or `failed`.

    The same Dockerfile text and build context always give the same image `id`
    within a project. Calling this again for an image that exists returns it with
    200 and builds nothing, so a caller that starts the same environment many times
    builds once. `name` is a label and is not part of the identity.

    If the Dockerfile copies local files (`COPY`, `ADD`), upload them first with
    `POST /v1/build-contexts` and pass the returned id as `build_context_id`.

    To register an image that already exists in your provider account, send
    `builds` instead of `dockerfile`: one entry per provider, each with
    `provider_image_ref`, a Daytona snapshot name or id, or a Modal image id
    (`im-...`). Meadow checks each one with the provider key the project's machine
    route uses for that provider, and answers 400 when the provider has no such
    image or it is not ready. Registered builds are `ready` at once and carry
    `registered: true`. The same references always give the same image `id` within
    a project, and a repeated call returns it with 200. A machine from a registered
    image runs only on the providers it names. Deleting it deletes only Meadow's
    record: Meadow did not make the provider's image, so it never deletes it. An
    E2B `provider_image_ref` with a `:tag` or `:build_id` suffix returns 403
    `feature_disabled` while `e2b-template-management` is off.

    Rules:

    - Give exactly one of `dockerfile`, `preset`, and `builds`. The Dockerfile limit is 512 KiB.
    - The `worker` preset builds an Ubuntu 24.04 recipe for Linux on amd64.
      Omit `build_context_id` with a preset.
    - Meadow rejects requests to install agents. Use your own image for agents.
    - Set `with_docker` to install Docker. Start the daemon separately.
    - `builds` cannot be combined with `dockerfile`, `preset`, `with_agents`, `with_docker`,
    `build_context_id`, `registry_auth`, `rebuild` or `build_on`.
    - `build_on` picks the providers to build on now. Left out, Meadow builds on every
      provider in the project's machine order that the account has a key for. A provider
      that is not built here builds on first use by a machine, which counts toward
      that machine's create timeout.
    - On a project with `routing.lock`, sending `build_on` returns 403.
    - A Dockerfile build on E2B is off for a new account. While it is off, a
      `build_on` that names `e2b` returns 403 `feature_disabled`, and a call without
      `build_on` builds on the other providers and skips E2B.
    - `rebuild: true` builds again and keeps the same `id`. The previous build's
      provider image is removed, unless a machine created from this image is still
      `creating`, `running`, or `terminating`.
    - `registry_auth` for an image that already exists needs `rebuild: true`: its
      builds would not use the new login. Without it the call returns 400 with
      `param` `registry_auth` and the stored login is not changed.
    - A project runs at most 4 E2B builds at once. A call that would start a
      fifth returns 429 `image_builds_busy` and records nothing.
    - Daytona does not support `registry_auth` on a build. A build that sends it
      fails on Daytona.
    - A machine from `image_id` gets the size it asks for on both providers. Daytona
      fixes resources on a snapshot, so Meadow keeps one Daytona snapshot per image
      and size, and the first machine of a new size waits for that snapshot to be
      made. See `image_id` on `POST /v1/machines`.
    - Unknown fields return 400.

    Scope: `machines`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/images?wait=true" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"name":"tools-example","dockerfile":"FROM python:3.12-slim\\nRUN pip install --no-cache-dir
    httpx==0.27.2\\n"}'
    ```

    Register a Daytona snapshot and a Modal image that already exist:

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/images" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"name":"ci-runner","builds":[{"provider":"daytona","provider_image_ref":"ci-
    runner-2026-12"},{"provider":"modal","provider_image_ref":"im-0000000000009F9F"}]}'
    ```

    Args:
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 600.
        idempotency_key (str | Unset):
        body (ImageCreate): Exactly one of `dockerfile` (build), `preset` (worker recipe), and
            `builds` (register) is required.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Image]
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
    body: ImageCreate,
    wait: bool | Unset = False,
    wait_timeout_seconds: int | Unset = 600,
    idempotency_key: str | Unset = UNSET,
) -> Error | Image | None:
    """ Register or build an image

     Builds an image on each machine provider from Dockerfile text, or registers an
    image that already exists at a provider, so that machines can start from it
    with `image_id`, or with the image id in `image`. A build returns at once. Each provider's build
    has its own status in `builds`. Poll `GET /v1/images/{image_id}`, or pass
    `?wait=true` to hold the request until every build is `ready` or `failed`.

    The same Dockerfile text and build context always give the same image `id`
    within a project. Calling this again for an image that exists returns it with
    200 and builds nothing, so a caller that starts the same environment many times
    builds once. `name` is a label and is not part of the identity.

    If the Dockerfile copies local files (`COPY`, `ADD`), upload them first with
    `POST /v1/build-contexts` and pass the returned id as `build_context_id`.

    To register an image that already exists in your provider account, send
    `builds` instead of `dockerfile`: one entry per provider, each with
    `provider_image_ref`, a Daytona snapshot name or id, or a Modal image id
    (`im-...`). Meadow checks each one with the provider key the project's machine
    route uses for that provider, and answers 400 when the provider has no such
    image or it is not ready. Registered builds are `ready` at once and carry
    `registered: true`. The same references always give the same image `id` within
    a project, and a repeated call returns it with 200. A machine from a registered
    image runs only on the providers it names. Deleting it deletes only Meadow's
    record: Meadow did not make the provider's image, so it never deletes it. An
    E2B `provider_image_ref` with a `:tag` or `:build_id` suffix returns 403
    `feature_disabled` while `e2b-template-management` is off.

    Rules:

    - Give exactly one of `dockerfile`, `preset`, and `builds`. The Dockerfile limit is 512 KiB.
    - The `worker` preset builds an Ubuntu 24.04 recipe for Linux on amd64.
      Omit `build_context_id` with a preset.
    - Meadow rejects requests to install agents. Use your own image for agents.
    - Set `with_docker` to install Docker. Start the daemon separately.
    - `builds` cannot be combined with `dockerfile`, `preset`, `with_agents`, `with_docker`,
    `build_context_id`, `registry_auth`, `rebuild` or `build_on`.
    - `build_on` picks the providers to build on now. Left out, Meadow builds on every
      provider in the project's machine order that the account has a key for. A provider
      that is not built here builds on first use by a machine, which counts toward
      that machine's create timeout.
    - On a project with `routing.lock`, sending `build_on` returns 403.
    - A Dockerfile build on E2B is off for a new account. While it is off, a
      `build_on` that names `e2b` returns 403 `feature_disabled`, and a call without
      `build_on` builds on the other providers and skips E2B.
    - `rebuild: true` builds again and keeps the same `id`. The previous build's
      provider image is removed, unless a machine created from this image is still
      `creating`, `running`, or `terminating`.
    - `registry_auth` for an image that already exists needs `rebuild: true`: its
      builds would not use the new login. Without it the call returns 400 with
      `param` `registry_auth` and the stored login is not changed.
    - A project runs at most 4 E2B builds at once. A call that would start a
      fifth returns 429 `image_builds_busy` and records nothing.
    - Daytona does not support `registry_auth` on a build. A build that sends it
      fails on Daytona.
    - A machine from `image_id` gets the size it asks for on both providers. Daytona
      fixes resources on a snapshot, so Meadow keeps one Daytona snapshot per image
      and size, and the first machine of a new size waits for that snapshot to be
      made. See `image_id` on `POST /v1/machines`.
    - Unknown fields return 400.

    Scope: `machines`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/images?wait=true" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"name":"tools-example","dockerfile":"FROM python:3.12-slim\\nRUN pip install --no-cache-dir
    httpx==0.27.2\\n"}'
    ```

    Register a Daytona snapshot and a Modal image that already exist:

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/images" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"name":"ci-runner","builds":[{"provider":"daytona","provider_image_ref":"ci-
    runner-2026-12"},{"provider":"modal","provider_image_ref":"im-0000000000009F9F"}]}'
    ```

    Args:
        wait (bool | Unset):  Default: False.
        wait_timeout_seconds (int | Unset):  Default: 600.
        idempotency_key (str | Unset):
        body (ImageCreate): Exactly one of `dockerfile` (build), `preset` (worker recipe), and
            `builds` (register) is required.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Image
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
