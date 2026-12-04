from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.file_link import FileLink
from ...models.file_link_request import FileLinkRequest
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    *,
    body: FileLinkRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes/{sandbox_id}/files/sign".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | FileLink:
    if response.status_code == 201:
        response_201 = FileLink.from_dict(response.json())

        return response_201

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | FileLink]:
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
    body: FileLinkRequest,
) -> Response[Error | FileLink]:
    """ Get a single-use link to read or write one file

     Returns a short-lived link that reads (`operation: read`) or writes
    (`operation: write`) one file in the sandbox with no Meadow key, so a browser or
    another program can move the bytes. By default the link is Meadow's own
    (`mode: proxy`): Meadow carries the bytes and stores none of them.

    A proxy link holds a single-use `ticket` (`mdw_ftx_...`). Send it in the
    `X-Meadow-Transfer-Ticket` header to `url`: `GET` reads the file, `PUT` with the
    file as the body writes it. The ticket is accepted in that header only, never
    in the query string. The first request uses it up, whatever its answer; a
    second use returns 401. An unused ticket dies at `expires_at`, 60 to 900 seconds
    away (`ttl_seconds`, 300 by default), and never after the sandbox's own end.

    When the ticket is redeemed Meadow checks again that the key that asked for the
    link (and every key above it) is not revoked, expired or disabled, that it has
    the `sandboxes` scope and can see the sandbox (`sandbox_scope: own` included),
    and that the sandbox is running. Meadow then checks that `path` is its own
    canonical path: a path with a symbolic link in it is refused with 400, so a link
    cannot lead out of the file it names. A read needs a regular file. A transfer
    stops when it passes `max_bytes` (413), when the ticket's `expires_at` passes,
    when the key is revoked, when the sandbox stops, and after `DELETE` on this
    route, each checked every 5 seconds.

    A read answers `Content-Type: application/octet-stream`,
    `Content-Disposition: attachment`, `X-Content-Type-Options: nosniff`,
    `Referrer-Policy: no-referrer` and `Cache-Control: no-store`. A write answers
    204. Each key may mint 60 links a minute, and redeem 60 a minute; a project may
    redeem 300 a minute (429 past that, and the ticket stays unused). Meadow writes
    an audit log entry `sandbox.file_link_created` for each link and
    `sandbox.file_transfer` for each redeemed ticket, with the path and the byte
    count, and never the ticket or the file.

    `direct: true` asks for the provider's own signed link (`mode: direct`). It
    returns 403 with `param: direct` unless a project admin set the project's
    `allow_direct_signed_file_urls` to true. A direct link lasts at most 300 seconds
    and is bound to the one path and operation. It does not go through Meadow, so it
    keeps working after the Meadow key is revoked, until `expires_at`, and `DELETE`
    on this route cannot end it. When the provider cannot bind its link to the path
    and the operation, or cannot enforce `max_bytes` you sent, Meadow returns a proxy
    link instead with `direct_refused_reason` set. No provider is verified for direct
    links yet; E2B's signed envd links are built and wait for a live test.

    Off by default, behind the `sandbox-signed-file-urls` feature flag. While it is
    off for your account or project, this route and the transfer route return 403
    `feature_disabled` with `details.feature: sandbox-signed-file-urls`; a ticket is
    used up by that refusal. `DELETE` on this route stays on.

    Scope: `sandboxes`. A dashboard session cannot mint a link.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/sign" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" -H "Content-Type: application/json" \\
      -d '{"path":"/tmp/report.csv","operation":"read","ttl_seconds":120}'
    curl -sS -o report.csv "$URL" -H "X-Meadow-Transfer-Ticket: $TICKET"
    ```

    Args:
        sandbox_id (str):
        body (FileLinkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FileLink]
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
    body: FileLinkRequest,
) -> Error | FileLink | None:
    """ Get a single-use link to read or write one file

     Returns a short-lived link that reads (`operation: read`) or writes
    (`operation: write`) one file in the sandbox with no Meadow key, so a browser or
    another program can move the bytes. By default the link is Meadow's own
    (`mode: proxy`): Meadow carries the bytes and stores none of them.

    A proxy link holds a single-use `ticket` (`mdw_ftx_...`). Send it in the
    `X-Meadow-Transfer-Ticket` header to `url`: `GET` reads the file, `PUT` with the
    file as the body writes it. The ticket is accepted in that header only, never
    in the query string. The first request uses it up, whatever its answer; a
    second use returns 401. An unused ticket dies at `expires_at`, 60 to 900 seconds
    away (`ttl_seconds`, 300 by default), and never after the sandbox's own end.

    When the ticket is redeemed Meadow checks again that the key that asked for the
    link (and every key above it) is not revoked, expired or disabled, that it has
    the `sandboxes` scope and can see the sandbox (`sandbox_scope: own` included),
    and that the sandbox is running. Meadow then checks that `path` is its own
    canonical path: a path with a symbolic link in it is refused with 400, so a link
    cannot lead out of the file it names. A read needs a regular file. A transfer
    stops when it passes `max_bytes` (413), when the ticket's `expires_at` passes,
    when the key is revoked, when the sandbox stops, and after `DELETE` on this
    route, each checked every 5 seconds.

    A read answers `Content-Type: application/octet-stream`,
    `Content-Disposition: attachment`, `X-Content-Type-Options: nosniff`,
    `Referrer-Policy: no-referrer` and `Cache-Control: no-store`. A write answers
    204. Each key may mint 60 links a minute, and redeem 60 a minute; a project may
    redeem 300 a minute (429 past that, and the ticket stays unused). Meadow writes
    an audit log entry `sandbox.file_link_created` for each link and
    `sandbox.file_transfer` for each redeemed ticket, with the path and the byte
    count, and never the ticket or the file.

    `direct: true` asks for the provider's own signed link (`mode: direct`). It
    returns 403 with `param: direct` unless a project admin set the project's
    `allow_direct_signed_file_urls` to true. A direct link lasts at most 300 seconds
    and is bound to the one path and operation. It does not go through Meadow, so it
    keeps working after the Meadow key is revoked, until `expires_at`, and `DELETE`
    on this route cannot end it. When the provider cannot bind its link to the path
    and the operation, or cannot enforce `max_bytes` you sent, Meadow returns a proxy
    link instead with `direct_refused_reason` set. No provider is verified for direct
    links yet; E2B's signed envd links are built and wait for a live test.

    Off by default, behind the `sandbox-signed-file-urls` feature flag. While it is
    off for your account or project, this route and the transfer route return 403
    `feature_disabled` with `details.feature: sandbox-signed-file-urls`; a ticket is
    used up by that refusal. `DELETE` on this route stays on.

    Scope: `sandboxes`. A dashboard session cannot mint a link.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/sign" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" -H "Content-Type: application/json" \\
      -d '{"path":"/tmp/report.csv","operation":"read","ttl_seconds":120}'
    curl -sS -o report.csv "$URL" -H "X-Meadow-Transfer-Ticket: $TICKET"
    ```

    Args:
        sandbox_id (str):
        body (FileLinkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FileLink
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
    body: FileLinkRequest,
) -> Response[Error | FileLink]:
    """ Get a single-use link to read or write one file

     Returns a short-lived link that reads (`operation: read`) or writes
    (`operation: write`) one file in the sandbox with no Meadow key, so a browser or
    another program can move the bytes. By default the link is Meadow's own
    (`mode: proxy`): Meadow carries the bytes and stores none of them.

    A proxy link holds a single-use `ticket` (`mdw_ftx_...`). Send it in the
    `X-Meadow-Transfer-Ticket` header to `url`: `GET` reads the file, `PUT` with the
    file as the body writes it. The ticket is accepted in that header only, never
    in the query string. The first request uses it up, whatever its answer; a
    second use returns 401. An unused ticket dies at `expires_at`, 60 to 900 seconds
    away (`ttl_seconds`, 300 by default), and never after the sandbox's own end.

    When the ticket is redeemed Meadow checks again that the key that asked for the
    link (and every key above it) is not revoked, expired or disabled, that it has
    the `sandboxes` scope and can see the sandbox (`sandbox_scope: own` included),
    and that the sandbox is running. Meadow then checks that `path` is its own
    canonical path: a path with a symbolic link in it is refused with 400, so a link
    cannot lead out of the file it names. A read needs a regular file. A transfer
    stops when it passes `max_bytes` (413), when the ticket's `expires_at` passes,
    when the key is revoked, when the sandbox stops, and after `DELETE` on this
    route, each checked every 5 seconds.

    A read answers `Content-Type: application/octet-stream`,
    `Content-Disposition: attachment`, `X-Content-Type-Options: nosniff`,
    `Referrer-Policy: no-referrer` and `Cache-Control: no-store`. A write answers
    204. Each key may mint 60 links a minute, and redeem 60 a minute; a project may
    redeem 300 a minute (429 past that, and the ticket stays unused). Meadow writes
    an audit log entry `sandbox.file_link_created` for each link and
    `sandbox.file_transfer` for each redeemed ticket, with the path and the byte
    count, and never the ticket or the file.

    `direct: true` asks for the provider's own signed link (`mode: direct`). It
    returns 403 with `param: direct` unless a project admin set the project's
    `allow_direct_signed_file_urls` to true. A direct link lasts at most 300 seconds
    and is bound to the one path and operation. It does not go through Meadow, so it
    keeps working after the Meadow key is revoked, until `expires_at`, and `DELETE`
    on this route cannot end it. When the provider cannot bind its link to the path
    and the operation, or cannot enforce `max_bytes` you sent, Meadow returns a proxy
    link instead with `direct_refused_reason` set. No provider is verified for direct
    links yet; E2B's signed envd links are built and wait for a live test.

    Off by default, behind the `sandbox-signed-file-urls` feature flag. While it is
    off for your account or project, this route and the transfer route return 403
    `feature_disabled` with `details.feature: sandbox-signed-file-urls`; a ticket is
    used up by that refusal. `DELETE` on this route stays on.

    Scope: `sandboxes`. A dashboard session cannot mint a link.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/sign" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" -H "Content-Type: application/json" \\
      -d '{"path":"/tmp/report.csv","operation":"read","ttl_seconds":120}'
    curl -sS -o report.csv "$URL" -H "X-Meadow-Transfer-Ticket: $TICKET"
    ```

    Args:
        sandbox_id (str):
        body (FileLinkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | FileLink]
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
    body: FileLinkRequest,
) -> Error | FileLink | None:
    """ Get a single-use link to read or write one file

     Returns a short-lived link that reads (`operation: read`) or writes
    (`operation: write`) one file in the sandbox with no Meadow key, so a browser or
    another program can move the bytes. By default the link is Meadow's own
    (`mode: proxy`): Meadow carries the bytes and stores none of them.

    A proxy link holds a single-use `ticket` (`mdw_ftx_...`). Send it in the
    `X-Meadow-Transfer-Ticket` header to `url`: `GET` reads the file, `PUT` with the
    file as the body writes it. The ticket is accepted in that header only, never
    in the query string. The first request uses it up, whatever its answer; a
    second use returns 401. An unused ticket dies at `expires_at`, 60 to 900 seconds
    away (`ttl_seconds`, 300 by default), and never after the sandbox's own end.

    When the ticket is redeemed Meadow checks again that the key that asked for the
    link (and every key above it) is not revoked, expired or disabled, that it has
    the `sandboxes` scope and can see the sandbox (`sandbox_scope: own` included),
    and that the sandbox is running. Meadow then checks that `path` is its own
    canonical path: a path with a symbolic link in it is refused with 400, so a link
    cannot lead out of the file it names. A read needs a regular file. A transfer
    stops when it passes `max_bytes` (413), when the ticket's `expires_at` passes,
    when the key is revoked, when the sandbox stops, and after `DELETE` on this
    route, each checked every 5 seconds.

    A read answers `Content-Type: application/octet-stream`,
    `Content-Disposition: attachment`, `X-Content-Type-Options: nosniff`,
    `Referrer-Policy: no-referrer` and `Cache-Control: no-store`. A write answers
    204. Each key may mint 60 links a minute, and redeem 60 a minute; a project may
    redeem 300 a minute (429 past that, and the ticket stays unused). Meadow writes
    an audit log entry `sandbox.file_link_created` for each link and
    `sandbox.file_transfer` for each redeemed ticket, with the path and the byte
    count, and never the ticket or the file.

    `direct: true` asks for the provider's own signed link (`mode: direct`). It
    returns 403 with `param: direct` unless a project admin set the project's
    `allow_direct_signed_file_urls` to true. A direct link lasts at most 300 seconds
    and is bound to the one path and operation. It does not go through Meadow, so it
    keeps working after the Meadow key is revoked, until `expires_at`, and `DELETE`
    on this route cannot end it. When the provider cannot bind its link to the path
    and the operation, or cannot enforce `max_bytes` you sent, Meadow returns a proxy
    link instead with `direct_refused_reason` set. No provider is verified for direct
    links yet; E2B's signed envd links are built and wait for a live test.

    Off by default, behind the `sandbox-signed-file-urls` feature flag. While it is
    off for your account or project, this route and the transfer route return 403
    `feature_disabled` with `details.feature: sandbox-signed-file-urls`; a ticket is
    used up by that refusal. `DELETE` on this route stays on.

    Scope: `sandboxes`. A dashboard session cannot mint a link.

    ```bash
    curl -sS -X POST "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID/files/sign" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" -H "Content-Type: application/json" \\
      -d '{"path":"/tmp/report.csv","operation":"read","ttl_seconds":120}'
    curl -sS -o report.csv "$URL" -H "X-Meadow-Transfer-Ticket: $TICKET"
    ```

    Args:
        sandbox_id (str):
        body (FileLinkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | FileLink
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            body=body,
        )
    ).parsed
