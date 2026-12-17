from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.machine import Machine
from ...models.machine_update import MachineUpdate
from ...types import Response


def _get_kwargs(
    machine_id: str,
    *,
    body: MachineUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/machines/{machine_id}".format(
            machine_id=quote(str(machine_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Error | Machine:
    if response.status_code == 200:
        response_200 = Machine.from_dict(response.json())

        return response_200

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Error | Machine]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineUpdate,
) -> Response[Error | Machine]:
    """ Change a machine's network rules, lifetime, idle timeout, labels, default environment, or size

     Changes one thing about a machine: its outbound network rules
    (`network`), its lifetime (`timeout_seconds`), its idle timeout
    (`idle_timeout_seconds`), its labels (`labels`), its default environment
    (`env`), its size (`resources`), or its Daytona secrets
    (`provider_secrets`). Send exactly one. Sending more than one in a single
    body returns 400 `body_invalid` and changes nothing.

    ### Size

    `resources` sets a new size for a running or paused machine. A field left
    out keeps its value, and the same size again changes nothing and returns
    200, so a retried call is safe. Behind the `sandbox-resize` feature flag:
    while it is off for the account, a body with `resources` returns 403
    `feature_disabled`. No provider lists a resize capability in `GET
    /v1/providers` until a live test has passed.

    - Vercel: only a machine created with `capabilities: ["pause"]`. The new
      vCPUs apply at its next session, after a pause and resume. `disk_mb`
      cannot change.
    - InstaBox: `cpu` and `memory_mb` change only while the machine is paused
      (created with `pause`, not `memory_pause`) and apply at its resume.
      `disk_mb` grows the `/data` disk of a running machine now; it never
      shrinks. Send the two kinds in separate calls.
    - Boat: send `resources` on `POST /v1/machines/{machine_id}/resume` or
      `/fork`. `PATCH` returns 400 `unsupported`.
    - Other providers, a GPU machine, and an always-on machine return 400.
    - Before Meadow asks the provider, it holds the new size's list rate
      against the dollar `limit` of the key that created the machine, every key
      above it, the key that sends the call and the keys above it, and every
      hard budget. When it does not fit, the call returns 402 and nothing
      changes. A key with a limit, or a project with a hard budget, gets 403
      `key_spend_price_unknown` for a size Meadow has no list price for.
    - No provider bill has yet confirmed when a new size starts to bill. Until
      one does, Meadow holds and charges the larger rate for the machine's
      whole run, from its start. A smaller size never lowers the hold or the
      charge.
    - A provider that refuses returns an error and Meadow gives the added hold
      back. When the provider's answer is unclear (a timeout or a server
      error), the call returns 502, `resources` stays as it was, and Meadow
      keeps holding the larger rate until the machine ends. Send the same
      request again: it does not hold twice.
    - A key minted into a machine cannot resize any machine: 403.
    - At most 20 resizes that grow the hold per machine per hour; more return
      429.
    - Each resize writes the audit event `machine.resized` with the old and new
      size.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"resources": {"disk_mb": 40960}}'
    ```

    ### Labels

    Replaces the caller's labels on a running machine at both Meadow and the
    provider (Modal, Daytona Linux, Vercel, Blaxel). Meadow's own management
    labels or tags are preserved. Sending an empty object (`{}`) clears all
    caller labels. While the `sandbox-labels` feature is off for the account,
    a body with `labels` returns 403 `feature_disabled`. Providers that do
    not support runtime label updates, or labels that exceed the provider's
    tag limits, return 400 `unsupported` and leave stored labels unchanged.

    ### Default environment

    `env` updates the default environment variables inherited by future
    commands, sessions, and PTYs started in the machine. Already-running
    processes keep their existing environment. Send `set` (variables to add
    or overwrite), `unset` (variable names to remove before applying `set`),
    or both. Names must be valid shell variable names and cannot start with
    `MEADOW_`. Supported on Daytona Linux; other providers return 400
    `unsupported`. Behind the `sandbox-default-env-update` feature flag.

    ### Idle timeout

    `idle_timeout_seconds` sets the machine's idle timeout, and `null` turns
    it off. Leaving it out changes nothing.

    - Send `null` or an integer from 1 to 2147483647. 0, a negative number or
      any other value returns 400 `parameter_invalid`.
    - The machine must be `running` or `paused`. Any other status returns 409.
      A running machine whose old idle deadline has passed but that Meadow
      has not ended yet can still change it, so turning the timeout off can
      keep the machine.
    - It works for always-on and standard machines. It changes no hold,
      charge, `timeout_seconds` or `expires_at`.
    - Setting a timeout on a running machine restarts its idle count from
      the change. A paused machine's count restarts when it resumes.
    - A command, stream or file transfer that is running keeps the machine
      active, and checks the new timeout within 15 seconds.
    - Sending the value the machine already has changes nothing and returns
      200.
    - A key minted into a machine (`machine_access`, `model_access`, or an
      `agent`'s key) returns 403: code in a machine cannot change any
      machine's idle timeout, its own included.
    - Each change writes the audit event `machine.idle_timeout_updated` with
      `old_idle_timeout_seconds` and `new_idle_timeout_seconds`. No webhook
      event is sent.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"idle_timeout_seconds": null}'
    ```

    ### Lifetime

    `timeout_seconds` is the machine's new total lifetime in seconds,
    counted from `started_at`, not an amount to add. The new `expires_at` is
    `started_at` plus `timeout_seconds`. Sending the same value again changes
    nothing and returns 200, so a retried call is safe. The machine needs the
    `extend_lifetime` capability, which `GET /v1/providers` lists per
    configuration and the machine's `capabilities` shows.

    - It can only grow. A value below the current `timeout_seconds` returns
      400. To end a machine sooner, delete it.
    - At most 86400 seconds (24 hours) from the start, as on create. For
      longer, create the machine with `capabilities: ["always_on"]`.
    - Before Meadow asks the provider, it holds the added time at the rate it
      held at create, against the dollar `limit` of the key that created the
      machine, every key above it and every hard budget. When the added time
      does not fit, the call returns 402 and the machine keeps its
      `expires_at`.
    - The key that created the machine carries the hold. When the API would
      refuse that key (revoked, expired, disabled, or its account disabled),
      the call returns 403.
    - The added time must also fit the dollar `limit` of the key that sends
      the call and every key above it, or the call returns 402. The key that
      created the machine is charged.
    - A key minted into a machine (`machine_access`, `model_access`, or an
      `agent`'s key) cannot extend any machine, its own included: 403
      `machine_key_cannot_extend`.
    - A provider that refuses returns an error and Meadow gives the added
      hold back. When the provider's answer is unclear (a timeout or a server
      error), Meadow reads the provider's end time. If the provider cannot
      say, the call returns 502, `expires_at` stays as it was, and Meadow
      keeps holding the added time until the machine ends. Send the same
      `timeout_seconds` again: it does not hold the time twice.
    - A key minted for the machine (`machine_access`, `model_access`, or the
      one an `agent` gets) still expires at the old `expires_at`. An extend
      does not extend it.
    - `idle_timeout_seconds` and `max_egress_gb` do not change.
    - An always-on machine returns 400: it has no end to extend. A paused
      machine returns 409: resume it first.
    - At most 20 extends per machine per hour; more return 429.
    - A provider that cannot extend (Modal, InstaBox, Prime Intellect)
      returns 400 `unsupported`.
    - Each extend writes the audit event `machine.extended` with the old and
      new `timeout_seconds` and `expires_at`. No webhook event is sent.
    - While the `sandbox-extend-lifetime` feature is off for the account, a
      body with `timeout_seconds` returns 403 `feature_disabled`.
    - A `network` change may send `deny_domains` and `deny_cidrs`. It cannot
      send `dns_servers` or `inbound_allow_cidrs` (400), and keeps the ones
      set at create. While the `sandbox-network-rules-v2` feature is off for
      the account, a change with a deny list returns 403 `feature_disabled`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"timeout_seconds": 7200}'
    ```

    ### Network rules

    Replaces the outbound network rules of a running machine. A 200 means the
    provider accepted the rules. A change that removes access was in force when
    the call returned in every run on both providers. On Modal, access that a
    change adds can stay blocked for some seconds after the 200 (seen: still
    blocked right after the call in 3 of 5 runs, open 15 seconds later in the
    one run checked again). Modal's call reports no moment at which the rules
    took effect, so Meadow cannot wait for it: check from inside the machine
    before you rely on a new allowance. A common use: create the machine with
    the hosts that setup needs, then narrow the rules before untrusted code
    runs.

    Rules:

    - `network` has the same shape and the same checks as `network` on
      create.
    - The whole rule set is replaced. A field you leave out is set to its default
      (`false` or an empty list), so `{"network": {}}` opens the network. Send
      every rule you want to keep.
    - Sending the same rules again is safe and returns 200.
    - The machine must be `running`. Any other status returns 409.
    - Connections that are already open may be cut when the new rules no longer
      allow them.
    - No webhook event is sent for this change.
    - A rule set the provider hosting the machine cannot apply returns 400 and
      changes nothing. The message names the cause:
      - Daytona cannot combine `allow_domains` with `allow_cidrs`.
      - Modal changes rules only on a machine that was created with
        `allow_domains` or `allow_cidrs`. A Modal machine created with an open
        network or with `block_all` returns 400 for every change. A list type
        (`allow_domains` or `allow_cidrs`) can be used in a change only when the
        machine was created with at least one entry of that type, and opening the
        network needs both. On Modal, `block_all` in a change is applied as two
        empty allow lists.
      - A Modal machine created before this operation existed returns 400.
    - A machine created with `egress_secrets`, or with `provider.options.e2b.secrets`,
      returns 400: the provider would drop the secrets' header rules. On E2B, while
      the `sandbox-egress-secrets-extras` flag is on, the change is made and the
      header rules are sent again, each with the header and hosts it had at create.
      Then the caller needs what a create naming the same secrets needs: the
      `egress_secrets` scope, and for an API key each secret's `keys_may_use`, else
      403 or 400. An egress secret replaced or deleted since the create returns 400.
      A named E2B secret the key's `allowed_provider_secrets` no longer lists returns
      403 `provider_secret_not_allowed`. The new rules must still let the machine
      reach every secret's hosts: `block_all`, `allow_cidrs` with no
      `allow_domains`, and `allow_domains` that leaves out a host return 400.

    Scope: `machines`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"network": {"block_all": false, "allow_domains": ["api.example.com"], "allow_cidrs": []}}'
    ```

    Args:
        machine_id (str):
        body (MachineUpdate): Send exactly one of `network`, `timeout_seconds`,
            `extend_by_seconds`, `idle_timeout_seconds`, `labels`, `env`, `resources`, or
            `provider_secrets`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Machine]
     """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineUpdate,
) -> Error | Machine | None:
    """ Change a machine's network rules, lifetime, idle timeout, labels, default environment, or size

     Changes one thing about a machine: its outbound network rules
    (`network`), its lifetime (`timeout_seconds`), its idle timeout
    (`idle_timeout_seconds`), its labels (`labels`), its default environment
    (`env`), its size (`resources`), or its Daytona secrets
    (`provider_secrets`). Send exactly one. Sending more than one in a single
    body returns 400 `body_invalid` and changes nothing.

    ### Size

    `resources` sets a new size for a running or paused machine. A field left
    out keeps its value, and the same size again changes nothing and returns
    200, so a retried call is safe. Behind the `sandbox-resize` feature flag:
    while it is off for the account, a body with `resources` returns 403
    `feature_disabled`. No provider lists a resize capability in `GET
    /v1/providers` until a live test has passed.

    - Vercel: only a machine created with `capabilities: ["pause"]`. The new
      vCPUs apply at its next session, after a pause and resume. `disk_mb`
      cannot change.
    - InstaBox: `cpu` and `memory_mb` change only while the machine is paused
      (created with `pause`, not `memory_pause`) and apply at its resume.
      `disk_mb` grows the `/data` disk of a running machine now; it never
      shrinks. Send the two kinds in separate calls.
    - Boat: send `resources` on `POST /v1/machines/{machine_id}/resume` or
      `/fork`. `PATCH` returns 400 `unsupported`.
    - Other providers, a GPU machine, and an always-on machine return 400.
    - Before Meadow asks the provider, it holds the new size's list rate
      against the dollar `limit` of the key that created the machine, every key
      above it, the key that sends the call and the keys above it, and every
      hard budget. When it does not fit, the call returns 402 and nothing
      changes. A key with a limit, or a project with a hard budget, gets 403
      `key_spend_price_unknown` for a size Meadow has no list price for.
    - No provider bill has yet confirmed when a new size starts to bill. Until
      one does, Meadow holds and charges the larger rate for the machine's
      whole run, from its start. A smaller size never lowers the hold or the
      charge.
    - A provider that refuses returns an error and Meadow gives the added hold
      back. When the provider's answer is unclear (a timeout or a server
      error), the call returns 502, `resources` stays as it was, and Meadow
      keeps holding the larger rate until the machine ends. Send the same
      request again: it does not hold twice.
    - A key minted into a machine cannot resize any machine: 403.
    - At most 20 resizes that grow the hold per machine per hour; more return
      429.
    - Each resize writes the audit event `machine.resized` with the old and new
      size.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"resources": {"disk_mb": 40960}}'
    ```

    ### Labels

    Replaces the caller's labels on a running machine at both Meadow and the
    provider (Modal, Daytona Linux, Vercel, Blaxel). Meadow's own management
    labels or tags are preserved. Sending an empty object (`{}`) clears all
    caller labels. While the `sandbox-labels` feature is off for the account,
    a body with `labels` returns 403 `feature_disabled`. Providers that do
    not support runtime label updates, or labels that exceed the provider's
    tag limits, return 400 `unsupported` and leave stored labels unchanged.

    ### Default environment

    `env` updates the default environment variables inherited by future
    commands, sessions, and PTYs started in the machine. Already-running
    processes keep their existing environment. Send `set` (variables to add
    or overwrite), `unset` (variable names to remove before applying `set`),
    or both. Names must be valid shell variable names and cannot start with
    `MEADOW_`. Supported on Daytona Linux; other providers return 400
    `unsupported`. Behind the `sandbox-default-env-update` feature flag.

    ### Idle timeout

    `idle_timeout_seconds` sets the machine's idle timeout, and `null` turns
    it off. Leaving it out changes nothing.

    - Send `null` or an integer from 1 to 2147483647. 0, a negative number or
      any other value returns 400 `parameter_invalid`.
    - The machine must be `running` or `paused`. Any other status returns 409.
      A running machine whose old idle deadline has passed but that Meadow
      has not ended yet can still change it, so turning the timeout off can
      keep the machine.
    - It works for always-on and standard machines. It changes no hold,
      charge, `timeout_seconds` or `expires_at`.
    - Setting a timeout on a running machine restarts its idle count from
      the change. A paused machine's count restarts when it resumes.
    - A command, stream or file transfer that is running keeps the machine
      active, and checks the new timeout within 15 seconds.
    - Sending the value the machine already has changes nothing and returns
      200.
    - A key minted into a machine (`machine_access`, `model_access`, or an
      `agent`'s key) returns 403: code in a machine cannot change any
      machine's idle timeout, its own included.
    - Each change writes the audit event `machine.idle_timeout_updated` with
      `old_idle_timeout_seconds` and `new_idle_timeout_seconds`. No webhook
      event is sent.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"idle_timeout_seconds": null}'
    ```

    ### Lifetime

    `timeout_seconds` is the machine's new total lifetime in seconds,
    counted from `started_at`, not an amount to add. The new `expires_at` is
    `started_at` plus `timeout_seconds`. Sending the same value again changes
    nothing and returns 200, so a retried call is safe. The machine needs the
    `extend_lifetime` capability, which `GET /v1/providers` lists per
    configuration and the machine's `capabilities` shows.

    - It can only grow. A value below the current `timeout_seconds` returns
      400. To end a machine sooner, delete it.
    - At most 86400 seconds (24 hours) from the start, as on create. For
      longer, create the machine with `capabilities: ["always_on"]`.
    - Before Meadow asks the provider, it holds the added time at the rate it
      held at create, against the dollar `limit` of the key that created the
      machine, every key above it and every hard budget. When the added time
      does not fit, the call returns 402 and the machine keeps its
      `expires_at`.
    - The key that created the machine carries the hold. When the API would
      refuse that key (revoked, expired, disabled, or its account disabled),
      the call returns 403.
    - The added time must also fit the dollar `limit` of the key that sends
      the call and every key above it, or the call returns 402. The key that
      created the machine is charged.
    - A key minted into a machine (`machine_access`, `model_access`, or an
      `agent`'s key) cannot extend any machine, its own included: 403
      `machine_key_cannot_extend`.
    - A provider that refuses returns an error and Meadow gives the added
      hold back. When the provider's answer is unclear (a timeout or a server
      error), Meadow reads the provider's end time. If the provider cannot
      say, the call returns 502, `expires_at` stays as it was, and Meadow
      keeps holding the added time until the machine ends. Send the same
      `timeout_seconds` again: it does not hold the time twice.
    - A key minted for the machine (`machine_access`, `model_access`, or the
      one an `agent` gets) still expires at the old `expires_at`. An extend
      does not extend it.
    - `idle_timeout_seconds` and `max_egress_gb` do not change.
    - An always-on machine returns 400: it has no end to extend. A paused
      machine returns 409: resume it first.
    - At most 20 extends per machine per hour; more return 429.
    - A provider that cannot extend (Modal, InstaBox, Prime Intellect)
      returns 400 `unsupported`.
    - Each extend writes the audit event `machine.extended` with the old and
      new `timeout_seconds` and `expires_at`. No webhook event is sent.
    - While the `sandbox-extend-lifetime` feature is off for the account, a
      body with `timeout_seconds` returns 403 `feature_disabled`.
    - A `network` change may send `deny_domains` and `deny_cidrs`. It cannot
      send `dns_servers` or `inbound_allow_cidrs` (400), and keeps the ones
      set at create. While the `sandbox-network-rules-v2` feature is off for
      the account, a change with a deny list returns 403 `feature_disabled`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"timeout_seconds": 7200}'
    ```

    ### Network rules

    Replaces the outbound network rules of a running machine. A 200 means the
    provider accepted the rules. A change that removes access was in force when
    the call returned in every run on both providers. On Modal, access that a
    change adds can stay blocked for some seconds after the 200 (seen: still
    blocked right after the call in 3 of 5 runs, open 15 seconds later in the
    one run checked again). Modal's call reports no moment at which the rules
    took effect, so Meadow cannot wait for it: check from inside the machine
    before you rely on a new allowance. A common use: create the machine with
    the hosts that setup needs, then narrow the rules before untrusted code
    runs.

    Rules:

    - `network` has the same shape and the same checks as `network` on
      create.
    - The whole rule set is replaced. A field you leave out is set to its default
      (`false` or an empty list), so `{"network": {}}` opens the network. Send
      every rule you want to keep.
    - Sending the same rules again is safe and returns 200.
    - The machine must be `running`. Any other status returns 409.
    - Connections that are already open may be cut when the new rules no longer
      allow them.
    - No webhook event is sent for this change.
    - A rule set the provider hosting the machine cannot apply returns 400 and
      changes nothing. The message names the cause:
      - Daytona cannot combine `allow_domains` with `allow_cidrs`.
      - Modal changes rules only on a machine that was created with
        `allow_domains` or `allow_cidrs`. A Modal machine created with an open
        network or with `block_all` returns 400 for every change. A list type
        (`allow_domains` or `allow_cidrs`) can be used in a change only when the
        machine was created with at least one entry of that type, and opening the
        network needs both. On Modal, `block_all` in a change is applied as two
        empty allow lists.
      - A Modal machine created before this operation existed returns 400.
    - A machine created with `egress_secrets`, or with `provider.options.e2b.secrets`,
      returns 400: the provider would drop the secrets' header rules. On E2B, while
      the `sandbox-egress-secrets-extras` flag is on, the change is made and the
      header rules are sent again, each with the header and hosts it had at create.
      Then the caller needs what a create naming the same secrets needs: the
      `egress_secrets` scope, and for an API key each secret's `keys_may_use`, else
      403 or 400. An egress secret replaced or deleted since the create returns 400.
      A named E2B secret the key's `allowed_provider_secrets` no longer lists returns
      403 `provider_secret_not_allowed`. The new rules must still let the machine
      reach every secret's hosts: `block_all`, `allow_cidrs` with no
      `allow_domains`, and `allow_domains` that leaves out a host return 400.

    Scope: `machines`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"network": {"block_all": false, "allow_domains": ["api.example.com"], "allow_cidrs": []}}'
    ```

    Args:
        machine_id (str):
        body (MachineUpdate): Send exactly one of `network`, `timeout_seconds`,
            `extend_by_seconds`, `idle_timeout_seconds`, `labels`, `env`, `resources`, or
            `provider_secrets`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Machine
     """

    return sync_detailed(
        machine_id=machine_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineUpdate,
) -> Response[Error | Machine]:
    """ Change a machine's network rules, lifetime, idle timeout, labels, default environment, or size

     Changes one thing about a machine: its outbound network rules
    (`network`), its lifetime (`timeout_seconds`), its idle timeout
    (`idle_timeout_seconds`), its labels (`labels`), its default environment
    (`env`), its size (`resources`), or its Daytona secrets
    (`provider_secrets`). Send exactly one. Sending more than one in a single
    body returns 400 `body_invalid` and changes nothing.

    ### Size

    `resources` sets a new size for a running or paused machine. A field left
    out keeps its value, and the same size again changes nothing and returns
    200, so a retried call is safe. Behind the `sandbox-resize` feature flag:
    while it is off for the account, a body with `resources` returns 403
    `feature_disabled`. No provider lists a resize capability in `GET
    /v1/providers` until a live test has passed.

    - Vercel: only a machine created with `capabilities: ["pause"]`. The new
      vCPUs apply at its next session, after a pause and resume. `disk_mb`
      cannot change.
    - InstaBox: `cpu` and `memory_mb` change only while the machine is paused
      (created with `pause`, not `memory_pause`) and apply at its resume.
      `disk_mb` grows the `/data` disk of a running machine now; it never
      shrinks. Send the two kinds in separate calls.
    - Boat: send `resources` on `POST /v1/machines/{machine_id}/resume` or
      `/fork`. `PATCH` returns 400 `unsupported`.
    - Other providers, a GPU machine, and an always-on machine return 400.
    - Before Meadow asks the provider, it holds the new size's list rate
      against the dollar `limit` of the key that created the machine, every key
      above it, the key that sends the call and the keys above it, and every
      hard budget. When it does not fit, the call returns 402 and nothing
      changes. A key with a limit, or a project with a hard budget, gets 403
      `key_spend_price_unknown` for a size Meadow has no list price for.
    - No provider bill has yet confirmed when a new size starts to bill. Until
      one does, Meadow holds and charges the larger rate for the machine's
      whole run, from its start. A smaller size never lowers the hold or the
      charge.
    - A provider that refuses returns an error and Meadow gives the added hold
      back. When the provider's answer is unclear (a timeout or a server
      error), the call returns 502, `resources` stays as it was, and Meadow
      keeps holding the larger rate until the machine ends. Send the same
      request again: it does not hold twice.
    - A key minted into a machine cannot resize any machine: 403.
    - At most 20 resizes that grow the hold per machine per hour; more return
      429.
    - Each resize writes the audit event `machine.resized` with the old and new
      size.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"resources": {"disk_mb": 40960}}'
    ```

    ### Labels

    Replaces the caller's labels on a running machine at both Meadow and the
    provider (Modal, Daytona Linux, Vercel, Blaxel). Meadow's own management
    labels or tags are preserved. Sending an empty object (`{}`) clears all
    caller labels. While the `sandbox-labels` feature is off for the account,
    a body with `labels` returns 403 `feature_disabled`. Providers that do
    not support runtime label updates, or labels that exceed the provider's
    tag limits, return 400 `unsupported` and leave stored labels unchanged.

    ### Default environment

    `env` updates the default environment variables inherited by future
    commands, sessions, and PTYs started in the machine. Already-running
    processes keep their existing environment. Send `set` (variables to add
    or overwrite), `unset` (variable names to remove before applying `set`),
    or both. Names must be valid shell variable names and cannot start with
    `MEADOW_`. Supported on Daytona Linux; other providers return 400
    `unsupported`. Behind the `sandbox-default-env-update` feature flag.

    ### Idle timeout

    `idle_timeout_seconds` sets the machine's idle timeout, and `null` turns
    it off. Leaving it out changes nothing.

    - Send `null` or an integer from 1 to 2147483647. 0, a negative number or
      any other value returns 400 `parameter_invalid`.
    - The machine must be `running` or `paused`. Any other status returns 409.
      A running machine whose old idle deadline has passed but that Meadow
      has not ended yet can still change it, so turning the timeout off can
      keep the machine.
    - It works for always-on and standard machines. It changes no hold,
      charge, `timeout_seconds` or `expires_at`.
    - Setting a timeout on a running machine restarts its idle count from
      the change. A paused machine's count restarts when it resumes.
    - A command, stream or file transfer that is running keeps the machine
      active, and checks the new timeout within 15 seconds.
    - Sending the value the machine already has changes nothing and returns
      200.
    - A key minted into a machine (`machine_access`, `model_access`, or an
      `agent`'s key) returns 403: code in a machine cannot change any
      machine's idle timeout, its own included.
    - Each change writes the audit event `machine.idle_timeout_updated` with
      `old_idle_timeout_seconds` and `new_idle_timeout_seconds`. No webhook
      event is sent.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"idle_timeout_seconds": null}'
    ```

    ### Lifetime

    `timeout_seconds` is the machine's new total lifetime in seconds,
    counted from `started_at`, not an amount to add. The new `expires_at` is
    `started_at` plus `timeout_seconds`. Sending the same value again changes
    nothing and returns 200, so a retried call is safe. The machine needs the
    `extend_lifetime` capability, which `GET /v1/providers` lists per
    configuration and the machine's `capabilities` shows.

    - It can only grow. A value below the current `timeout_seconds` returns
      400. To end a machine sooner, delete it.
    - At most 86400 seconds (24 hours) from the start, as on create. For
      longer, create the machine with `capabilities: ["always_on"]`.
    - Before Meadow asks the provider, it holds the added time at the rate it
      held at create, against the dollar `limit` of the key that created the
      machine, every key above it and every hard budget. When the added time
      does not fit, the call returns 402 and the machine keeps its
      `expires_at`.
    - The key that created the machine carries the hold. When the API would
      refuse that key (revoked, expired, disabled, or its account disabled),
      the call returns 403.
    - The added time must also fit the dollar `limit` of the key that sends
      the call and every key above it, or the call returns 402. The key that
      created the machine is charged.
    - A key minted into a machine (`machine_access`, `model_access`, or an
      `agent`'s key) cannot extend any machine, its own included: 403
      `machine_key_cannot_extend`.
    - A provider that refuses returns an error and Meadow gives the added
      hold back. When the provider's answer is unclear (a timeout or a server
      error), Meadow reads the provider's end time. If the provider cannot
      say, the call returns 502, `expires_at` stays as it was, and Meadow
      keeps holding the added time until the machine ends. Send the same
      `timeout_seconds` again: it does not hold the time twice.
    - A key minted for the machine (`machine_access`, `model_access`, or the
      one an `agent` gets) still expires at the old `expires_at`. An extend
      does not extend it.
    - `idle_timeout_seconds` and `max_egress_gb` do not change.
    - An always-on machine returns 400: it has no end to extend. A paused
      machine returns 409: resume it first.
    - At most 20 extends per machine per hour; more return 429.
    - A provider that cannot extend (Modal, InstaBox, Prime Intellect)
      returns 400 `unsupported`.
    - Each extend writes the audit event `machine.extended` with the old and
      new `timeout_seconds` and `expires_at`. No webhook event is sent.
    - While the `sandbox-extend-lifetime` feature is off for the account, a
      body with `timeout_seconds` returns 403 `feature_disabled`.
    - A `network` change may send `deny_domains` and `deny_cidrs`. It cannot
      send `dns_servers` or `inbound_allow_cidrs` (400), and keeps the ones
      set at create. While the `sandbox-network-rules-v2` feature is off for
      the account, a change with a deny list returns 403 `feature_disabled`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"timeout_seconds": 7200}'
    ```

    ### Network rules

    Replaces the outbound network rules of a running machine. A 200 means the
    provider accepted the rules. A change that removes access was in force when
    the call returned in every run on both providers. On Modal, access that a
    change adds can stay blocked for some seconds after the 200 (seen: still
    blocked right after the call in 3 of 5 runs, open 15 seconds later in the
    one run checked again). Modal's call reports no moment at which the rules
    took effect, so Meadow cannot wait for it: check from inside the machine
    before you rely on a new allowance. A common use: create the machine with
    the hosts that setup needs, then narrow the rules before untrusted code
    runs.

    Rules:

    - `network` has the same shape and the same checks as `network` on
      create.
    - The whole rule set is replaced. A field you leave out is set to its default
      (`false` or an empty list), so `{"network": {}}` opens the network. Send
      every rule you want to keep.
    - Sending the same rules again is safe and returns 200.
    - The machine must be `running`. Any other status returns 409.
    - Connections that are already open may be cut when the new rules no longer
      allow them.
    - No webhook event is sent for this change.
    - A rule set the provider hosting the machine cannot apply returns 400 and
      changes nothing. The message names the cause:
      - Daytona cannot combine `allow_domains` with `allow_cidrs`.
      - Modal changes rules only on a machine that was created with
        `allow_domains` or `allow_cidrs`. A Modal machine created with an open
        network or with `block_all` returns 400 for every change. A list type
        (`allow_domains` or `allow_cidrs`) can be used in a change only when the
        machine was created with at least one entry of that type, and opening the
        network needs both. On Modal, `block_all` in a change is applied as two
        empty allow lists.
      - A Modal machine created before this operation existed returns 400.
    - A machine created with `egress_secrets`, or with `provider.options.e2b.secrets`,
      returns 400: the provider would drop the secrets' header rules. On E2B, while
      the `sandbox-egress-secrets-extras` flag is on, the change is made and the
      header rules are sent again, each with the header and hosts it had at create.
      Then the caller needs what a create naming the same secrets needs: the
      `egress_secrets` scope, and for an API key each secret's `keys_may_use`, else
      403 or 400. An egress secret replaced or deleted since the create returns 400.
      A named E2B secret the key's `allowed_provider_secrets` no longer lists returns
      403 `provider_secret_not_allowed`. The new rules must still let the machine
      reach every secret's hosts: `block_all`, `allow_cidrs` with no
      `allow_domains`, and `allow_domains` that leaves out a host return 400.

    Scope: `machines`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"network": {"block_all": false, "allow_domains": ["api.example.com"], "allow_cidrs": []}}'
    ```

    Args:
        machine_id (str):
        body (MachineUpdate): Send exactly one of `network`, `timeout_seconds`,
            `extend_by_seconds`, `idle_timeout_seconds`, `labels`, `env`, `resources`, or
            `provider_secrets`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | Machine]
     """

    kwargs = _get_kwargs(
        machine_id=machine_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    machine_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MachineUpdate,
) -> Error | Machine | None:
    """ Change a machine's network rules, lifetime, idle timeout, labels, default environment, or size

     Changes one thing about a machine: its outbound network rules
    (`network`), its lifetime (`timeout_seconds`), its idle timeout
    (`idle_timeout_seconds`), its labels (`labels`), its default environment
    (`env`), its size (`resources`), or its Daytona secrets
    (`provider_secrets`). Send exactly one. Sending more than one in a single
    body returns 400 `body_invalid` and changes nothing.

    ### Size

    `resources` sets a new size for a running or paused machine. A field left
    out keeps its value, and the same size again changes nothing and returns
    200, so a retried call is safe. Behind the `sandbox-resize` feature flag:
    while it is off for the account, a body with `resources` returns 403
    `feature_disabled`. No provider lists a resize capability in `GET
    /v1/providers` until a live test has passed.

    - Vercel: only a machine created with `capabilities: ["pause"]`. The new
      vCPUs apply at its next session, after a pause and resume. `disk_mb`
      cannot change.
    - InstaBox: `cpu` and `memory_mb` change only while the machine is paused
      (created with `pause`, not `memory_pause`) and apply at its resume.
      `disk_mb` grows the `/data` disk of a running machine now; it never
      shrinks. Send the two kinds in separate calls.
    - Boat: send `resources` on `POST /v1/machines/{machine_id}/resume` or
      `/fork`. `PATCH` returns 400 `unsupported`.
    - Other providers, a GPU machine, and an always-on machine return 400.
    - Before Meadow asks the provider, it holds the new size's list rate
      against the dollar `limit` of the key that created the machine, every key
      above it, the key that sends the call and the keys above it, and every
      hard budget. When it does not fit, the call returns 402 and nothing
      changes. A key with a limit, or a project with a hard budget, gets 403
      `key_spend_price_unknown` for a size Meadow has no list price for.
    - No provider bill has yet confirmed when a new size starts to bill. Until
      one does, Meadow holds and charges the larger rate for the machine's
      whole run, from its start. A smaller size never lowers the hold or the
      charge.
    - A provider that refuses returns an error and Meadow gives the added hold
      back. When the provider's answer is unclear (a timeout or a server
      error), the call returns 502, `resources` stays as it was, and Meadow
      keeps holding the larger rate until the machine ends. Send the same
      request again: it does not hold twice.
    - A key minted into a machine cannot resize any machine: 403.
    - At most 20 resizes that grow the hold per machine per hour; more return
      429.
    - Each resize writes the audit event `machine.resized` with the old and new
      size.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"resources": {"disk_mb": 40960}}'
    ```

    ### Labels

    Replaces the caller's labels on a running machine at both Meadow and the
    provider (Modal, Daytona Linux, Vercel, Blaxel). Meadow's own management
    labels or tags are preserved. Sending an empty object (`{}`) clears all
    caller labels. While the `sandbox-labels` feature is off for the account,
    a body with `labels` returns 403 `feature_disabled`. Providers that do
    not support runtime label updates, or labels that exceed the provider's
    tag limits, return 400 `unsupported` and leave stored labels unchanged.

    ### Default environment

    `env` updates the default environment variables inherited by future
    commands, sessions, and PTYs started in the machine. Already-running
    processes keep their existing environment. Send `set` (variables to add
    or overwrite), `unset` (variable names to remove before applying `set`),
    or both. Names must be valid shell variable names and cannot start with
    `MEADOW_`. Supported on Daytona Linux; other providers return 400
    `unsupported`. Behind the `sandbox-default-env-update` feature flag.

    ### Idle timeout

    `idle_timeout_seconds` sets the machine's idle timeout, and `null` turns
    it off. Leaving it out changes nothing.

    - Send `null` or an integer from 1 to 2147483647. 0, a negative number or
      any other value returns 400 `parameter_invalid`.
    - The machine must be `running` or `paused`. Any other status returns 409.
      A running machine whose old idle deadline has passed but that Meadow
      has not ended yet can still change it, so turning the timeout off can
      keep the machine.
    - It works for always-on and standard machines. It changes no hold,
      charge, `timeout_seconds` or `expires_at`.
    - Setting a timeout on a running machine restarts its idle count from
      the change. A paused machine's count restarts when it resumes.
    - A command, stream or file transfer that is running keeps the machine
      active, and checks the new timeout within 15 seconds.
    - Sending the value the machine already has changes nothing and returns
      200.
    - A key minted into a machine (`machine_access`, `model_access`, or an
      `agent`'s key) returns 403: code in a machine cannot change any
      machine's idle timeout, its own included.
    - Each change writes the audit event `machine.idle_timeout_updated` with
      `old_idle_timeout_seconds` and `new_idle_timeout_seconds`. No webhook
      event is sent.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"idle_timeout_seconds": null}'
    ```

    ### Lifetime

    `timeout_seconds` is the machine's new total lifetime in seconds,
    counted from `started_at`, not an amount to add. The new `expires_at` is
    `started_at` plus `timeout_seconds`. Sending the same value again changes
    nothing and returns 200, so a retried call is safe. The machine needs the
    `extend_lifetime` capability, which `GET /v1/providers` lists per
    configuration and the machine's `capabilities` shows.

    - It can only grow. A value below the current `timeout_seconds` returns
      400. To end a machine sooner, delete it.
    - At most 86400 seconds (24 hours) from the start, as on create. For
      longer, create the machine with `capabilities: ["always_on"]`.
    - Before Meadow asks the provider, it holds the added time at the rate it
      held at create, against the dollar `limit` of the key that created the
      machine, every key above it and every hard budget. When the added time
      does not fit, the call returns 402 and the machine keeps its
      `expires_at`.
    - The key that created the machine carries the hold. When the API would
      refuse that key (revoked, expired, disabled, or its account disabled),
      the call returns 403.
    - The added time must also fit the dollar `limit` of the key that sends
      the call and every key above it, or the call returns 402. The key that
      created the machine is charged.
    - A key minted into a machine (`machine_access`, `model_access`, or an
      `agent`'s key) cannot extend any machine, its own included: 403
      `machine_key_cannot_extend`.
    - A provider that refuses returns an error and Meadow gives the added
      hold back. When the provider's answer is unclear (a timeout or a server
      error), Meadow reads the provider's end time. If the provider cannot
      say, the call returns 502, `expires_at` stays as it was, and Meadow
      keeps holding the added time until the machine ends. Send the same
      `timeout_seconds` again: it does not hold the time twice.
    - A key minted for the machine (`machine_access`, `model_access`, or the
      one an `agent` gets) still expires at the old `expires_at`. An extend
      does not extend it.
    - `idle_timeout_seconds` and `max_egress_gb` do not change.
    - An always-on machine returns 400: it has no end to extend. A paused
      machine returns 409: resume it first.
    - At most 20 extends per machine per hour; more return 429.
    - A provider that cannot extend (Modal, InstaBox, Prime Intellect)
      returns 400 `unsupported`.
    - Each extend writes the audit event `machine.extended` with the old and
      new `timeout_seconds` and `expires_at`. No webhook event is sent.
    - While the `sandbox-extend-lifetime` feature is off for the account, a
      body with `timeout_seconds` returns 403 `feature_disabled`.
    - A `network` change may send `deny_domains` and `deny_cidrs`. It cannot
      send `dns_servers` or `inbound_allow_cidrs` (400), and keeps the ones
      set at create. While the `sandbox-network-rules-v2` feature is off for
      the account, a change with a deny list returns 403 `feature_disabled`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"timeout_seconds": 7200}'
    ```

    ### Network rules

    Replaces the outbound network rules of a running machine. A 200 means the
    provider accepted the rules. A change that removes access was in force when
    the call returned in every run on both providers. On Modal, access that a
    change adds can stay blocked for some seconds after the 200 (seen: still
    blocked right after the call in 3 of 5 runs, open 15 seconds later in the
    one run checked again). Modal's call reports no moment at which the rules
    took effect, so Meadow cannot wait for it: check from inside the machine
    before you rely on a new allowance. A common use: create the machine with
    the hosts that setup needs, then narrow the rules before untrusted code
    runs.

    Rules:

    - `network` has the same shape and the same checks as `network` on
      create.
    - The whole rule set is replaced. A field you leave out is set to its default
      (`false` or an empty list), so `{"network": {}}` opens the network. Send
      every rule you want to keep.
    - Sending the same rules again is safe and returns 200.
    - The machine must be `running`. Any other status returns 409.
    - Connections that are already open may be cut when the new rules no longer
      allow them.
    - No webhook event is sent for this change.
    - A rule set the provider hosting the machine cannot apply returns 400 and
      changes nothing. The message names the cause:
      - Daytona cannot combine `allow_domains` with `allow_cidrs`.
      - Modal changes rules only on a machine that was created with
        `allow_domains` or `allow_cidrs`. A Modal machine created with an open
        network or with `block_all` returns 400 for every change. A list type
        (`allow_domains` or `allow_cidrs`) can be used in a change only when the
        machine was created with at least one entry of that type, and opening the
        network needs both. On Modal, `block_all` in a change is applied as two
        empty allow lists.
      - A Modal machine created before this operation existed returns 400.
    - A machine created with `egress_secrets`, or with `provider.options.e2b.secrets`,
      returns 400: the provider would drop the secrets' header rules. On E2B, while
      the `sandbox-egress-secrets-extras` flag is on, the change is made and the
      header rules are sent again, each with the header and hosts it had at create.
      Then the caller needs what a create naming the same secrets needs: the
      `egress_secrets` scope, and for an API key each secret's `keys_may_use`, else
      403 or 400. An egress secret replaced or deleted since the create returns 400.
      A named E2B secret the key's `allowed_provider_secrets` no longer lists returns
      403 `provider_secret_not_allowed`. The new rules must still let the machine
      reach every secret's hosts: `block_all`, `allow_cidrs` with no
      `allow_domains`, and `allow_domains` that leaves out a host return 400.

    Scope: `machines`.

    ```bash
    curl -sS -X PATCH "$MEADOW_BASE_URL/v1/machines/$MACHINE_ID" \\
      -H "Authorization: Bearer $MEADOW_API_KEY" \\
      -H "Content-Type: application/json" \\
      -d '{"network": {"block_all": false, "allow_domains": ["api.example.com"], "allow_cidrs": []}}'
    ```

    Args:
        machine_id (str):
        body (MachineUpdate): Send exactly one of `network`, `timeout_seconds`,
            `extend_by_seconds`, `idle_timeout_seconds`, `labels`, `env`, `resources`, or
            `provider_secrets`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | Machine
     """

    return (
        await asyncio_detailed(
            machine_id=machine_id,
            client=client,
            body=body,
        )
    ).parsed
