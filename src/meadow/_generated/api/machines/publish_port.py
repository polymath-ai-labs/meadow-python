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
    machine_id: str,
    port: int,
    *,
    body: PortPublishRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/machines/{machine_id}/ports/{port}".format(
            machine_id=quote(str(machine_id), safe=""),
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
    machine_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
    body: PortPublishRequest,
) -> Response[Error | PortAccess]:
    """ Make a port public

     Makes a port of a running machine reachable by anyone who has its URL, with no
    header. Ports are private by default: `GET` on this path returns a URL that
    needs the headers it lists. A public port needs two things:

    - `public: true` in this request.
    - `allow_public_ports: true` on the project. It is false by default, and only
      an owner, an admin or a key with the `admin` scope sets it with
      `PATCH /v1/projects/{project_id}`. While it is false this returns 403
      `public_ports_not_allowed`.

    Rules:

    - The port must have been listed in `ports` at create (400).
    - Ports 22, 2222, 5900, 6080, 6901, 8080, 8888 and 22222 are kept for machine
      management, desktops and terminals and are never public: 400 `port_reserved`.
      A provider may refuse more ports of its own.
    - Use `ttl_seconds` for 60 to 86400 seconds of access. Meadow limits
      it to the time left on a finite machine. Use `ttl: "machine"` to match
      a finite machine's remaining lifetime, up to 86400 seconds. Choose
      at most one field. Both modes require at least 60 seconds left.
      Always-on machines refuse `ttl: "machine"`.
    - Daytona v0 Linux accepts only numeric lifetimes and defaults to 3600
      seconds. Blaxel accepts both modes. Providers that cannot expire a
      port early return 400 `unsupported` for `ttl_seconds`. Without either
      field, ports on providers other than Daytona stay public until
      `DELETE` or machine shutdown.
    - `cors_origins` lists the browser origins allowed to read the port's
      responses from another site, such as `https://app.example.com`. At most
      10, no wildcard. A provider that cannot set them returns 400 `unsupported`.
    - A provider that cannot make a port public returns 400 `unsupported`
      with `details.capability` `public_ports`.

    Meadow stores no URL or token. Each publish writes the audit event
    `machine.port.published` with the port, the provider, `ttl_seconds`,
    `expires_at` and the number of CORS origins.

    Off by default, behind the `sandbox-public-ports` feature flag. While it is
    off for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-public-ports`.

    Scope: `machines`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID/ports/3000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"public": true, "ttl_seconds": 1800}'
    ```

    Args:
        machine_id (str):
        port (int):
        body (PortPublishRequest): Make a port public. See `publishPort`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PortAccess]
     """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        port=port,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
    body: PortPublishRequest,
) -> Error | PortAccess | None:
    """ Make a port public

     Makes a port of a running machine reachable by anyone who has its URL, with no
    header. Ports are private by default: `GET` on this path returns a URL that
    needs the headers it lists. A public port needs two things:

    - `public: true` in this request.
    - `allow_public_ports: true` on the project. It is false by default, and only
      an owner, an admin or a key with the `admin` scope sets it with
      `PATCH /v1/projects/{project_id}`. While it is false this returns 403
      `public_ports_not_allowed`.

    Rules:

    - The port must have been listed in `ports` at create (400).
    - Ports 22, 2222, 5900, 6080, 6901, 8080, 8888 and 22222 are kept for machine
      management, desktops and terminals and are never public: 400 `port_reserved`.
      A provider may refuse more ports of its own.
    - Use `ttl_seconds` for 60 to 86400 seconds of access. Meadow limits
      it to the time left on a finite machine. Use `ttl: "machine"` to match
      a finite machine's remaining lifetime, up to 86400 seconds. Choose
      at most one field. Both modes require at least 60 seconds left.
      Always-on machines refuse `ttl: "machine"`.
    - Daytona v0 Linux accepts only numeric lifetimes and defaults to 3600
      seconds. Blaxel accepts both modes. Providers that cannot expire a
      port early return 400 `unsupported` for `ttl_seconds`. Without either
      field, ports on providers other than Daytona stay public until
      `DELETE` or machine shutdown.
    - `cors_origins` lists the browser origins allowed to read the port's
      responses from another site, such as `https://app.example.com`. At most
      10, no wildcard. A provider that cannot set them returns 400 `unsupported`.
    - A provider that cannot make a port public returns 400 `unsupported`
      with `details.capability` `public_ports`.

    Meadow stores no URL or token. Each publish writes the audit event
    `machine.port.published` with the port, the provider, `ttl_seconds`,
    `expires_at` and the number of CORS origins.

    Off by default, behind the `sandbox-public-ports` feature flag. While it is
    off for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-public-ports`.

    Scope: `machines`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID/ports/3000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"public": true, "ttl_seconds": 1800}'
    ```

    Args:
        machine_id (str):
        port (int):
        body (PortPublishRequest): Make a port public. See `publishPort`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | PortAccess
     """

    return sync_detailed(
        machine_id=machine_id,
        port=port,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
    body: PortPublishRequest,
) -> Response[Error | PortAccess]:
    """ Make a port public

     Makes a port of a running machine reachable by anyone who has its URL, with no
    header. Ports are private by default: `GET` on this path returns a URL that
    needs the headers it lists. A public port needs two things:

    - `public: true` in this request.
    - `allow_public_ports: true` on the project. It is false by default, and only
      an owner, an admin or a key with the `admin` scope sets it with
      `PATCH /v1/projects/{project_id}`. While it is false this returns 403
      `public_ports_not_allowed`.

    Rules:

    - The port must have been listed in `ports` at create (400).
    - Ports 22, 2222, 5900, 6080, 6901, 8080, 8888 and 22222 are kept for machine
      management, desktops and terminals and are never public: 400 `port_reserved`.
      A provider may refuse more ports of its own.
    - Use `ttl_seconds` for 60 to 86400 seconds of access. Meadow limits
      it to the time left on a finite machine. Use `ttl: "machine"` to match
      a finite machine's remaining lifetime, up to 86400 seconds. Choose
      at most one field. Both modes require at least 60 seconds left.
      Always-on machines refuse `ttl: "machine"`.
    - Daytona v0 Linux accepts only numeric lifetimes and defaults to 3600
      seconds. Blaxel accepts both modes. Providers that cannot expire a
      port early return 400 `unsupported` for `ttl_seconds`. Without either
      field, ports on providers other than Daytona stay public until
      `DELETE` or machine shutdown.
    - `cors_origins` lists the browser origins allowed to read the port's
      responses from another site, such as `https://app.example.com`. At most
      10, no wildcard. A provider that cannot set them returns 400 `unsupported`.
    - A provider that cannot make a port public returns 400 `unsupported`
      with `details.capability` `public_ports`.

    Meadow stores no URL or token. Each publish writes the audit event
    `machine.port.published` with the port, the provider, `ttl_seconds`,
    `expires_at` and the number of CORS origins.

    Off by default, behind the `sandbox-public-ports` feature flag. While it is
    off for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-public-ports`.

    Scope: `machines`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID/ports/3000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"public": true, "ttl_seconds": 1800}'
    ```

    Args:
        machine_id (str):
        port (int):
        body (PortPublishRequest): Make a port public. See `publishPort`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | PortAccess]
     """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        port=port,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    port: int,
    *,
    client: AuthenticatedClient | Client,
    body: PortPublishRequest,
) -> Error | PortAccess | None:
    """ Make a port public

     Makes a port of a running machine reachable by anyone who has its URL, with no
    header. Ports are private by default: `GET` on this path returns a URL that
    needs the headers it lists. A public port needs two things:

    - `public: true` in this request.
    - `allow_public_ports: true` on the project. It is false by default, and only
      an owner, an admin or a key with the `admin` scope sets it with
      `PATCH /v1/projects/{project_id}`. While it is false this returns 403
      `public_ports_not_allowed`.

    Rules:

    - The port must have been listed in `ports` at create (400).
    - Ports 22, 2222, 5900, 6080, 6901, 8080, 8888 and 22222 are kept for machine
      management, desktops and terminals and are never public: 400 `port_reserved`.
      A provider may refuse more ports of its own.
    - Use `ttl_seconds` for 60 to 86400 seconds of access. Meadow limits
      it to the time left on a finite machine. Use `ttl: "machine"` to match
      a finite machine's remaining lifetime, up to 86400 seconds. Choose
      at most one field. Both modes require at least 60 seconds left.
      Always-on machines refuse `ttl: "machine"`.
    - Daytona v0 Linux accepts only numeric lifetimes and defaults to 3600
      seconds. Blaxel accepts both modes. Providers that cannot expire a
      port early return 400 `unsupported` for `ttl_seconds`. Without either
      field, ports on providers other than Daytona stay public until
      `DELETE` or machine shutdown.
    - `cors_origins` lists the browser origins allowed to read the port's
      responses from another site, such as `https://app.example.com`. At most
      10, no wildcard. A provider that cannot set them returns 400 `unsupported`.
    - A provider that cannot make a port public returns 400 `unsupported`
      with `details.capability` `public_ports`.

    Meadow stores no URL or token. Each publish writes the audit event
    `machine.port.published` with the port, the provider, `ttl_seconds`,
    `expires_at` and the number of CORS origins.

    Off by default, behind the `sandbox-public-ports` feature flag. While it is
    off for your account or project, this returns 403 `feature_disabled` with
    `details.feature: sandbox-public-ports`.

    Scope: `machines`.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID/ports/3000" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"public": true, "ttl_seconds": 1800}'
    ```

    Args:
        machine_id (str):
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
            machine_id=machine_id,
            port=port,
            client=client,
            body=body,
        )
    ).parsed
