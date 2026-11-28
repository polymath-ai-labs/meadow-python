from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.sandbox import Sandbox
from ...models.sandbox_update import SandboxUpdate
from ...types import Response


def _get_kwargs(
    sandbox_id: str,
    *,
    body: SandboxUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/sandboxes/{sandbox_id}".format(
            sandbox_id=quote(str(sandbox_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Sandbox:
    if response.status_code == 200:
        response_200 = Sandbox.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = Error.from_dict(response.json())

        return response_413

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Sandbox]:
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
    body: SandboxUpdate,
) -> Response[Error | Sandbox]:
    """ Change a running sandbox's network rules

     Replaces the outbound network rules of a running sandbox. A 200 means the
    vendor accepted the rules. A change that removes access was in force when
    the call returned in every run on both vendors. On Modal, access that a
    change adds can stay blocked for some seconds after the 200 (seen: still
    blocked right after the call in 3 of 5 runs, open 15 seconds later in the
    one run checked again). Modal's call reports no moment at which the rules
    took effect, so Meadow cannot wait for it: check from inside the sandbox
    before you rely on a new allowance. A common use: create the sandbox with
    the hosts that setup needs, then narrow the rules before untrusted code
    runs.

    Rules:

    - `network` is the only field and it is required. It has the same shape and
      the same checks as `network` on create.
    - The whole rule set is replaced. A field you leave out is set to its default
      (`false` or an empty list), so `{"network": {}}` opens the network. Send
      every rule you want to keep.
    - Sending the same rules again is safe and returns 200.
    - The sandbox must be `running`. Any other status returns 409.
    - Connections that are already open may be cut when the new rules no longer
      allow them.
    - No webhook event is sent for this change.
    - A rule set the vendor hosting the sandbox cannot apply returns 400 and
      changes nothing. The message names the cause:
      - Daytona cannot combine `allow_domains` with `allow_cidrs`.
      - Modal changes rules only on a sandbox that was created with
        `allow_domains` or `allow_cidrs`. A Modal sandbox created with an open
        network or with `block_all` returns 400 for every change. A list type
        (`allow_domains` or `allow_cidrs`) can be used in a change only when the
        sandbox was created with at least one entry of that type, and opening the
        network needs both. On Modal, `block_all` in a change is applied as two
        empty allow lists.
      - A Modal sandbox created before this operation existed returns 400.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"network": {"block_all": false, "allow_domains": ["api.example.com"], "allow_cidrs": []}}'
    ```

    Args:
        sandbox_id (str):
        body (SandboxUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Sandbox]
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
    body: SandboxUpdate,
) -> Error | Sandbox | None:
    """ Change a running sandbox's network rules

     Replaces the outbound network rules of a running sandbox. A 200 means the
    vendor accepted the rules. A change that removes access was in force when
    the call returned in every run on both vendors. On Modal, access that a
    change adds can stay blocked for some seconds after the 200 (seen: still
    blocked right after the call in 3 of 5 runs, open 15 seconds later in the
    one run checked again). Modal's call reports no moment at which the rules
    took effect, so Meadow cannot wait for it: check from inside the sandbox
    before you rely on a new allowance. A common use: create the sandbox with
    the hosts that setup needs, then narrow the rules before untrusted code
    runs.

    Rules:

    - `network` is the only field and it is required. It has the same shape and
      the same checks as `network` on create.
    - The whole rule set is replaced. A field you leave out is set to its default
      (`false` or an empty list), so `{"network": {}}` opens the network. Send
      every rule you want to keep.
    - Sending the same rules again is safe and returns 200.
    - The sandbox must be `running`. Any other status returns 409.
    - Connections that are already open may be cut when the new rules no longer
      allow them.
    - No webhook event is sent for this change.
    - A rule set the vendor hosting the sandbox cannot apply returns 400 and
      changes nothing. The message names the cause:
      - Daytona cannot combine `allow_domains` with `allow_cidrs`.
      - Modal changes rules only on a sandbox that was created with
        `allow_domains` or `allow_cidrs`. A Modal sandbox created with an open
        network or with `block_all` returns 400 for every change. A list type
        (`allow_domains` or `allow_cidrs`) can be used in a change only when the
        sandbox was created with at least one entry of that type, and opening the
        network needs both. On Modal, `block_all` in a change is applied as two
        empty allow lists.
      - A Modal sandbox created before this operation existed returns 400.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"network": {"block_all": false, "allow_domains": ["api.example.com"], "allow_cidrs": []}}'
    ```

    Args:
        sandbox_id (str):
        body (SandboxUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Sandbox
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
    body: SandboxUpdate,
) -> Response[Error | Sandbox]:
    """ Change a running sandbox's network rules

     Replaces the outbound network rules of a running sandbox. A 200 means the
    vendor accepted the rules. A change that removes access was in force when
    the call returned in every run on both vendors. On Modal, access that a
    change adds can stay blocked for some seconds after the 200 (seen: still
    blocked right after the call in 3 of 5 runs, open 15 seconds later in the
    one run checked again). Modal's call reports no moment at which the rules
    took effect, so Meadow cannot wait for it: check from inside the sandbox
    before you rely on a new allowance. A common use: create the sandbox with
    the hosts that setup needs, then narrow the rules before untrusted code
    runs.

    Rules:

    - `network` is the only field and it is required. It has the same shape and
      the same checks as `network` on create.
    - The whole rule set is replaced. A field you leave out is set to its default
      (`false` or an empty list), so `{"network": {}}` opens the network. Send
      every rule you want to keep.
    - Sending the same rules again is safe and returns 200.
    - The sandbox must be `running`. Any other status returns 409.
    - Connections that are already open may be cut when the new rules no longer
      allow them.
    - No webhook event is sent for this change.
    - A rule set the vendor hosting the sandbox cannot apply returns 400 and
      changes nothing. The message names the cause:
      - Daytona cannot combine `allow_domains` with `allow_cidrs`.
      - Modal changes rules only on a sandbox that was created with
        `allow_domains` or `allow_cidrs`. A Modal sandbox created with an open
        network or with `block_all` returns 400 for every change. A list type
        (`allow_domains` or `allow_cidrs`) can be used in a change only when the
        sandbox was created with at least one entry of that type, and opening the
        network needs both. On Modal, `block_all` in a change is applied as two
        empty allow lists.
      - A Modal sandbox created before this operation existed returns 400.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"network": {"block_all": false, "allow_domains": ["api.example.com"], "allow_cidrs": []}}'
    ```

    Args:
        sandbox_id (str):
        body (SandboxUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Sandbox]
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
    body: SandboxUpdate,
) -> Error | Sandbox | None:
    """ Change a running sandbox's network rules

     Replaces the outbound network rules of a running sandbox. A 200 means the
    vendor accepted the rules. A change that removes access was in force when
    the call returned in every run on both vendors. On Modal, access that a
    change adds can stay blocked for some seconds after the 200 (seen: still
    blocked right after the call in 3 of 5 runs, open 15 seconds later in the
    one run checked again). Modal's call reports no moment at which the rules
    took effect, so Meadow cannot wait for it: check from inside the sandbox
    before you rely on a new allowance. A common use: create the sandbox with
    the hosts that setup needs, then narrow the rules before untrusted code
    runs.

    Rules:

    - `network` is the only field and it is required. It has the same shape and
      the same checks as `network` on create.
    - The whole rule set is replaced. A field you leave out is set to its default
      (`false` or an empty list), so `{"network": {}}` opens the network. Send
      every rule you want to keep.
    - Sending the same rules again is safe and returns 200.
    - The sandbox must be `running`. Any other status returns 409.
    - Connections that are already open may be cut when the new rules no longer
      allow them.
    - No webhook event is sent for this change.
    - A rule set the vendor hosting the sandbox cannot apply returns 400 and
      changes nothing. The message names the cause:
      - Daytona cannot combine `allow_domains` with `allow_cidrs`.
      - Modal changes rules only on a sandbox that was created with
        `allow_domains` or `allow_cidrs`. A Modal sandbox created with an open
        network or with `block_all` returns 400 for every change. A list type
        (`allow_domains` or `allow_cidrs`) can be used in a change only when the
        sandbox was created with at least one entry of that type, and opening the
        network needs both. On Modal, `block_all` in a change is applied as two
        empty allow lists.
      - A Modal sandbox created before this operation existed returns 400.

    Scope: `sandboxes`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/sandboxes/$SANDBOX_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"network": {"block_all": false, "allow_domains": ["api.example.com"], "allow_cidrs": []}}'
    ```

    Args:
        sandbox_id (str):
        body (SandboxUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Sandbox
     """

    return (
        await asyncio_detailed(
            sandbox_id=sandbox_id,
            client=client,
            body=body,
        )
    ).parsed
