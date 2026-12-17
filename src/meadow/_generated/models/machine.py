from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent import Agent
from ..models.machine_failure_reason import MachineFailureReason
from ..models.machine_object import MachineObject
from ..models.machine_provider import MachineProvider
from ..models.machine_status import MachineStatus
from ..models.machine_status_reason import MachineStatusReason
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attempt import Attempt
    from ..models.bucket_mount import BucketMount
    from ..models.machine_agent_sign_in import MachineAgentSignIn
    from ..models.machine_agent_sign_in_pool import MachineAgentSignInPool
    from ..models.machine_always_on_window import MachineAlwaysOnWindow
    from ..models.machine_cost import MachineCost
    from ..models.machine_gpu import MachineGpu
    from ..models.machine_labels import MachineLabels
    from ..models.machine_network_usage import MachineNetworkUsage
    from ..models.machine_persistent_storage import MachinePersistentStorage
    from ..models.machine_provider_secrets import MachineProviderSecrets
    from ..models.machine_sidecars import MachineSidecars
    from ..models.machine_workload_identity import MachineWorkloadIdentity
    from ..models.network_rules import NetworkRules
    from ..models.resources import Resources
    from ..models.skipped_provider import SkippedProvider
    from ..models.volume_mount import VolumeMount


T = TypeVar("T", bound="Machine")


