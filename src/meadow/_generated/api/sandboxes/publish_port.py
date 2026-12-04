from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.port_access import PortAccess
from ...models.port_publish_request import PortPublishRequest
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    port: int,
    *,
    body: PortPublishRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/ports/{port}".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
            port=quote(str(port), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | PortAccess:
    if response.status_code == 200:
        response_200 = PortAccess.from_dict(response.json())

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | PortAccess]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    sandbox_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
    body: PortPublishRequest,
) -> Response[Error | PortAccess]:
    """ Make a port public

     Makes a port of a running sandbox reachable by anyone who has its URL, with no
    header. Ports are private by default: `GET` on this path returns a URL that
    needs the headers it lists. A public port needs two things:

    - `public: true` in this request.
    - `allow_public_ports: true` on the project. It is false by default, and only
      an owner, an admin or a key with the `admin` scope sets it with
      `PATCH /v1/projects/{project_id}`. While it is false this returns 403
      `public_ports_not_allowed`.

    Rules:

    - The port must have been listed in `ports` at create (400).
    - Ports 22, 2222, 5900, 6080, 6901, 8080, 8888 and 22222 are kept for sandbox
      management, desktops and terminals and are never public: 400 `port_reserved`.
      A provider may refuse more ports of its own.
    - `ttl_seconds`, from 60 to 3600, ends the public access after that many
      seconds. A provider that cannot end it on time returns 400 `unsupported`.
      Without it, a provider that gives a signed link (Daytona) ends it after
      3600 seconds, and the other providers keep the port public until you call
      `DELETE` on this path or the sandbox ends. `expires_at` says which.
    - `cors_origins` lists the browser origins allowed to read the port's
      responses from another site, such as `https://app.example.com`. At most
      10, no wildcard. A provider that cannot set them returns 400 `unsupported`.
    - A provider that cannot make a port public returns 400 `unsupported`
      with `details.capability` `public_ports`.

    Meadow stores no URL or token. Each publish writes the audit event
    `sandbox.port.published` with the port, the provider, `ttl_seconds`,
    `expires_at` and the number of CORS origins.

    Off by default, behind the `sandbox-public-ports` feature flag. While it is
    off for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-public-ports`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/ports/3000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"public": true, "ttl_seconds": 1800}'
    ```

    Args:
        sandbox_id (str):
        port (int):
        body (PortPublishRequest): Make a port public. See `publishPort`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PortAccess]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        port=port,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    sandbox_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
    body: PortPublishRequest,
) -> Error | PortAccess | None:
    """ Make a port public

     Makes a port of a running sandbox reachable by anyone who has its URL, with no
    header. Ports are private by default: `GET` on this path returns a URL that
    needs the headers it lists. A public port needs two things:

    - `public: true` in this request.
    - `allow_public_ports: true` on the project. It is false by default, and only
      an owner, an admin or a key with the `admin` scope sets it with
      `PATCH /v1/projects/{project_id}`. While it is false this returns 403
      `public_ports_not_allowed`.

    Rules:

    - The port must have been listed in `ports` at create (400).
    - Ports 22, 2222, 5900, 6080, 6901, 8080, 8888 and 22222 are kept for sandbox
      management, desktops and terminals and are never public: 400 `port_reserved`.
      A provider may refuse more ports of its own.
    - `ttl_seconds`, from 60 to 3600, ends the public access after that many
      seconds. A provider that cannot end it on time returns 400 `unsupported`.
      Without it, a provider that gives a signed link (Daytona) ends it after
      3600 seconds, and the other providers keep the port public until you call
      `DELETE` on this path or the sandbox ends. `expires_at` says which.
    - `cors_origins` lists the browser origins allowed to read the port's
      responses from another site, such as `https://app.example.com`. At most
      10, no wildcard. A provider that cannot set them returns 400 `unsupported`.
    - A provider that cannot make a port public returns 400 `unsupported`
      with `details.capability` `public_ports`.

    Meadow stores no URL or token. Each publish writes the audit event
    `sandbox.port.published` with the port, the provider, `ttl_seconds`,
    `expires_at` and the number of CORS origins.

    Off by default, behind the `sandbox-public-ports` feature flag. While it is
    off for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-public-ports`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/ports/3000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"public": true, "ttl_seconds": 1800}'
    ```

    Args:
        sandbox_id (str):
        port (int):
        body (PortPublishRequest): Make a port public. See `publishPort`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PortAccess
     """

    return sync_detailed(
        sandbox_id=sandbox_id,
        port=port,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    sandbox_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
    body: PortPublishRequest,
) -> Response[Error | PortAccess]:
    """ Make a port public

     Makes a port of a running sandbox reachable by anyone who has its URL, with no
    header. Ports are private by default: `GET` on this path returns a URL that
    needs the headers it lists. A public port needs two things:

    - `public: true` in this request.
    - `allow_public_ports: true` on the project. It is false by default, and only
      an owner, an admin or a key with the `admin` scope sets it with
      `PATCH /v1/projects/{project_id}`. While it is false this returns 403
      `public_ports_not_allowed`.

    Rules:

    - The port must have been listed in `ports` at create (400).
    - Ports 22, 2222, 5900, 6080, 6901, 8080, 8888 and 22222 are kept for sandbox
      management, desktops and terminals and are never public: 400 `port_reserved`.
      A provider may refuse more ports of its own.
    - `ttl_seconds`, from 60 to 3600, ends the public access after that many
      seconds. A provider that cannot end it on time returns 400 `unsupported`.
      Without it, a provider that gives a signed link (Daytona) ends it after
      3600 seconds, and the other providers keep the port public until you call
      `DELETE` on this path or the sandbox ends. `expires_at` says which.
    - `cors_origins` lists the browser origins allowed to read the port's
      responses from another site, such as `https://app.example.com`. At most
      10, no wildcard. A provider that cannot set them returns 400 `unsupported`.
    - A provider that cannot make a port public returns 400 `unsupported`
      with `details.capability` `public_ports`.

    Meadow stores no URL or token. Each publish writes the audit event
    `sandbox.port.published` with the port, the provider, `ttl_seconds`,
    `expires_at` and the number of CORS origins.

    Off by default, behind the `sandbox-public-ports` feature flag. While it is
    off for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-public-ports`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/ports/3000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"public": true, "ttl_seconds": 1800}'
    ```

    Args:
        sandbox_id (str):
        port (int):
        body (PortPublishRequest): Make a port public. See `publishPort`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PortAccess]
     """

    kwargs = _get_kwargs(
        sandbox_id=sandbox_id,
        port=port,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    sandbox_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
    body: PortPublishRequest,
) -> Error | PortAccess | None:
    """ Make a port public

     Makes a port of a running sandbox reachable by anyone who has its URL, with no
    header. Ports are private by default: `GET` on this path returns a URL that
    needs the headers it lists. A public port needs two things:

    - `public: true` in this request.
    - `allow_public_ports: true` on the project. It is false by default, and only
      an owner, an admin or a key with the `admin` scope sets it with
      `PATCH /v1/projects/{project_id}`. While it is false this returns 403
      `public_ports_not_allowed`.

    Rules:

    - The port must have been listed in `ports` at create (400).
    - Ports 22, 2222, 5900, 6080, 6901, 8080, 8888 and 22222 are kept for sandbox
      management, desktops and terminals and are never public: 400 `port_reserved`.
      A provider may refuse more ports of its own.
    - `ttl_seconds`, from 60 to 3600, ends the public access after that many
      seconds. A provider that cannot end it on time returns 400 `unsupported`.
      Without it, a provider that gives a signed link (Daytona) ends it after
      3600 seconds, and the other providers keep the port public until you call
      `DELETE` on this path or the sandbox ends. `expires_at` says which.
    - `cors_origins` lists the browser origins allowed to read the port's
      responses from another site, such as `https://app.example.com`. At most
      10, no wildcard. A provider that cannot set them returns 400 `unsupported`.
    - A provider that cannot make a port public returns 400 `unsupported`
      with `details.capability` `public_ports`.

    Meadow stores no URL or token. Each publish writes the audit event
    `sandbox.port.published` with the port, the provider, `ttl_seconds`,
    `expires_at` and the number of CORS origins.

    Off by default, behind the `sandbox-public-ports` feature flag. While it is
    off for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-public-ports`.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/ports/3000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"public": true, "ttl_seconds": 1800}'
    ```

    Args:
        sandbox_id (str):
        port (int):
        body (PortPublishRequest): Make a port public. See `publishPort`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PortAccess
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            port=port,
            client=client,
            body=body,
        )
    ).parsed