@_attrs_define
class Machine:
    """
    Attributes:
        object_ (MachineObject): Always `machine`.
        id (str): The machine id.
        project_id (str): The project the machine belongs to.
        status (MachineStatus): - `queued`: accepted into the opt-in capacity queue with zero compute cost and zero
              spend hold until dispatch admission.
            - `creating`: accepted. Meadow is trying providers.
            - `running`: ready for exec, file, port, and SSH calls.
            - `paused`: stopped by `POST /v1/machines/{machine_id}/pause`, with its files
              kept. `POST /v1/machines/{machine_id}/resume` starts it again. Exec, file,
              port, SSH and desktop calls return 409 while it is paused. Treat a status you
              do not know as a new value, not an error.
            - `terminating`: delete was asked for and the provider has not confirmed yet.
            - `terminated`: ended by delete, by `timeout_seconds`, by the idle timeout, or by
              the provider at its own lifetime limit.
            - `failed`: no provider could create it, the queue deadline expired, admission was
              refused, or the provider lost it while it ran. See `failure_reason`.
        created_at (datetime.datetime): When the create call was accepted.
        name (None | str | Unset): The label given at create. Null when none was given.
        failure_reason (MachineFailureReason | None | Unset): Why the machine is `failed`. Null otherwise.

            - `all_providers_failed`: every provider in the route failed, for mixed
              reasons. Read `attempts`.
            - `timeout`: every attempt timed out.
            - `image_pull_failed`: every attempt failed to pull the image.
            - `build_failed`: every attempt failed to build the image.
            - `provider_lost`: the machine was running and the provider lost it, for
              example because the image's main command exited on Modal.
            - `queue_timeout`: the capacity queue deadline passed before a provider slot was admitted.
            - `queue_admission_refused`: re-authorization, policy, budget, or key checks refused the queued request at
            dispatch admission.
            - `internal`: Meadow failed.
        failure_summary (str | Unset): Human-readable per-provider summary of failed attempts when `status` is `failed`.
            Omitted otherwise.
        provider (MachineProvider | None | Unset): The provider hosting the machine. Null until one accepts it.
        provider_machine_id (None | str | Unset): The provider's own id, for finding the machine in their dashboard.
        attempts (list[Attempt] | Unset): Every try to create the machine, in order. Empty until the first try ends.
        skipped_providers (list[SkippedProvider] | Unset): Providers Meadow moved to the end of the route because their
            circuit breaker
            was open (`machine_health` on `GET /v1/provider-keys`), in the order it moved
            them. Empty when the route was tried as written. A moved provider is still
            tried if every provider before it fails, and then it also appears in
            `attempts`.

            The order is decided when the create is about to try a provider, after
            `POST /v1/machines` has answered 202. So this list is filled on the answer
            of a `wait=true` create, on `GET /v1/machines/{machine_id}` and in webhook
            events, and is empty on the first 202 of a create that does not wait.
        resources (Resources | Unset): The size of the machine. Unknown fields return 400.
        labels (MachineLabels | Unset): The labels given at create. Empty when none were given.
        ports (list[int] | Unset): The ports listed at create.
        ssh (bool | Unset): Whether SSH was asked for at create.
        agent (Agent | None | Unset): The first coding agent attached to this machine (legacy field; see `agents` for
            the full list). Null when none is attached.
        agent_sign_in (None | str | Unset): The name of the stored sign-in for `agent` (legacy field; see `agents` for
            the full list). Null without an attached agent, and for a machine created
            before 2026-12-03. Never the sign-in itself.
        agents (list[MachineAgentSignIn] | Unset): The coding agent sign-ins attached to this machine, from create time
            or
            added with `POST /v1/machines/{machine_id}/agent-sign-ins`. Empty when
            none are attached. Never contains a credential secret.
        agent_sign_in_pools (list[MachineAgentSignInPool] | Unset): The owner-only sign-in assignments of a
            `private_owner_only` machine, with
            their generation and next report sequence. Present only on
            `GET /v1/machines/{machine_id}` and the attach response, and only for the
            machine's owner.
        network (NetworkRules | None | Unset): The outbound network rules in force: the rules given at create, or the
            rules
            of the last `PATCH /v1/machines/{machine_id}`. All three fields are always
            present. Null for a machine created before Meadow recorded the rules.
        started_at (datetime.datetime | None | Unset): When the machine became `running`. Null before that.
        expires_at (datetime.datetime | None | Unset): When `timeout_seconds` ends the machine: `started_at` plus the
            timeout. Null until it is running. For an always-on machine, the end of the 24 hour window Meadow holds; Meadow
            moves it a window ahead at each renewal, and it never ends the machine.
        timeout_seconds (int | Unset): The longest the machine lives, in seconds: the `timeout_seconds` sent at create,
            or the 3600 second default when none was sent. `expires_at` is `started_at` plus this. Left out for an always-on
            machine, which has no end time.
        idle_timeout_seconds (int | None | Unset): The idle timeout in seconds: the `idle_timeout_seconds` sent at
            create, or the last one set with `PATCH /v1/machines/{machine_id}`. Null when there is none: the machine then
            ends at `timeout_seconds` or on delete. For an always-on machine, also null when it was sent as 0.
        terminated_at (datetime.datetime | None | Unset): When the machine became `terminated`. Null otherwise.
        cost (MachineCost | Unset): What the provider billed for this machine, as the provider reports it. Returned by
            `GET /v1/machines/{machine_id}` and `GET /v1/machines`, and left out of the
            other machine responses. It covers every provider machine the create started, a
            provider that Meadow moved on from included. `cost` is never Meadow's own
            figure: no list price times time, and nothing while the machine runs. The one
            figure of Meadow's own is `egress_cost`, kept apart.

            - `provider_reported`: `cost` is the sum of what the provider billed, read from
              the provider after the machine ended. Daytona, Modal and Blaxel report dollars per
              machine. `cost_reason` is `vendor_never_started` when the provider billed nothing
              because no machine started there.
            - `price_unknown`: `cost` is null. Unknown never means free. `cost_reason`
              says why: `running` (the machine has not ended), `awaiting_vendor` (it has
              ended and Meadow has not yet read the provider's figure: Daytona's and
              Modal's are usually readable within minutes, Blaxel's 30 minutes after the end), `vendor_window_unavailable`
            (it has ended and
              Meadow can no longer read the provider's figure: the account stores no key for
              the provider, or the machine ended more than 4 days ago),
              `provider_reports_no_machine_cost` (this provider does not report a cost per
              machine to Meadow: every provider but Daytona, Modal and Blaxel, and a Daytona
              macOS machine), or `not_recorded` (no usage
              record exists yet, or the create never reached a provider). When one provider
              machine of the create has no cost, `cost` is null for the whole machine.
        network_usage (MachineNetworkUsage | Unset): The data the machine sent and received, summed over every provider
            machine the
            create started. Returned by `GET /v1/machines/{machine_id}` and
            `GET /v1/machines`, and left out of the other machine responses.

            Meadow reads the network interface counters inside the machine about once a
            minute while it runs, and again before it pauses, ends or reaches
            `expires_at`. A root user in the machine can change or route around those
            counters, so a `measured` figure is a floor.

            - `measured`: Meadow's readings cover the machine's life up to the last read.
            - `partial`: the machine ended before Meadow's last read, so the figure leaves
              out what it sent after the reading before. It is still charged.
            - `provider_reported`: the provider's own figure. No provider on main reports
              one yet.
            - `unknown`: no figure. The provider configuration is not measured (see
              `network_usage` in `GET /v1/providers`), or no reading has succeeded yet.
              Unknown never means none was sent.
        paused_at (datetime.datetime | None | Unset): When the machine was paused. Null unless it is `paused`.
        resumed_at (datetime.datetime | None | Unset): UTC timestamp of the most recent resume from paused state, if the
            machine has been resumed.
        paused_delete_at (datetime.datetime | None | Unset): When Meadow automatically deletes this machine if it
            remains paused after being paused at a spend limit (72 hours after pause by default). Null otherwise, and
            cleared on resume.
        image (None | str | Unset): The `image` or `image_id` sent at create. For a create that named neither, the
            provider's default image once a provider serves it, and null before that. Null for a machine created before
            2026-12-03, and for one started from a snapshot.
        gpu (MachineGpu | None | Unset): The GPUs asked for, as `resources.gpu`. Null without GPUs.
        os (None | str | Unset): The guest operating system of the configuration that served: `linux`, or `macos` for a
            Daytona macOS machine. Null until a provider serves the machine, and for a machine that started before Meadow
            recorded it (December 2026).
        isolation (None | str | Unset): The isolation of the configuration that served: `container` on Daytona, `gvisor`
            or `vm` on Modal. Null until a provider serves the machine, and for a machine that started before Meadow
            recorded it (December 2026).
        region (None | str | Unset): The region the machine runs in: Daytona's `target`, such as `us`, the Modal region
            when `region` or `provider.options.modal.regions` names exactly one, the Vercel region the machine ran in, such
            as `iad1`, or Blaxel's region code, such as `us-pdx-1`. Null otherwise, until a provider serves the machine, and
            for a machine that started before Meadow recorded it (December 2026).
        capabilities (list[str] | Unset): The capabilities this machine can use, from the configuration that served. A
            capability the provider fixes at create is listed only when the create asked for it: `pause` (also listed with
            `memory_pause`), `memory_pause`, `memory_snapshot`, and `ssh` (or `ssh: true`). `ports` is listed when the
            create listed ports. `snapshot` and `memory_snapshot` are left out while the machine holds credentials Meadow
            put there. `desktop` is listed when the create started from a default image that includes desktop support
            (Daytona, InstaBox Firecracker) or when the create asked for `desktop` or `desktop_stream`; `desktop_stream` is
            listed when the create asked for `desktop_stream`. `code_interpreter` is listed when the create asked for it.
            `metrics` and `logs` are listed only when the create asked for them in `capabilities`, so a create that did not
            ask lists neither, even where `GET /v1/providers` lists them. Both are off for a new account, and a create that
            asks for either gets 403 `feature_disabled` while it is off. `extend_lifetime` is left out for an always-on
            machine. Empty until a provider serves the machine, and for a machine that started before Meadow recorded it
            (December 2026).
        snapshot_id (None | str | Unset): The snapshot the machine started from. Null otherwise.
        provider_secrets (MachineProviderSecrets | None | Unset): The provider secret names the create named, by
            provider, such as
            `{"modal": ["openai"]}`, with those a create from a snapshot took over from the
            snapshot's machine. Names only, never a value. Null when it named none.
        bucket_mounts (list[BucketMount] | Unset): The buckets mounted at create, as sent: names, paths and modes, never
            a credential. Left out when none.
        workload_identity (MachineWorkloadIdentity | Unset): The workload identity the create granted. Left out when
            none. It never holds a
            token or a claim.
        sidecars (MachineSidecars | Unset): The sidecars a machine declared at create, without their commands.
        mcp_servers (list[str] | Unset): The names of the MCP servers the create configured with
            `provider.options.e2b.mcp`, sorted. Names only, never a key or the gateway token. Left out when none.
        machine_secrets (list[str] | Unset): The names of the machine secrets written into the machine, at create or
            attached later. Names only, never a value. Left out when none.
        model_access_key_id (str | Unset): The id of the Meadow API key minted for this machine when `model_access` was
            requested and assigned to the winning attempt. Left out before assignment and when `model_access` was not
            requested. Never contains the key secret.
        webhook_signed (bool | Unset): True when this machine was created with a per-machine `webhook_secret`. The
            secret itself is never returned. Left out otherwise.
        environment_id (None | str | Unset): The project machine environment preset id applied at create, if any. Null
            otherwise.
        no_env (bool | Unset): True when the machine permanently withholds owner env vars, secret files, GitHub access,
            agent sign-ins, and repo setup scripts.
        auto_extend_on_prompt (bool | Unset): True when active prompt turns may automatically extend this machine's
            finite lifetime within spend and TTL caps.
        auto_extend_while_active (bool | Unset): True when recent control-plane activity may automatically extend this
            machine's finite lifetime within spend and TTL caps.
        expiring_warning_seconds (int | None | Unset): Configured lead time in seconds before `expires_at` for the
            Preview `machine.expiring` webhook (60 to 1800), or null when using the 600 second default.
        private_owner_only (bool | Unset): True when access to this machine is restricted exclusively to `owner_user_id`
            and copies (snapshots and forks) are permanently blocked.
        owner_user_id (None | str | Unset): The owning user ID for a private owner-only machine. Null when not owner-
            bound.
        volumes (list[VolumeMount] | Unset): The volumes mounted at create. Empty when none.
        billing (None | str | Unset): `direct`: the provider bills the account behind the project's provider key. Always
            `direct`.
        persistent_storage (MachinePersistentStorage | Unset): The kept disk of a persistent macOS machine (`persistent`
            true at create). Left out for any other machine.
        always_on (bool | Unset): True for a machine created with `capabilities: ["always_on"]`. It has no end time: its
            `expires_at` is the end of the 24 hour window Meadow holds, and Meadow renews the window before it ends.
        status_reason (MachineStatusReason | None | Unset): Why Meadow paused or ended the machine on its own. Null
            otherwise, and after a
            resume.

            - `idle`: an always-on machine passed its `idle_timeout_seconds` and was paused.
            - `spend_limit`: a key with `limit_action` `pause_machines` spent its dollar `limit` and Meadow paused the
            machine with a bounded auto-delete deadline (`paused_delete_at`).
            - `always_on_spend_limit`: the next 24 hour window does not fit the dollar `limit` or `machine_limit` of the key
            that created the machine, or of a key above it.
            - `always_on_budget`: the next window does not fit a hard budget.
            - `always_on_key_revoked`: the key that created the machine is revoked, was minted from a key that is, or no
            longer exists.
            - `always_on_key_expired`: that key has expired.
            - `always_on_key_disabled`: that key, or a key above it, is disabled.
            - `always_on_account_disabled`: the account is disabled.
            - `cancelled_while_queued`: cancelled by `DELETE /v1/machines/{machine_id}` before dispatch admission, at zero
            cost.

            For the `always_on_` reasons Meadow pauses the machine, or ends it on a
            provider that cannot pause. A paused one stays paused until it is resumed or
            deleted, and a resume renews the window first, so it is refused with the same
            reason until the limit, budget or key allows it.
        queue_expires_at (datetime.datetime | None | Unset): Absolute UTC deadline when a `queued` machine expires if
            not admitted. Never extended on requeue. Null when not queued.
        queue_reason (None | str | Unset): Why the machine is waiting in the capacity queue, such as
            `capacity_unavailable` or `queued_behind_older_waiters`. Null when not queued.
        poll_after_seconds (int | None | Unset): Suggested polling interval in seconds while `status` is `queued`. Null
            otherwise.
        always_on_window (MachineAlwaysOnWindow | None | Unset): The spend of an always-on machine. Returned by `GET
            /v1/machines/{machine_id}` and `GET /v1/machines`, and left out of the other machine responses. Null for every
            other machine.
    """

    object_: MachineObject
    id: str
    project_id: str
    status: MachineStatus
    created_at: datetime.datetime
    name: None | str | Unset = UNSET
    failure_reason: MachineFailureReason | None | Unset = UNSET
    failure_summary: str | Unset = UNSET
    provider: MachineProvider | None | Unset = UNSET
    provider_machine_id: None | str | Unset = UNSET
    attempts: list[Attempt] | Unset = UNSET
    skipped_providers: list[SkippedProvider] | Unset = UNSET
    resources: Resources | Unset = UNSET
    labels: MachineLabels | Unset = UNSET
    ports: list[int] | Unset = UNSET
    ssh: bool | Unset = UNSET
    agent: Agent | None | Unset = UNSET
    agent_sign_in: None | str | Unset = UNSET
    agents: list[MachineAgentSignIn] | Unset = UNSET
    agent_sign_in_pools: list[MachineAgentSignInPool] | Unset = UNSET
    network: NetworkRules | None | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    timeout_seconds: int | Unset = UNSET
    idle_timeout_seconds: int | None | Unset = UNSET
    terminated_at: datetime.datetime | None | Unset = UNSET
    cost: MachineCost | Unset = UNSET
    network_usage: MachineNetworkUsage | Unset = UNSET
    paused_at: datetime.datetime | None | Unset = UNSET
    resumed_at: datetime.datetime | None | Unset = UNSET
    paused_delete_at: datetime.datetime | None | Unset = UNSET
    image: None | str | Unset = UNSET
    gpu: MachineGpu | None | Unset = UNSET
    os: None | str | Unset = UNSET
    isolation: None | str | Unset = UNSET
    region: None | str | Unset = UNSET
    capabilities: list[str] | Unset = UNSET
    snapshot_id: None | str | Unset = UNSET
    provider_secrets: MachineProviderSecrets | None | Unset = UNSET
    bucket_mounts: list[BucketMount] | Unset = UNSET
    workload_identity: MachineWorkloadIdentity | Unset = UNSET
    sidecars: MachineSidecars | Unset = UNSET
    mcp_servers: list[str] | Unset = UNSET
    machine_secrets: list[str] | Unset = UNSET
    model_access_key_id: str | Unset = UNSET
    webhook_signed: bool | Unset = UNSET
    environment_id: None | str | Unset = UNSET
    no_env: bool | Unset = UNSET
    auto_extend_on_prompt: bool | Unset = UNSET
    auto_extend_while_active: bool | Unset = UNSET
    expiring_warning_seconds: int | None | Unset = UNSET
    private_owner_only: bool | Unset = UNSET
    owner_user_id: None | str | Unset = UNSET
    volumes: list[VolumeMount] | Unset = UNSET
    billing: None | str | Unset = UNSET
    persistent_storage: MachinePersistentStorage | Unset = UNSET
    always_on: bool | Unset = UNSET
    status_reason: MachineStatusReason | None | Unset = UNSET
    queue_expires_at: datetime.datetime | None | Unset = UNSET
    queue_reason: None | str | Unset = UNSET
    poll_after_seconds: int | None | Unset = UNSET
    always_on_window: MachineAlwaysOnWindow | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.machine_always_on_window import MachineAlwaysOnWindow  # noqa: PLC0415
        from ..models.machine_gpu import MachineGpu  # noqa: PLC0415
        from ..models.machine_provider_secrets import MachineProviderSecrets  # noqa: PLC0415
        from ..models.network_rules import NetworkRules  # noqa: PLC0415

        object_ = self.object_.value

        id = self.id

        project_id = self.project_id

        status = self.status.value

        created_at = self.created_at.isoformat()

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        failure_reason: None | str | Unset
        if isinstance(self.failure_reason, Unset):
            failure_reason = UNSET
        elif isinstance(self.failure_reason, MachineFailureReason):
            failure_reason = self.failure_reason.value
        else:
            failure_reason = self.failure_reason

        failure_summary = self.failure_summary

        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        elif isinstance(self.provider, MachineProvider):
            provider = self.provider.value
        else:
            provider = self.provider

        provider_machine_id: None | str | Unset
        if isinstance(self.provider_machine_id, Unset):
            provider_machine_id = UNSET
        else:
            provider_machine_id = self.provider_machine_id

        attempts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attempts, Unset):
            attempts = []
            for attempts_item_data in self.attempts:
                attempts_item = attempts_item_data.to_dict()
                attempts.append(attempts_item)

        skipped_providers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skipped_providers, Unset):
            skipped_providers = []
            for skipped_providers_item_data in self.skipped_providers:
                skipped_providers_item = skipped_providers_item_data.to_dict()
                skipped_providers.append(skipped_providers_item)

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        ports: list[int] | Unset = UNSET
        if not isinstance(self.ports, Unset):
            ports = self.ports

        ssh = self.ssh

        agent: None | str | Unset
        if isinstance(self.agent, Unset):
            agent = UNSET
        elif isinstance(self.agent, Agent):
            agent = self.agent.value
        else:
            agent = self.agent

        agent_sign_in: None | str | Unset
        if isinstance(self.agent_sign_in, Unset):
            agent_sign_in = UNSET
        else:
            agent_sign_in = self.agent_sign_in

        agents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.agents, Unset):
            agents = []
            for agents_item_data in self.agents:
                agents_item = agents_item_data.to_dict()
                agents.append(agents_item)

        agent_sign_in_pools: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.agent_sign_in_pools, Unset):
            agent_sign_in_pools = []
            for agent_sign_in_pools_item_data in self.agent_sign_in_pools:
                agent_sign_in_pools_item = agent_sign_in_pools_item_data.to_dict()
                agent_sign_in_pools.append(agent_sign_in_pools_item)

        network: dict[str, Any] | None | Unset
        if isinstance(self.network, Unset):
            network = UNSET
        elif isinstance(self.network, NetworkRules):
            network = self.network.to_dict()
        else:
            network = self.network

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        timeout_seconds = self.timeout_seconds

        idle_timeout_seconds: int | None | Unset
        if isinstance(self.idle_timeout_seconds, Unset):
            idle_timeout_seconds = UNSET
        else:
            idle_timeout_seconds = self.idle_timeout_seconds

        terminated_at: None | str | Unset
        if isinstance(self.terminated_at, Unset):
            terminated_at = UNSET
        elif isinstance(self.terminated_at, datetime.datetime):
            terminated_at = self.terminated_at.isoformat()
        else:
            terminated_at = self.terminated_at

        cost: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cost, Unset):
            cost = self.cost.to_dict()

        network_usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network_usage, Unset):
            network_usage = self.network_usage.to_dict()

        paused_at: None | str | Unset
        if isinstance(self.paused_at, Unset):
            paused_at = UNSET
        elif isinstance(self.paused_at, datetime.datetime):
            paused_at = self.paused_at.isoformat()
        else:
            paused_at = self.paused_at

        resumed_at: None | str | Unset
        if isinstance(self.resumed_at, Unset):
            resumed_at = UNSET
        elif isinstance(self.resumed_at, datetime.datetime):
            resumed_at = self.resumed_at.isoformat()
        else:
            resumed_at = self.resumed_at

        paused_delete_at: None | str | Unset
        if isinstance(self.paused_delete_at, Unset):
            paused_delete_at = UNSET
        elif isinstance(self.paused_delete_at, datetime.datetime):
            paused_delete_at = self.paused_delete_at.isoformat()
        else:
            paused_delete_at = self.paused_delete_at

        image: None | str | Unset
        if isinstance(self.image, Unset):
            image = UNSET
        else:
            image = self.image

        gpu: dict[str, Any] | None | Unset
        if isinstance(self.gpu, Unset):
            gpu = UNSET
        elif isinstance(self.gpu, MachineGpu):
            gpu = self.gpu.to_dict()
        else:
            gpu = self.gpu

        os: None | str | Unset
        if isinstance(self.os, Unset):
            os = UNSET
        else:
            os = self.os

        isolation: None | str | Unset
        if isinstance(self.isolation, Unset):
            isolation = UNSET
        else:
            isolation = self.isolation

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        capabilities: list[str] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities

        snapshot_id: None | str | Unset
        if isinstance(self.snapshot_id, Unset):
            snapshot_id = UNSET
        else:
            snapshot_id = self.snapshot_id

        provider_secrets: dict[str, Any] | None | Unset
        if isinstance(self.provider_secrets, Unset):
            provider_secrets = UNSET
        elif isinstance(self.provider_secrets, MachineProviderSecrets):
            provider_secrets = self.provider_secrets.to_dict()
        else:
            provider_secrets = self.provider_secrets

        bucket_mounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bucket_mounts, Unset):
            bucket_mounts = []
            for bucket_mounts_item_data in self.bucket_mounts:
                bucket_mounts_item = bucket_mounts_item_data.to_dict()
                bucket_mounts.append(bucket_mounts_item)

        workload_identity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.workload_identity, Unset):
            workload_identity = self.workload_identity.to_dict()

        sidecars: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sidecars, Unset):
            sidecars = self.sidecars.to_dict()

        mcp_servers: list[str] | Unset = UNSET
        if not isinstance(self.mcp_servers, Unset):
            mcp_servers = self.mcp_servers

        machine_secrets: list[str] | Unset = UNSET
        if not isinstance(self.machine_secrets, Unset):
            machine_secrets = self.machine_secrets

        model_access_key_id = self.model_access_key_id

        webhook_signed = self.webhook_signed

        environment_id: None | str | Unset
        if isinstance(self.environment_id, Unset):
            environment_id = UNSET
        else:
            environment_id = self.environment_id

        no_env = self.no_env

        auto_extend_on_prompt = self.auto_extend_on_prompt

        auto_extend_while_active = self.auto_extend_while_active

        expiring_warning_seconds: int | None | Unset
        if isinstance(self.expiring_warning_seconds, Unset):
            expiring_warning_seconds = UNSET
        else:
            expiring_warning_seconds = self.expiring_warning_seconds

        private_owner_only = self.private_owner_only

        owner_user_id: None | str | Unset
        if isinstance(self.owner_user_id, Unset):
            owner_user_id = UNSET
        else:
            owner_user_id = self.owner_user_id

        volumes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.volumes, Unset):
            volumes = []
            for volumes_item_data in self.volumes:
                volumes_item = volumes_item_data.to_dict()
                volumes.append(volumes_item)

        billing: None | str | Unset
        if isinstance(self.billing, Unset):
            billing = UNSET
        else:
            billing = self.billing

        persistent_storage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.persistent_storage, Unset):
            persistent_storage = self.persistent_storage.to_dict()

        always_on = self.always_on

        status_reason: None | str | Unset
        if isinstance(self.status_reason, Unset):
            status_reason = UNSET
        elif isinstance(self.status_reason, MachineStatusReason):
            status_reason = self.status_reason.value
        else:
            status_reason = self.status_reason

        queue_expires_at: None | str | Unset
        if isinstance(self.queue_expires_at, Unset):
            queue_expires_at = UNSET
        elif isinstance(self.queue_expires_at, datetime.datetime):
            queue_expires_at = self.queue_expires_at.isoformat()
        else:
            queue_expires_at = self.queue_expires_at

        queue_reason: None | str | Unset
        if isinstance(self.queue_reason, Unset):
            queue_reason = UNSET
        else:
            queue_reason = self.queue_reason

        poll_after_seconds: int | None | Unset
        if isinstance(self.poll_after_seconds, Unset):
            poll_after_seconds = UNSET
        else:
            poll_after_seconds = self.poll_after_seconds

        always_on_window: dict[str, Any] | None | Unset
        if isinstance(self.always_on_window, Unset):
            always_on_window = UNSET
        elif isinstance(self.always_on_window, MachineAlwaysOnWindow):
            always_on_window = self.always_on_window.to_dict()
        else:
            always_on_window = self.always_on_window

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "project_id": project_id,
                "status": status,
                "created_at": created_at,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if failure_reason is not UNSET:
            field_dict["failure_reason"] = failure_reason
        if failure_summary is not UNSET:
            field_dict["failure_summary"] = failure_summary
        if provider is not UNSET:
            field_dict["provider"] = provider
        if provider_machine_id is not UNSET:
            field_dict["provider_machine_id"] = provider_machine_id
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if skipped_providers is not UNSET:
            field_dict["skipped_providers"] = skipped_providers
        if resources is not UNSET:
            field_dict["resources"] = resources
        if labels is not UNSET:
            field_dict["labels"] = labels
        if ports is not UNSET:
            field_dict["ports"] = ports
        if ssh is not UNSET:
            field_dict["ssh"] = ssh
        if agent is not UNSET:
            field_dict["agent"] = agent
        if agent_sign_in is not UNSET:
            field_dict["agent_sign_in"] = agent_sign_in
        if agents is not UNSET:
            field_dict["agents"] = agents
        if agent_sign_in_pools is not UNSET:
            field_dict["agent_sign_in_pools"] = agent_sign_in_pools
        if network is not UNSET:
            field_dict["network"] = network
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds
        if idle_timeout_seconds is not UNSET:
            field_dict["idle_timeout_seconds"] = idle_timeout_seconds
        if terminated_at is not UNSET:
            field_dict["terminated_at"] = terminated_at
        if cost is not UNSET:
            field_dict["cost"] = cost
        if network_usage is not UNSET:
            field_dict["network_usage"] = network_usage
        if paused_at is not UNSET:
            field_dict["paused_at"] = paused_at
        if resumed_at is not UNSET:
            field_dict["resumed_at"] = resumed_at
        if paused_delete_at is not UNSET:
            field_dict["paused_delete_at"] = paused_delete_at
        if image is not UNSET:
            field_dict["image"] = image
        if gpu is not UNSET:
            field_dict["gpu"] = gpu
        if os is not UNSET:
            field_dict["os"] = os
        if isolation is not UNSET:
            field_dict["isolation"] = isolation
        if region is not UNSET:
            field_dict["region"] = region
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id
        if provider_secrets is not UNSET:
            field_dict["provider_secrets"] = provider_secrets
        if bucket_mounts is not UNSET:
            field_dict["bucket_mounts"] = bucket_mounts
        if workload_identity is not UNSET:
            field_dict["workload_identity"] = workload_identity
        if sidecars is not UNSET:
            field_dict["sidecars"] = sidecars
        if mcp_servers is not UNSET:
            field_dict["mcp_servers"] = mcp_servers
        if machine_secrets is not UNSET:
            field_dict["machine_secrets"] = machine_secrets
        if model_access_key_id is not UNSET:
            field_dict["model_access_key_id"] = model_access_key_id
        if webhook_signed is not UNSET:
            field_dict["webhook_signed"] = webhook_signed
        if environment_id is not UNSET:
            field_dict["environment_id"] = environment_id
        if no_env is not UNSET:
            field_dict["no_env"] = no_env
        if auto_extend_on_prompt is not UNSET:
            field_dict["auto_extend_on_prompt"] = auto_extend_on_prompt
        if auto_extend_while_active is not UNSET:
            field_dict["auto_extend_while_active"] = auto_extend_while_active
        if expiring_warning_seconds is not UNSET:
            field_dict["expiring_warning_seconds"] = expiring_warning_seconds
        if private_owner_only is not UNSET:
            field_dict["private_owner_only"] = private_owner_only
        if owner_user_id is not UNSET:
            field_dict["owner_user_id"] = owner_user_id
        if volumes is not UNSET:
            field_dict["volumes"] = volumes
        if billing is not UNSET:
            field_dict["billing"] = billing
        if persistent_storage is not UNSET:
            field_dict["persistent_storage"] = persistent_storage
        if always_on is not UNSET:
            field_dict["always_on"] = always_on
        if status_reason is not UNSET:
            field_dict["status_reason"] = status_reason
        if queue_expires_at is not UNSET:
            field_dict["queue_expires_at"] = queue_expires_at
        if queue_reason is not UNSET:
            field_dict["queue_reason"] = queue_reason
        if poll_after_seconds is not UNSET:
            field_dict["poll_after_seconds"] = poll_after_seconds
        if always_on_window is not UNSET:
            field_dict["always_on_window"] = always_on_window

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attempt import Attempt  # noqa: PLC0415
        from ..models.bucket_mount import BucketMount  # noqa: PLC0415
        from ..models.machine_agent_sign_in import MachineAgentSignIn  # noqa: PLC0415
        from ..models.machine_agent_sign_in_pool import MachineAgentSignInPool  # noqa: PLC0415
        from ..models.machine_always_on_window import MachineAlwaysOnWindow  # noqa: PLC0415
        from ..models.machine_cost import MachineCost  # noqa: PLC0415
        from ..models.machine_gpu import MachineGpu  # noqa: PLC0415
        from ..models.machine_labels import MachineLabels  # noqa: PLC0415
        from ..models.machine_network_usage import MachineNetworkUsage  # noqa: PLC0415
        from ..models.machine_persistent_storage import MachinePersistentStorage  # noqa: PLC0415
        from ..models.machine_provider_secrets import MachineProviderSecrets  # noqa: PLC0415
        from ..models.machine_sidecars import MachineSidecars  # noqa: PLC0415
        from ..models.machine_workload_identity import MachineWorkloadIdentity  # noqa: PLC0415
        from ..models.network_rules import NetworkRules  # noqa: PLC0415
        from ..models.resources import Resources  # noqa: PLC0415
        from ..models.skipped_provider import SkippedProvider  # noqa: PLC0415
        from ..models.volume_mount import VolumeMount  # noqa: PLC0415

        d = dict(src_dict)
        object_ = MachineObject(d.pop("object"))

        id = d.pop("id")

        project_id = d.pop("project_id")

        status = MachineStatus(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_failure_reason(data: object) -> MachineFailureReason | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                failure_reason_type_1 = MachineFailureReason(data)

                return failure_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MachineFailureReason | None | Unset, data)

        failure_reason = _parse_failure_reason(d.pop("failure_reason", UNSET))

        failure_summary = d.pop("failure_summary", UNSET)

        def _parse_provider(data: object) -> MachineProvider | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                provider_type_0 = MachineProvider(data)

                return provider_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MachineProvider | None | Unset, data)

        provider = _parse_provider(d.pop("provider", UNSET))

        def _parse_provider_machine_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_machine_id = _parse_provider_machine_id(d.pop("provider_machine_id", UNSET))

        _attempts = d.pop("attempts", UNSET)
        attempts: list[Attempt] | Unset = UNSET
        if _attempts is not UNSET:
            attempts = []
            for attempts_item_data in _attempts:
                attempts_item = Attempt.from_dict(attempts_item_data)

                attempts.append(attempts_item)

        _skipped_providers = d.pop("skipped_providers", UNSET)
        skipped_providers: list[SkippedProvider] | Unset = UNSET
        if _skipped_providers is not UNSET:
            skipped_providers = []
            for skipped_providers_item_data in _skipped_providers:
                skipped_providers_item = SkippedProvider.from_dict(skipped_providers_item_data)

                skipped_providers.append(skipped_providers_item)

        _resources = d.pop("resources", UNSET)
        resources: Resources | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = Resources.from_dict(_resources)

        _labels = d.pop("labels", UNSET)
        labels: MachineLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = MachineLabels.from_dict(_labels)

        ports = cast(list[int], d.pop("ports", UNSET))

        ssh = d.pop("ssh", UNSET)

        def _parse_agent(data: object) -> Agent | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                agent_type_1 = Agent(data)

                return agent_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Agent | None | Unset, data)

        agent = _parse_agent(d.pop("agent", UNSET))

        def _parse_agent_sign_in(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        agent_sign_in = _parse_agent_sign_in(d.pop("agent_sign_in", UNSET))

        _agents = d.pop("agents", UNSET)
        agents: list[MachineAgentSignIn] | Unset = UNSET
        if _agents is not UNSET:
            agents = []
            for agents_item_data in _agents:
                agents_item = MachineAgentSignIn.from_dict(agents_item_data)

                agents.append(agents_item)

        _agent_sign_in_pools = d.pop("agent_sign_in_pools", UNSET)
        agent_sign_in_pools: list[MachineAgentSignInPool] | Unset = UNSET
        if _agent_sign_in_pools is not UNSET:
            agent_sign_in_pools = []
            for agent_sign_in_pools_item_data in _agent_sign_in_pools:
                agent_sign_in_pools_item = MachineAgentSignInPool.from_dict(agent_sign_in_pools_item_data)

                agent_sign_in_pools.append(agent_sign_in_pools_item)

        def _parse_network(data: object) -> NetworkRules | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                network_type_0 = NetworkRules.from_dict(data)

                return network_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NetworkRules | None | Unset, data)

        network = _parse_network(d.pop("network", UNSET))

        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)

                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("started_at", UNSET))

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        timeout_seconds = d.pop("timeout_seconds", UNSET)

        def _parse_idle_timeout_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        idle_timeout_seconds = _parse_idle_timeout_seconds(d.pop("idle_timeout_seconds", UNSET))

        def _parse_terminated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                terminated_at_type_0 = datetime.datetime.fromisoformat(data)

                return terminated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        terminated_at = _parse_terminated_at(d.pop("terminated_at", UNSET))

        _cost = d.pop("cost", UNSET)
        cost: MachineCost | Unset
        if isinstance(_cost, Unset):
            cost = UNSET
        else:
            cost = MachineCost.from_dict(_cost)

        _network_usage = d.pop("network_usage", UNSET)
        network_usage: MachineNetworkUsage | Unset
        if isinstance(_network_usage, Unset):
            network_usage = UNSET
        else:
            network_usage = MachineNetworkUsage.from_dict(_network_usage)

        def _parse_paused_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paused_at_type_0 = datetime.datetime.fromisoformat(data)

                return paused_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        paused_at = _parse_paused_at(d.pop("paused_at", UNSET))

        def _parse_resumed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                resumed_at_type_0 = datetime.datetime.fromisoformat(data)

                return resumed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        resumed_at = _parse_resumed_at(d.pop("resumed_at", UNSET))

        def _parse_paused_delete_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paused_delete_at_type_0 = datetime.datetime.fromisoformat(data)

                return paused_delete_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        paused_delete_at = _parse_paused_delete_at(d.pop("paused_delete_at", UNSET))

        def _parse_image(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image = _parse_image(d.pop("image", UNSET))

        def _parse_gpu(data: object) -> MachineGpu | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gpu_type_0 = MachineGpu.from_dict(data)

                return gpu_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MachineGpu | None | Unset, data)

        gpu = _parse_gpu(d.pop("gpu", UNSET))

        def _parse_os(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        os = _parse_os(d.pop("os", UNSET))

        def _parse_isolation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        isolation = _parse_isolation(d.pop("isolation", UNSET))

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        region = _parse_region(d.pop("region", UNSET))

        capabilities = cast(list[str], d.pop("capabilities", UNSET))

        def _parse_snapshot_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        snapshot_id = _parse_snapshot_id(d.pop("snapshot_id", UNSET))

        def _parse_provider_secrets(data: object) -> MachineProviderSecrets | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                provider_secrets_type_0 = MachineProviderSecrets.from_dict(data)

                return provider_secrets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MachineProviderSecrets | None | Unset, data)

        provider_secrets = _parse_provider_secrets(d.pop("provider_secrets", UNSET))

        _bucket_mounts = d.pop("bucket_mounts", UNSET)
        bucket_mounts: list[BucketMount] | Unset = UNSET
        if _bucket_mounts is not UNSET:
            bucket_mounts = []
            for bucket_mounts_item_data in _bucket_mounts:
                bucket_mounts_item = BucketMount.from_dict(bucket_mounts_item_data)

                bucket_mounts.append(bucket_mounts_item)

        _workload_identity = d.pop("workload_identity", UNSET)
        workload_identity: MachineWorkloadIdentity | Unset
        if isinstance(_workload_identity, Unset):
            workload_identity = UNSET
        else:
            workload_identity = MachineWorkloadIdentity.from_dict(_workload_identity)

        _sidecars = d.pop("sidecars", UNSET)
        sidecars: MachineSidecars | Unset
        if isinstance(_sidecars, Unset):
            sidecars = UNSET
        else:
            sidecars = MachineSidecars.from_dict(_sidecars)

        mcp_servers = cast(list[str], d.pop("mcp_servers", UNSET))

        machine_secrets = cast(list[str], d.pop("machine_secrets", UNSET))

        model_access_key_id = d.pop("model_access_key_id", UNSET)

        webhook_signed = d.pop("webhook_signed", UNSET)

        def _parse_environment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        environment_id = _parse_environment_id(d.pop("environment_id", UNSET))

        no_env = d.pop("no_env", UNSET)

        auto_extend_on_prompt = d.pop("auto_extend_on_prompt", UNSET)

        auto_extend_while_active = d.pop("auto_extend_while_active", UNSET)

        def _parse_expiring_warning_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expiring_warning_seconds = _parse_expiring_warning_seconds(d.pop("expiring_warning_seconds", UNSET))

        private_owner_only = d.pop("private_owner_only", UNSET)

        def _parse_owner_user_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_user_id = _parse_owner_user_id(d.pop("owner_user_id", UNSET))

        _volumes = d.pop("volumes", UNSET)
        volumes: list[VolumeMount] | Unset = UNSET
        if _volumes is not UNSET:
            volumes = []
            for volumes_item_data in _volumes:
                volumes_item = VolumeMount.from_dict(volumes_item_data)

                volumes.append(volumes_item)

        def _parse_billing(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billing = _parse_billing(d.pop("billing", UNSET))

        _persistent_storage = d.pop("persistent_storage", UNSET)
        persistent_storage: MachinePersistentStorage | Unset
        if isinstance(_persistent_storage, Unset):
            persistent_storage = UNSET
        else:
            persistent_storage = MachinePersistentStorage.from_dict(_persistent_storage)

        always_on = d.pop("always_on", UNSET)

        def _parse_status_reason(data: object) -> MachineStatusReason | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_reason_type_1 = MachineStatusReason(data)

                return status_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MachineStatusReason | None | Unset, data)

        status_reason = _parse_status_reason(d.pop("status_reason", UNSET))

        def _parse_queue_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                queue_expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return queue_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        queue_expires_at = _parse_queue_expires_at(d.pop("queue_expires_at", UNSET))

        def _parse_queue_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        queue_reason = _parse_queue_reason(d.pop("queue_reason", UNSET))

        def _parse_poll_after_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        poll_after_seconds = _parse_poll_after_seconds(d.pop("poll_after_seconds", UNSET))

        def _parse_always_on_window(data: object) -> MachineAlwaysOnWindow | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                always_on_window_type_0 = MachineAlwaysOnWindow.from_dict(data)

                return always_on_window_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MachineAlwaysOnWindow | None | Unset, data)

        always_on_window = _parse_always_on_window(d.pop("always_on_window", UNSET))

        machine = cls(
            object_=object_,
            id=id,
            project_id=project_id,
            status=status,
            created_at=created_at,
            name=name,
            failure_reason=failure_reason,
            failure_summary=failure_summary,
            provider=provider,
            provider_machine_id=provider_machine_id,
            attempts=attempts,
            skipped_providers=skipped_providers,
            resources=resources,
            labels=labels,
            ports=ports,
            ssh=ssh,
            agent=agent,
            agent_sign_in=agent_sign_in,
            agents=agents,
            agent_sign_in_pools=agent_sign_in_pools,
            network=network,
            started_at=started_at,
            expires_at=expires_at,
            timeout_seconds=timeout_seconds,
            idle_timeout_seconds=idle_timeout_seconds,
            terminated_at=terminated_at,
            cost=cost,
            network_usage=network_usage,
            paused_at=paused_at,
            resumed_at=resumed_at,
            paused_delete_at=paused_delete_at,
            image=image,
            gpu=gpu,
            os=os,
            isolation=isolation,
            region=region,
            capabilities=capabilities,
            snapshot_id=snapshot_id,
            provider_secrets=provider_secrets,
            bucket_mounts=bucket_mounts,
            workload_identity=workload_identity,
            sidecars=sidecars,
            mcp_servers=mcp_servers,
            machine_secrets=machine_secrets,
            model_access_key_id=model_access_key_id,
            webhook_signed=webhook_signed,
            environment_id=environment_id,
            no_env=no_env,
            auto_extend_on_prompt=auto_extend_on_prompt,
            auto_extend_while_active=auto_extend_while_active,
            expiring_warning_seconds=expiring_warning_seconds,
            private_owner_only=private_owner_only,
            owner_user_id=owner_user_id,
            volumes=volumes,
            billing=billing,
            persistent_storage=persistent_storage,
            always_on=always_on,
            status_reason=status_reason,
            queue_expires_at=queue_expires_at,
            queue_reason=queue_reason,
            poll_after_seconds=poll_after_seconds,
            always_on_window=always_on_window,
        )

        machine.additional_properties = d
        return machine

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
