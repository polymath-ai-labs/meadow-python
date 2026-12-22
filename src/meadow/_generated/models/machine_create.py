from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent import Agent
from ..models.machine_create_architecture import MachineCreateArchitecture
from ..models.machine_create_isolation import MachineCreateIsolation
from ..models.machine_create_os import MachineCreateOs
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bucket_mount import BucketMount
    from ..models.machine_agent_spec import MachineAgentSpec
    from ..models.machine_create_env import MachineCreateEnv
    from ..models.machine_create_gpu import MachineCreateGpu
    from ..models.machine_create_labels import MachineCreateLabels
    from ..models.machine_create_network import MachineCreateNetwork
    from ..models.machine_create_reservation import MachineCreateReservation
    from ..models.machine_model_access import MachineModelAccess
    from ..models.machine_routing import MachineRouting
    from ..models.machine_sidecar_create import MachineSidecarCreate
    from ..models.machine_sidecar_proxy import MachineSidecarProxy
    from ..models.registry_auth import RegistryAuth
    from ..models.resources import Resources
    from ..models.snapshot_mount import SnapshotMount
    from ..models.volume_mount import VolumeMount
    from ..models.workload_identity_request import WorkloadIdentityRequest


T = TypeVar("T", bound="MachineCreate")


@_attrs_define
class MachineCreate:
    """Send at most one of `image`, `image_id` or `snapshot_id`. With none of them, each
    provider starts its default image: `daytonaio/sandbox:0.11.0` on Daytona and
    `python:3.12-slim` on Modal. Unknown fields and `null` values return 400.

        Attributes:
            name (str | Unset): A label for people. It need not be unique. Must not be empty when sent.
            image (str | Unset): A registry image both providers can pull, with its tag. On Modal the image's default
                command must keep running. If it exits, the machine becomes `failed` with `provider_lost`.

                Or a Meadow image id. A value that is exactly `img_` followed by 24 lowercase hex
                digits, with no tag, digest or `/`, and that names an image of this project, starts
                that image as `image_id` does. Any other value stays a registry reference, so a name
                such as `img_runner:stable` keeps its meaning. Sending both `image` and `image_id`
                returns 400, as before.

                Left out, with no `image_id` or `snapshot_id`, each provider starts its default
                image: `daytonaio/sandbox:0.11.0` on Daytona (it has the desktop packages),
                `python:3.12-slim` on Modal, Vercel's managed
                `vcr.vercel.com/vercel/sandbox/universal:latest` on Vercel and
                `blaxel/base-image:latest` on Blaxel, `instabox/agent-browser:latest`
                (InstaBox's default template) on InstaBox, `offstage.cloud/base:macos-27`
                on Offstage, `boxd.sh/default:latest` on boxd, `ubuntu:24.04` on Lambda and `e2b/base` (E2B's base template) on
                E2B. The machine's `image` says which image it got. An empty
                string returns 400.
            image_id (str | Unset): An image built with `POST /v1/images`. Providers where its build is `ready` start
                at once. A provider with no build yet builds it first, which counts toward
                `create_timeout_seconds`. A provider whose build `failed` is skipped.

                Daytona fixes resources on a snapshot. Meadow keeps one Daytona snapshot per
                image and size (`cpu`, `memory_mb`, `disk_mb`, GPU count and type). The first
                machine that asks for a new size makes the snapshot from the image's own
                build, which counts toward `create_timeout_seconds`, and the served attempt's
                `detail` says `provider built a copy of the image for this size`. Later
                machines of that size start at once. A size Daytona cannot serve skips
                Daytona with an `unsupported` attempt that carries Daytona's reason.
            registry_auth (RegistryAuth | Unset): Login for a private registry image. On `POST /v1/machines` it needs
                `image`, and
                cannot be combined with `image_id` or a Meadow image id in `image`. On
                `POST /v1/images` it is the login for the Dockerfile's base image.

                Meadow passes the login to the provider for this create or build only and never
                stores it after that. While the create or build is queued, it is kept encrypted
                and erased when it ends, whether it succeeded or failed. It is never returned,
                logged or kept with an `Idempotency-Key`.

                `type` picks the form:

                - `basic` (the default): `username` and `password`. E2B and Modal.
                - `aws_ecr`: `aws_access_key_id`, `aws_secret_access_key` and `aws_region`, for
                  a private Amazon ECR image. E2B and Modal.
                - `gcp_artifact`: `gcp_service_account_json`, for a Google Artifact Registry or
                  Container Registry image. E2B and Modal.

                `aws_ecr` and `gcp_artifact` answer 403 `feature_disabled` while the
                `sandbox-registry-auth` feature is off for the account. A provider that does
                not take the form is skipped. Daytona takes no `registry_auth` and is skipped:
                it pulls private images only through registries added to the Daytona
                organization, which every create in the organization can use. Add the
                registry there and send no `registry_auth`.
            resources (Resources | Unset): The size of the machine. Unknown fields return 400.
            env (MachineCreateEnv | Unset): Environment variables for every command in the machine. Keys must not be empty.
                Values are never returned by the API.
                Unless `model_access` or a `profile` with a `project_relay` harness is sent, Meadow does not set
                `MEADOW_BASE_URL` or `MEADOW_API_KEY` in a machine. Setting any variable injected by `model_access` or `profile`
                in `env` returns 400.
            model_access (MachineModelAccess | Unset): Mint a machine-bound Meadow API key scoped strictly to `models` and
                inject standard
                SDK environment variables into the machine (`MEADOW_API_KEY`, `MEADOW_BASE_URL`,
                `OPENAI_API_KEY`, `OPENAI_BASE_URL`, `ANTHROPIC_API_KEY`, `ANTHROPIC_BASE_URL`,
                `GEMINI_API_KEY` and `GOOGLE_GEMINI_BASE_URL`). When combined with `agent` or
                `agents`, Meadow still injects `MEADOW_API_KEY`, `MEADOW_BASE_URL` and every
                non-conflicting SDK alias, omits default SDK aliases that conflict with the
                requested agents (`ANTHROPIC_API_KEY` and `ANTHROPIC_BASE_URL` for `claude-code`;
                `GEMINI_API_KEY` and `GOOGLE_GEMINI_BASE_URL` for `antigravity`), and writes each
                agent's mode 0600 sign-in file separately. When combined with `profile`, Meadow
                injects `MEADOW_API_KEY` and `MEADOW_BASE_URL`, suppresses implicit default SDK
                aliases, and configures each `project_relay` harness directly. Pass `{}` to inherit
                the calling key's bounds without extra limits. The caller needs both `machines` and
                `models` scopes.
                Raw provider keys never enter the machine, the minted key is revoked when the
                machine ends, and snapshots, forks and persistent copies of the machine are refused.

                Returns 400 if any injected variable is also set in `env` or `machine_secrets`, if
                `env` sets a variable that conflicts with a requested agent, if `sidecars` or
                `proxy_traffic_via_sidecar` is set, or if `network` blocks Meadow's configured
                public host. Off by default behind the feature `machine-model-access` (`features`
                on `GET /v1/key`): sending it while the feature is off returns 403
                `feature_disabled`.
            timeout_seconds (int | Unset): Longest lifetime, in seconds, from 1 to 86400 (24 hours), or at most the
                selected provider configuration's `max_timeout_seconds` from
                `GET /v1/providers` (for example 82800 on Daytona macOS and 86100 on
                InstaBox). The machine is terminated when it passes. Meadow enforces this
                itself. Where the provider has its own lifetime setting, Meadow sets that
                too, so the machine still ends if Meadow is down. A value above 86400
                returns 400 `parameter_invalid`; a value above every eligible
                configuration's `max_timeout_seconds` excludes those providers with reason
                `timeout_seconds` and returns 400 `no_eligible_provider`. A value below 10
                skips Modal. The default is one hour, so a long job must send this field.
                Nothing else in Meadow ends a running machine earlier, apart from
                `idle_timeout_seconds` when you send it, and a spent dollar `limit` on a
                key with `limit_action` `stop_machines`. A provider whose own lifetime limit
                for your account is lower than `timeout_seconds` is skipped with an
                `unsupported` attempt that says so (checked on Daytona, which reports the
                time it will end a machine).

                Leave it out with `capabilities: ["always_on"]`: such a machine has no end
                time, and sending `timeout_seconds` with it returns 400. `null` still returns
                400.
                 Default: 3600.
            ttl_seconds (int | Unset): Longest lifetime in seconds, equivalent to `timeout_seconds`. Mutually
                exclusive with `timeout_seconds` and `no_auto_stop`. Behind the
                `sandbox-machine-environments` feature flag.
            no_auto_stop (bool | Unset): When true, request an always-on machine with no auto-stop where allowed
                by spend limits and project policy. Mutually exclusive with
                `timeout_seconds` and `ttl_seconds`. Behind the `sandbox-machine-environments`
                feature flag.
            environment (str | Unset): Name or id of a project machine environment preset to apply at create.
                When the environment has `safe_for_third_parties` enabled, the machine
                permanently withholds owner env vars, secret files, GitHub access,
                agent sign-ins, and repo setup scripts. Behind the
                `sandbox-machine-environments` feature flag.
            no_env (bool | Unset): When true, permanently isolate this machine from owner env vars, secret
                files, GitHub access, agent sign-ins, and repo setup scripts. Explicit
                per-machine `env` values passed in this request still apply. Persists
                forever across resumes and forks. Behind the `sandbox-machine-environments`
                feature flag.
            auto_extend_on_prompt (bool | Unset): When true, allow active prompt turns to extend this machine's finite TTL
                by one step within spend limits and TTL caps. Overrides the environment
                preset's default when sent. Behind the `sandbox-machine-environments` feature
                flag.
            auto_extend_while_active (bool | Unset): In the last 10 minutes, Meadow can add up to 30 minutes for a running
                background command or activity in the past 10 minutes. Commands, file
                transfers, and desktop input count. The creating key must still be valid
                and allow the provider and the `machines` scope. Meadow reserves the
                extra cost first. The total cannot exceed 86400 seconds or a lower
                provider or environment cap. Machines with `always_on` and providers
                without `extend_lifetime` return 400. Keys minted into a machine return
                403. Requires the `sandbox-extend-lifetime` feature flag.
            expiring_warning_seconds (int | Unset): Lead time in seconds before `expires_at` when Meadow emits the Preview
                `machine.expiring` webhook (from 60 to 1800). Defaults to 600 (10 minutes)
                when omitted. Never fires on `always_on` machines or machines whose total
                lifetime is shorter than or equal to the warning window. Refused with 400 on
                `always_on` machines.
            idle_timeout_seconds (int | Unset): Terminate after this many seconds with no API call for the machine and no
                background command running. At least 1. Left out, the machine never ends for
                being idle. A foreground or streamed `exec` call, a file upload, and a file
                download count as activity for as long as they are open.

                With `capabilities: ["always_on"]` the idle timeout is off by default: left
                out or sent as `0`, the machine never pauses for being idle. A positive value
                turns it on. An idle always-on machine is paused, not ended, on a provider
                that can pause, and its `status_reason` reads `idle`. `0` is accepted only
                with `always_on`.
            queue_timeout_seconds (int | Unset): Opt-in capacity queue deadline, in seconds, from 1 to 86400 (24 hours).
                Left out
                or sent as `0` keeps immediate fail-fast behavior. Requires an `Idempotency-Key`
                header on `POST /v1/machines`, cannot be combined with `count` above 1 or with
                provider-specific wait options such as `provider.options.daytona.queue_timeout_minutes`,
                and is rejected on BYOC requests (including `owned_first` cloud overflow).
                While queued, the machine holds zero spend and zero active machine slots.
                Guarded by the `sandbox-capacity-queue` feature flag (on by default as an
                operator kill switch). When turned off for an account, sending a positive value
                returns 403 `feature_disabled`.
            ports (list[int] | Unset): Ports inside the machine to make reachable from outside. They must be listed here:
                a port cannot be opened after create. Get the address with
                `GET /v1/machines/{machine_id}/ports/{port}`.
            ssh (bool | Unset): Make the machine reachable over SSH. It must be set here: SSH cannot be turned on
                after create. Get the address and key with `POST /v1/machines/{machine_id}/ssh`.
                Setting `ssh: true` applies the same pre-create capability filter as
                `capabilities: ["ssh"]`, excluding providers without SSH before any machine is
                created.
                 Default: False.
            profile (str | Unset): Start the machine configured from one of your personal agent harness profiles
                (`POST /v1/agent-profiles`). Applies each configured harness's authentication
                mode (`subscription`, `project_relay`, or `personal_api_key`), config files,
                and optional `default_model` before the machine becomes `running`.

                When any harness uses `project_relay`, Meadow implicitly injects `MEADOW_API_KEY`
                and `MEADOW_BASE_URL` plus only that harness's relay aliases (`ANTHROPIC_API_KEY`
                and `ANTHROPIC_BASE_URL` for `claude-code`, `OPENAI_API_KEY` and `OPENAI_BASE_URL`
                for `codex`, `GEMINI_API_KEY` and `GOOGLE_GEMINI_BASE_URL` for `antigravity`;
                `opencode` writes `~/.config/opencode/opencode.json`). Combining `profile` with
                `model_access` suppresses implicit default SDK aliases and configures each
                `project_relay` harness directly. `project_relay` requires the
                `machine-model-access` feature flag and the `models` scope on the calling API key.

                When any harness uses `personal_api_key`, Meadow automatically enforces
                `private_owner_only: true`, rejects explicit `private_owner_only: false` with 400
                `parameter_invalid`, and rejects `queue_timeout_seconds` with 400 `parameter_invalid`.

                Mutually exclusive with `agent`, `agent_sign_in`, and `agents`. Refused with 400
                when `no_env` is true, when a `safe_for_third_parties` environment forces `no_env`,
                when `sidecars` are set, or on dashboard browser runs
                (`POST /v1/dashboard/machines/run` and `POST /v1/dashboard/machines/route`).
                `POST /v1/machines` and `POST /v1/machines/route` require a human-created Meadow
                API key (never a machine-minted key). Dashboard sessions manage profiles and
                personal keys via `/v1/agent-profiles*` and `/v1/user-api-keys*`.
            agent (Agent | Unset): Start the machine with this coding agent signed in, using one of your
                stored sign-ins in this account (`PUT /v1/agent-credentials/{agent}`).
                The machine's `agent_sign_in` says which one. For `codex`, Meadow writes
                the stored `auth.json` to `$HOME/.codex/auth.json` of the machine's default
                user, mode 0600. For `claude-code`, Meadow sets `CLAUDE_CODE_OAUTH_TOKEN`
                in the `env` of `$HOME/.claude/settings.json` (mode 0600), keeping any
                other settings the image has there, so `claude -p` in any `exec` runs on
                that Claude account. For `antigravity`, Meadow writes the stored
                `antigravity-oauth-token` JSON file to
                `$HOME/.gemini/antigravity-cli/antigravity-oauth-token` (mode 0600) and
                sets `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1` in the machine environment so
                `agy -p` loads that file directly without a system keyring.
                All three happen before the machine becomes `running`. Every coding agent
                sign-in belongs to the person who stored it: only that person, or a key
                they created, can start a machine with it, and the pick without
                `agent_sign_in` takes only that person's sign-ins. Another key, or a key
                no person created, gets 403 `agent_sign_in_not_yours`. Commands run as
                another `user` do not see the sign-in. Meadow does not install the agent:
                use an image that has it, or install it with `exec`. Returns 400
                `parameter_invalid` when you store no sign-in for the agent. With
                `codex`, also when `env` sets `CODEX_API_KEY` or `CODEX_HOME`. With
                `claude-code`, also when `env` or `model_access.env_aliases` sets
                `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_BASE_URL`,
                `CLAUDE_CODE_OAUTH_TOKEN`, `CLAUDE_CONFIG_DIR`, `CLAUDE_CODE_USE_BEDROCK`,
                `CLAUDE_CODE_USE_VERTEX` or `CLAUDE_CODE_USE_FOUNDRY`, each of which would
                make Claude Code use another credential or send the token elsewhere. With
                `antigravity`, also when `env` or `model_access.env_aliases` sets
                `GEMINI_API_KEY`, `GOOGLE_GEMINI_BASE_URL`, `AGY_ADC_AUTH`,
                `GOOGLE_APPLICATION_CREDENTIALS` or `AGY_CLI_FORCE_FILE_TOKEN_STORAGE`. If
                Meadow cannot write the file, the attempt fails and the create moves on to
                the next provider.
            agent_sign_in (str | Unset): With `agent`, the name of your stored sign-in to use (`codex`, `claude-code`,
                or `antigravity`). Left out, Meadow picks your own sign-in for the agent that
                no create has used for longest, except when you have more than one migrated
                `antigravity` sign-in, which requires an explicit name. Returns 400
                `parameter_invalid` when you store no sign-in with this name, when `agent` is
                left out, or when `agents` is also sent.
            agents (list[MachineAgentSpec] | Unset): Start the machine with one to three coding agents signed in side by
                side
                (`codex`, `claude-code`, `antigravity`). Each `agent` may appear at most
                once. Mutually exclusive with `agent` and `agent_sign_in`: sending both
                returns 400 `parameter_invalid`.

                Meadow writes every requested agent's mode 0600 credential file before the
                machine becomes `running`, sets `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1` when
                `antigravity` is included, and enforces every env-conflict rule across all
                requested agents. Ownership and per-owner caps apply per agent exactly as
                for `agent`.
            private_network_id (str | Unset): A network of the key's project (`POST /v1/networks`) for the machine to join.
                The route keeps only the network's provider, pinned to the network's provider
                key; a route that leaves no provider returns 400 `no_eligible_provider`. An id
                of another project, or of a deleted network, returns 404. Returns 409 when the
                machine's `max_egress_gb` differs from that of a live member, or when a live
                member reached its `max_egress_gb`, so no member can send its traffic out
                through another. With `count` above 1, every copy joins. The machine leaves
                the network when it ends or fails. Behind the `sandbox-private-network`
                feature flag: while it is off, sending it returns 403 `feature_disabled`.
            egress_secrets (list[str] | Unset): Names of the project's egress secrets (`PUT /v1/egress-secrets/{name}`). The
                provider adds each secret's header to the machine's outbound HTTPS requests to
                the secret's hosts, outside the machine, so the value never enters it. Asks for
                the `egress_secrets` capability, so the route keeps only providers that list it.
                Needs the `egress_secrets` scope, which a key gets only when its mint names it;
                an API key may name only a secret stored with `keys_may_use: true`. Returns 400
                when a name is not stored, when two secrets set one header on one host, with
                `network.block_all`, with `allow_cidrs` and no `allow_domains`, and when
                `allow_domains` leaves out a secret's host. The network rules of such a machine
                cannot change later, except on E2B while the `sandbox-egress-secrets-extras`
                flag is on (see `PATCH /v1/machines/{machine_id}`). Behind the
                `sandbox-egress-secrets` feature flag: while it is off, sending it returns 403
                `feature_disabled`. Modal serves it only where the
                `sandbox-egress-secrets-extras` flag is also on, and not with
                `capabilities: ["memory_snapshot"]`: Meadow stores each value as a Modal Secret
                named after the machine in the key's Modal environment, and deletes it when it
                deletes the machine.
            machine_secrets (list[str] | Unset): Names of the project's machine secrets (`PUT /v1/machine-secrets/{name}`)
                to
                write into the machine: `env` secrets in its environment at create, `file`
                secrets under `$HOME` with mode 0600 before it is `running`. The values enter
                the machine. Needs the `machine_secrets` scope, which a key gets only when its
                mint names it; an API key may name only a secret stored with
                `keys_may_use: true`. Returns 400 when a name is not stored or is repeated, with
                `sidecars`, and when `env` or `model_access.env_aliases` sets a variable an
                `env` secret sets. The machine is marked as holding Meadow credentials, so
                snapshots, forks and persistent Mac copies are refused. Each provider attempt
                reads the secrets again and fails when one was replaced or deleted since the
                create.
            private_owner_only (bool | Unset): Restrict this machine exclusively to the owning person and their own non-
                machine
                API keys. Other project members, unrelated API keys, machine keys, snapshots,
                and forks are blocked permanently. Requires a caller backed by a person.
                Profiles containing any `personal_api_key` harness enforce `private_owner_only: true`
                automatically and reject explicit `private_owner_only: false` with 400
                `parameter_invalid`.
                 Default: False.
            workload_identity (WorkloadIdentityRequest | Unset): Ask the provider for an identity token that code in the
                machine can exchange for
                cloud credentials, such as with AWS `AssumeRoleWithWebIdentity`. Send exactly one
                of `modal_oidc` and `tokens`. Needs the `workload_identity` key scope (403
                `scope_missing` without it) and an entry in the `allowed_workload_identities` of
                the provider key the create uses (403 `workload_identity_not_allowed` outside
                it). The route keeps only the provider that issues the asked kind of token. Meadow
                never sees, stores, logs or returns a token or its claims. A machine with workload
                identity cannot be snapshotted or forked, and a create with it cannot ask for
                `always_on` or `memory_snapshot` or send `snapshot_id` (400). Two Meadow projects that use one provider key get
                tokens a cloud trust policy cannot tell
                apart, and credentials exchanged from a token can outlive the machine. No provider
                lists the `workload_identity` capability yet: it is built but not live-tested.
                Behind the feature flag `sandbox-workload-identity`, off by default: while it is
                off, a create or route dry run that sends this field returns 403
                `feature_disabled`.
            network (MachineCreateNetwork | Unset): Outbound network rules. Left out, outbound traffic is open. `block_all`
                cannot be combined with the allow lists. On Modal `block_all` also blocks
                inbound connections, so Modal is skipped for `block_all` with `ports` or
                `ssh: true`. Daytona cannot combine
                `allow_domains` with `allow_cidrs`, takes at most 10 `allow_cidrs` entries
                and 100 `allow_domains` entries, and takes IPv4 ranges only. It is skipped
                for a request outside those limits. The rules can be replaced later with
                `PATCH /v1/machines/{machine_id}`. On Modal that works only for a machine
                created with `allow_domains` or `allow_cidrs`: see that operation.
            provider (MachineRouting | Unset): Which machine providers may host a machine, and in what order. Send it as
                `provider` on `POST /v1/machines`, or store it on a project as
                `routing.machines`. A field set on the request replaces the same field from the
                project. A provider that cannot meet the request (GPU type, lifetime, network
                rule, private registry) is skipped and recorded in `attempts` as `unsupported`.
            labels (MachineCreateLabels | Unset): Your own key and value pairs, returned with the machine and usable as a
                filter on `GET /v1/machines`. At most 50 labels. A key is 1 to 63 letters, digits, underscores, dots and
                hyphens, starting with a letter or digit. A value is at most 256 bytes of UTF-8 with no control characters. A
                provider may take fewer.
            webhook_url (str | Unset): Where to send this machine's status events. Must be `https`, and its host must
                resolve now, only to public addresses. Left out, the project's `webhook_url` is used.
            webhook_events (list[str] | Unset): Choose which events go to this machine's `webhook_url`. The URL is required.
                Omit this field or pass an empty list to receive all machine events.
                Use full names like `machine.running` or short names like `running`.
                Legacy `sandbox.*` aliases also work. Use `provider_lost` to match
                `machine.failed` only when the provider lost the machine.
                Unknown names return 400 `parameter_invalid`.
            webhook_secret (str | Unset): Optional per-machine HMAC-SHA256 signing secret (16 to 256 characters) for
                deliveries to this machine's `webhook_url`. Requires `webhook_url`. Stored
                encrypted at rest and never returned in responses or logs. When set,
                deliveries for this machine are signed with this secret in
                `X-Meadow-Signature` (and in `webhook-signature` when it starts with
                `whsec_` followed by base64) instead of the project's webhook secret.
            gpu (MachineCreateGpu | str | Unset): The GPUs to attach. A string such as `H100` means one GPU of that type. An
                object is the same as `resources.gpu`, except that its `type` may also be one
                string, which means a list of that one name: `{"type": "H100", "count": 2}`.
                When both are sent they must ask for the same types in the same order and the
                same count, or the call returns 400 `parameter_invalid`. The machine returns
                the GPUs in both `gpu` and `resources.gpu`.
            os (MachineCreateOs | Unset): The guest operating system. `linux` is the default of every Linux provider.
                `macos` runs on per-second macOS providers (Offstage where `provider-offstage`
                is on, Hyperbrowser where `provider-hyperbrowser` and
                `sandbox-macos-hyperbrowser` are on) and on 24-hour dedicated-host lease
                providers (Daytona where `sandbox-macos` is on, InstaBox where
                `sandbox-macos-instabox` is on); with none of those enabled it returns 403
                `feature_disabled`. Daytona and InstaBox require `allow_reserved_lease: true`
                (or `reservation.accept_minimum_charge: true`), because each such create buys
                a Mac for at least 24 hours (see `reservation`). Offstage and Hyperbrowser
                bill per second with no 24-hour reservation minimum. `windows` leaves no
                provider and returns 400 `no_eligible_provider`.
            allow_reserved_lease (bool | Unset): Only with `os: "macos"` when `true`; sending `true` with any other `os`
                returns 400 `parameter_invalid`. `true` accepts buying a fixed-period
                reserved host lease (such as a 24-hour Mac lease on Daytona or InstaBox),
                equivalent to `reservation.accept_minimum_charge: true`. When omitted or
                `false`, Meadow routes `os: "macos"` only to per-second macOS providers
                (`reserved_period_seconds` null) and excludes reserved-lease providers with
                reason `reservation`.
                 Default: False.
            reservation (MachineCreateReservation | Unset): Only with `os: "macos"`; with any other `os` the call returns
                400
                `parameter_invalid`. A macOS create buys one Mac for one period of at least 24
                hours, Apple's minimum lease. The provider charges the whole period when it
                sells the Mac, even when the machine ends early, never starts, or is deleted
                within the hour. Meadow buys the Mac with automatic renewal off, so the
                reservation ends with its period and nothing renews. The create holds the whole
                period's price against the key's limit and hard budgets, so a key with less
                room left is refused with 402 before anything is bought. A macOS create takes
                `count` 1 only.
            persistent (bool | Unset): Only with `os: "macos"`, where the `sandbox-macos-persistent` feature flag is
                on (403 `feature_disabled` while it is off). `true` keeps the Mac machine's
                disk after its Mac reservation ends or it is paused, for at most
                `max_storage_days`, so `POST /v1/machines/{machine_id}/resume` can start it
                again on a Mac. Needs `accept_storage_billing: true`. A project holds at most
                2 persistent Mac machines whose disk is not deleted (409
                `persistent_mac_limit`). The create holds the disk's price for
                `max_storage_days` (`persistent_disk_gib_hour` in `GET /v1/pricing` x disk
                GiB x 24 x days). While no Daytona bill has confirmed that rate, a key with
                a dollar limit, a key under one, or a project under a hard budget gets 403
                `key_spend_price_unknown` and nothing is called. A persistent machine
                cannot be snapshotted, forked or exported when it had Meadow keys put in it
                (`agent`, `model_access`, `machine_access`) or mounted provider secrets.
                 Default: False.
            accept_storage_billing (bool | Unset): Only with `persistent: true`, which needs it `true`: accepts that Daytona
                bills the kept disk for as long as it is kept, also while the machine is
                stopped, until the disk is deleted.
            max_storage_days (int | Unset): Only with `persistent: true`. How many days after the create the disk may
                be kept. Meadow sends `machine.storage_expiring` 3 days and 1 day before
                the deadline. At the deadline the machine can no longer start and its
                `persistent_storage.state` becomes `storage_expired` (webhook
                `machine.storage_expired`), or it is deleted when
                `auto_delete_on_storage_expiry` is `true`.
                 Default: 7.
            auto_delete_on_storage_expiry (bool | Unset): Only with `persistent: true`. `true` deletes the machine and its
                disk at the
                `max_storage_days` deadline. Left `false`, the disk is kept and still
                billed past the deadline until you delete the machine, so no data is lost
                by surprise.
                 Default: False.
            command (list[str] | Unset): Startup entrypoint command argv for the machine, overriding the image
                default. Supported on Modal and Prime Intellect behind the `sandbox-start-command`
                feature flag, and on BYOC one-shot nodes (when `workdir` is empty) even while
                `sandbox-start-command` is off. Other providers are excluded from the route
                with reason `missing_capability`.
            workdir (str | Unset): Default working directory for the machine at create. Supported on Modal;
                other providers are excluded from the route with reason
                `missing_capability`. Behind the `sandbox-start-command` feature flag.
            architecture (MachineCreateArchitecture | Unset): CPU architecture for the machine: `amd64` (default) or
                `arm64`. When
                `arm64` is requested, providers that do not support `arm64` are excluded
                from the route with reason `missing_capability`. On Vercel, `arm64` is in
                beta and runs only in `iad1` (billed at `amd64` rates). Behind the
                `sandbox-architecture` feature flag.
            isolation (MachineCreateIsolation | Unset): The weakest isolation the machine may get, ordered `host`,
                `container`, `gvisor`, `vm`.
                Host isolation alone can still route to paid providers. For owned hosts only,
                set `isolation: "host"` and `provider.only: ["byoc"]`. For paid overflow, use
                an explicit `provider.order` starting with `byoc` and `provider.options.byoc.mode: "owned_first"`.
                A provider configuration below it is left out, with reason `isolation`.
                Meadow's Daytona machines are `container`. Modal runs `gvisor` by default and
                `vm` with `provider.options.modal.runtime: "vm"`, so `isolation: "vm"` sends a
                Modal create to its VM runtime, unless `provider.options.modal.runtime` says
                `gvisor`, which leaves Modal out. With a GPU in the request, a configuration
                with no GPU types is left out. Left out, each provider uses its default
                configuration.
            region (str | Unset): Keep only providers whose configuration lists this region in `regions` of
                `GET /v1/providers`, and start the machine there. The name is the provider's
                own: `eu` is Daytona's Europe target and Modal's European Economic Area region,
                `fra1` is Vercel's Frankfurt, `eu-fra-1` is Blaxel's Frankfurt. Meadow maps no
                name to another provider's, so a provider that does not use the name is left
                out with reason `region`. So is a provider whose `provider.options` names
                another region, a GPU create on Daytona (Daytona runs GPUs in its own `earth`
                region), and a `memory_snapshot` create on Modal with a narrow region. On Modal a region raises the
                price 1.15 to 1.75 times, and the create holds 1.75 times. Vercel may start a
                machine in a failover region the project names; Meadow then deletes it and
                records a `no_capacity` attempt. A create that mounts a bound Vercel drive and
                names a region other than the drive's returns 400 `parameter_invalid` with
                `param` `region`, where the `sandbox-volume-extras` feature flag is on. Where the
                `sandbox-region` feature flag is off it returns 403 `feature_disabled`.
            volumes (list[VolumeMount] | Unset): Volumes to mount, at most 8. A volume bound to a provider keeps the create
                on
                that provider and key. Every unbound volume in the request is bound to one
                provider and key, the one the create picks, in one step before any machine
                starts, so every copy of a `count` batch mounts the same volumes. A volume
                bound elsewhere leaves that provider out with reason `volume_on_other_provider`.
            bucket_mounts (list[BucketMount] | Unset): Cloud storage buckets (S3, R2 or Google Cloud Storage) to mount, at
                most 8.
                Each bucket must be in the `allowed_provider_buckets` of the provider key the
                create uses, or the create returns 403 `provider_bucket_not_allowed`; a
                read-write mount needs an entry with `read_write: true`. The credentials come
                from a named provider secret, which must be in the key's
                `allowed_provider_secrets`. Needs the `bucket_mounts` capability, which no
                provider lists yet: Modal's support is built but not tested against a real
                bucket, so a create with `bucket_mounts` finds no provider. Behind the feature
                flag `bucket-mounts`, off by default: while it is off, a create or route dry run
                that sends it gets 403 `feature_disabled`.
            sidecars (list[MachineSidecarCreate] | Unset): Up to 8 containers to run beside the machine's main one, on
                Modal. They start
                once the main container runs, before the machine reads `running`; a sidecar
                Modal refuses fails the create and deletes the machine. They end with it.
                Sidecars are rejected on BYOC requests, including `owned_first` cloud overflow.

                Each sidecar needs egress rules no broader than the machine's `network`. A
                sidecar that sends none is refused while the machine's network is open, and
                gets no external egress when it is restricted.

                A sidecar can reach the main container over Modal's internal bridge, so
                sidecars are refused with `agent`, `model_access`, `machine_access` and
                `ports`, with the `desktop`, `desktop_stream`, `always_on`, `pause`,
                `memory_pause`, `snapshot`, `memory_snapshot` and `fork` capabilities, and
                while the project, the key or a key above it sets `max_egress_gb`. A machine
                with sidecars cannot be snapshotted, forked or given new network rules.

                The create holds each sidecar's `hold` at Modal's list rate on top of the
                main container's, for the whole lifetime. A key with a dollar limit, or a
                project under a hard budget, must send `hold` on every sidecar, or the create
                returns 403 `key_spend_price_unknown`. On the `vm` runtime each sidecar needs
                `hold.memory_mb`, and `memory_mb` must leave at least 1024 MB for the main
                container.

                Needs the `sidecars` capability. Behind the `modal-sidecars` feature flag, off
                by default: while it is off, a create that sends `sidecars` gets 403
                `feature_disabled`.
            proxy_traffic_via_sidecar (MachineSidecarProxy | Unset): Send the main container's outbound TCP/443 traffic
                through one sidecar. The
                sidecar sees every such connection. Refused with `agent`, `model_access`,
                `machine_access`, `egress_secrets` and `network.block_all`. While the sidecar
                does not run, that traffic fails.
            snapshot_id (str | Unset): Start from a snapshot taken with `POST /v1/machines/{machine_id}/snapshot`,
                instead of `image` or `image_id`. The create runs only on the snapshot's
                provider and key. The snapshot must be `ready`. Resources left out are the
                snapshot's. On Daytona, and for a memory snapshot on Modal, different
                resources return 400. Other providers leave the route with reason
                `snapshot_on_other_provider`. A directory snapshot returns 400: mount it with
                `snapshot_mounts`.
            snapshot_mounts (list[SnapshotMount] | Unset): Directory snapshots to mount into the machine, at most 8. Each is
                a `ready`
                snapshot taken with `path`. Meadow mounts them once the machine starts and
                before it reads `running`; a mount that fails ends that create attempt and
                deletes its machine. All of them must be on one provider and key, and the
                create runs only there. Only Modal mounts them: other providers leave the route
                with reason `missing_capability`, and a route that names another key leaves
                the provider out with reason `snapshot_mount_on_other_key`. Not with a memory
                `snapshot_id`. Behind the feature flag `modal-image-mounts`, off by default:
                while it is off, a create or route dry run that sends `snapshot_mounts` gets 403
                `feature_disabled`.
            count (int | Unset): How many machines to start from this request, from 1 to 20. Above 1 the answer
                is a batch (`object: list`): one entry per copy, in order, each with its machine
                or the error that kept it from being created. Each copy is its own machine.
                The `max_machines` limits and dollar limits are checked for the whole batch
                before anything starts. One `Idempotency-Key` covers the batch.
                 Default: 1.
            capabilities (list[str] | Unset): Keep only providers with a configuration that has every capability named here.
                `GET /v1/providers` lists the names, what they mean, and which configuration
                has each. An unknown name returns 400 `parameter_invalid`. When the
                capabilities leave no provider in the route, the call returns 400 with code
                `no_eligible_provider` and `details.excluded` (as `excluded` in
                `POST /v1/machines/route`), and creates nothing.

                When a provider's default configuration lacks a capability and another of its
                configurations has them all, Meadow uses that one. `docker` on Modal sets
                `runtime: "vm"`, and a `provider.options.modal.runtime` of `gvisor` leaves
                Modal out instead. On Modal, `memory_snapshot` also turns on memory snapshots
                for this machine: Modal allows that only at create, and not with a GPU. On
                Daytona, `pause` also makes Daytona keep the machine when it stops, which
                Daytona allows only at create: a machine created without it cannot pause.

                `docker` with no `image`, `image_id`, or `snapshot_id` uses a Docker-ready
                default image with `dockerd` running before `status` reaches `running`.
                Daytona, Modal (`vm` runtime), and Prime Intellect start `docker:28.3.3-dind`
                and boot `dockerd` automatically. Blaxel starts
                `blaxel/docker-in-sandbox:latest`. Munito, Boat, and InstaBox Firecracker
                run `dockerd` in their default images. Other providers (including E2B and
                Vercel) are skipped on no-image `docker` creates unless you pass `image`,
                `image_id`, or `snapshot_id`. Combining `docker` and `desktop` with no image
                keeps only providers whose single default image has both, such as InstaBox
                Firecracker and Munito (`munito.ai/template:desktop`).

                `ssh` also turns SSH on, as `ssh: true` does. `ports` only filters: list the
                ports in `ports` as before. `volumes` filters providers now, and the routes that use it are not
                available yet (see Known limits). `desktop` routes the create to Daytona (Linux
                v0 and macOS), E2B, Blaxel, InstaBox (Firecracker), Boat (with a desktop
                snapshot; no-image desktop creates skip Boat because its base image lacks
                desktop packages), Agent 37 (KVM VM), Kernel, Munito, or Offstage (GUI).
                `desktop_stream` routes to Daytona (Linux v0 and macOS), E2B, Blaxel, InstaBox
                (Firecracker), Boat, Agent 37 (KVM VM), Kernel, or Munito where the
                `desktop-stream` feature flag is on (Offstage has `desktop` without
                `desktop_stream`); where the flag is off, asking for it returns 403
                `feature_disabled`.
                `metrics` and `logs` keep the configurations where `GET .../metrics` and
                `GET .../logs` ran live; each needs its feature flag (`sandbox-metrics`,
                `sandbox-logs`) on, and returns 403 `feature_disabled` otherwise.
                Meadow does not check the image at create: the desktop routes say what an
                image lacks on first use.

                `code_interpreter` routes the create to E2B or Daytona, for
                `POST /v1/machines/{machine_id}/code`, where the `sandbox-code-interpreter`
                feature flag is on (403 `feature_disabled` otherwise). On E2B, a create with it
                and no `image` starts from E2B's code-interpreter template, and the machine's
                `image` reads `e2b/code-interpreter-v1`; an `image`, `image_id` or
                `snapshot_id`, or `pause` without `memory_pause`, skips E2B. The exception is
                `image: "e2b/base"`, which starts the same template; the machine's `image` then
                reads `e2b/base`. It holds and costs what any machine of its size does.

                `always_on` asks for a machine with no end time. Leave `timeout_seconds` out.
                Only Daytona lists it. The project must allow it with
                `max_always_on_machines`, which is 0 until an admin raises it, and the
                account needs the feature turned on (403 `feature_disabled` otherwise). The
                machine costs money for as long as it runs or is paused, with no end:
                Meadow holds 24 hours of its list price against the key's `limit` and the
                hard budgets, and renews the hold about every 22 hours, charging the time it
                ran. When the next 24 hours do not fit, or the key that created the machine
                is revoked, expired or disabled, Meadow pauses the machine (or ends it on a
                provider that cannot pause) and says why in `status_reason`. `machine_access`
                cannot be combined with it yet.

                `egress_secrets` asks for a provider that adds a stored header value to
                outbound HTTPS outside the machine. A create that sends `egress_secrets` asks
                for it already.

                `extend_lifetime` routes the create to a configuration whose machines can
                get a longer `timeout_seconds` later with `PATCH /v1/machines/{machine_id}`.
                Where the `sandbox-extend-lifetime` feature is off, asking for it returns
                403 `feature_disabled`.

                No configuration currently lists `public_ports`. Requesting it
                returns 400 `no_eligible_provider`. Use `ports` for private links.
    """

    name: str | Unset = UNSET
    image: str | Unset = UNSET
    image_id: str | Unset = UNSET
    registry_auth: RegistryAuth | Unset = UNSET
    resources: Resources | Unset = UNSET
    env: MachineCreateEnv | Unset = _attrs_field(default=UNSET, repr=False)
    model_access: MachineModelAccess | Unset = UNSET
    timeout_seconds: int | Unset = 3600
    ttl_seconds: int | Unset = UNSET
    no_auto_stop: bool | Unset = UNSET
    environment: str | Unset = UNSET
    no_env: bool | Unset = UNSET
    auto_extend_on_prompt: bool | Unset = UNSET
    auto_extend_while_active: bool | Unset = UNSET
    expiring_warning_seconds: int | Unset = UNSET
    idle_timeout_seconds: int | Unset = UNSET
    queue_timeout_seconds: int | Unset = UNSET
    ports: list[int] | Unset = UNSET
    ssh: bool | Unset = False
    profile: str | Unset = UNSET
    agent: Agent | Unset = UNSET
    agent_sign_in: str | Unset = UNSET
    agents: list[MachineAgentSpec] | Unset = UNSET
    private_network_id: str | Unset = UNSET
    egress_secrets: list[str] | Unset = UNSET
    machine_secrets: list[str] | Unset = UNSET
    private_owner_only: bool | Unset = False
    workload_identity: WorkloadIdentityRequest | Unset = UNSET
    network: MachineCreateNetwork | Unset = UNSET
    provider: MachineRouting | Unset = UNSET
    labels: MachineCreateLabels | Unset = UNSET
    webhook_url: str | Unset = UNSET
    webhook_events: list[str] | Unset = UNSET
    webhook_secret: str | Unset = _attrs_field(default=UNSET, repr=False)
    gpu: MachineCreateGpu | str | Unset = UNSET
    os: MachineCreateOs | Unset = UNSET
    allow_reserved_lease: bool | Unset = False
    reservation: MachineCreateReservation | Unset = UNSET
    persistent: bool | Unset = False
    accept_storage_billing: bool | Unset = UNSET
    max_storage_days: int | Unset = 7
    auto_delete_on_storage_expiry: bool | Unset = False
    command: list[str] | Unset = UNSET
    workdir: str | Unset = UNSET
    architecture: MachineCreateArchitecture | Unset = UNSET
    isolation: MachineCreateIsolation | Unset = UNSET
    region: str | Unset = UNSET
    volumes: list[VolumeMount] | Unset = UNSET
    bucket_mounts: list[BucketMount] | Unset = UNSET
    sidecars: list[MachineSidecarCreate] | Unset = UNSET
    proxy_traffic_via_sidecar: MachineSidecarProxy | Unset = UNSET
    snapshot_id: str | Unset = UNSET
    snapshot_mounts: list[SnapshotMount] | Unset = UNSET
    count: int | Unset = 1
    capabilities: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.machine_create_gpu import MachineCreateGpu  # noqa: PLC0415

        name = self.name

        image = self.image

        image_id = self.image_id

        registry_auth: dict[str, Any] | Unset = UNSET
        if not isinstance(self.registry_auth, Unset):
            registry_auth = self.registry_auth.to_dict()

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        env: dict[str, Any] | Unset = UNSET
        if not isinstance(self.env, Unset):
            env = self.env.to_dict()

        model_access: dict[str, Any] | Unset = UNSET
        if not isinstance(self.model_access, Unset):
            model_access = self.model_access.to_dict()

        timeout_seconds = self.timeout_seconds

        ttl_seconds = self.ttl_seconds

        no_auto_stop = self.no_auto_stop

        environment = self.environment

        no_env = self.no_env

        auto_extend_on_prompt = self.auto_extend_on_prompt

        auto_extend_while_active = self.auto_extend_while_active

        expiring_warning_seconds = self.expiring_warning_seconds

        idle_timeout_seconds = self.idle_timeout_seconds

        queue_timeout_seconds = self.queue_timeout_seconds

        ports: list[int] | Unset = UNSET
        if not isinstance(self.ports, Unset):
            ports = self.ports

        ssh = self.ssh

        profile = self.profile

        agent: str | Unset = UNSET
        if not isinstance(self.agent, Unset):
            agent = self.agent.value

        agent_sign_in = self.agent_sign_in

        agents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.agents, Unset):
            agents = []
            for agents_item_data in self.agents:
                agents_item = agents_item_data.to_dict()
                agents.append(agents_item)

        private_network_id = self.private_network_id

        egress_secrets: list[str] | Unset = UNSET
        if not isinstance(self.egress_secrets, Unset):
            egress_secrets = self.egress_secrets

        machine_secrets: list[str] | Unset = UNSET
        if not isinstance(self.machine_secrets, Unset):
            machine_secrets = self.machine_secrets

        private_owner_only = self.private_owner_only

        workload_identity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.workload_identity, Unset):
            workload_identity = self.workload_identity.to_dict()

        network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.to_dict()

        provider: dict[str, Any] | Unset = UNSET
        if not isinstance(self.provider, Unset):
            provider = self.provider.to_dict()

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        webhook_url = self.webhook_url

        webhook_events: list[str] | Unset = UNSET
        if not isinstance(self.webhook_events, Unset):
            webhook_events = self.webhook_events

        webhook_secret = self.webhook_secret

        gpu: dict[str, Any] | str | Unset
        if isinstance(self.gpu, Unset):
            gpu = UNSET
        elif isinstance(self.gpu, MachineCreateGpu):
            gpu = self.gpu.to_dict()
        else:
            gpu = self.gpu

        os: str | Unset = UNSET
        if not isinstance(self.os, Unset):
            os = self.os.value

        allow_reserved_lease = self.allow_reserved_lease

        reservation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reservation, Unset):
            reservation = self.reservation.to_dict()

        persistent = self.persistent

        accept_storage_billing = self.accept_storage_billing

        max_storage_days = self.max_storage_days

        auto_delete_on_storage_expiry = self.auto_delete_on_storage_expiry

        command: list[str] | Unset = UNSET
        if not isinstance(self.command, Unset):
            command = self.command

        workdir = self.workdir

        architecture: str | Unset = UNSET
        if not isinstance(self.architecture, Unset):
            architecture = self.architecture.value

        isolation: str | Unset = UNSET
        if not isinstance(self.isolation, Unset):
            isolation = self.isolation.value

        region = self.region

        volumes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.volumes, Unset):
            volumes = []
            for volumes_item_data in self.volumes:
                volumes_item = volumes_item_data.to_dict()
                volumes.append(volumes_item)

        bucket_mounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bucket_mounts, Unset):
            bucket_mounts = []
            for bucket_mounts_item_data in self.bucket_mounts:
                bucket_mounts_item = bucket_mounts_item_data.to_dict()
                bucket_mounts.append(bucket_mounts_item)

        sidecars: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sidecars, Unset):
            sidecars = []
            for sidecars_item_data in self.sidecars:
                sidecars_item = sidecars_item_data.to_dict()
                sidecars.append(sidecars_item)

        proxy_traffic_via_sidecar: dict[str, Any] | Unset = UNSET
        if not isinstance(self.proxy_traffic_via_sidecar, Unset):
            proxy_traffic_via_sidecar = self.proxy_traffic_via_sidecar.to_dict()

        snapshot_id = self.snapshot_id

        snapshot_mounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.snapshot_mounts, Unset):
            snapshot_mounts = []
            for snapshot_mounts_item_data in self.snapshot_mounts:
                snapshot_mounts_item = snapshot_mounts_item_data.to_dict()
                snapshot_mounts.append(snapshot_mounts_item)

        count = self.count

        capabilities: list[str] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if image is not UNSET:
            field_dict["image"] = image
        if image_id is not UNSET:
            field_dict["image_id"] = image_id
        if registry_auth is not UNSET:
            field_dict["registry_auth"] = registry_auth
        if resources is not UNSET:
            field_dict["resources"] = resources
        if env is not UNSET:
            field_dict["env"] = env
        if model_access is not UNSET:
            field_dict["model_access"] = model_access
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds
        if ttl_seconds is not UNSET:
            field_dict["ttl_seconds"] = ttl_seconds
        if no_auto_stop is not UNSET:
            field_dict["no_auto_stop"] = no_auto_stop
        if environment is not UNSET:
            field_dict["environment"] = environment
        if no_env is not UNSET:
            field_dict["no_env"] = no_env
        if auto_extend_on_prompt is not UNSET:
            field_dict["auto_extend_on_prompt"] = auto_extend_on_prompt
        if auto_extend_while_active is not UNSET:
            field_dict["auto_extend_while_active"] = auto_extend_while_active
        if expiring_warning_seconds is not UNSET:
            field_dict["expiring_warning_seconds"] = expiring_warning_seconds
        if idle_timeout_seconds is not UNSET:
            field_dict["idle_timeout_seconds"] = idle_timeout_seconds
        if queue_timeout_seconds is not UNSET:
            field_dict["queue_timeout_seconds"] = queue_timeout_seconds
        if ports is not UNSET:
            field_dict["ports"] = ports
        if ssh is not UNSET:
            field_dict["ssh"] = ssh
        if profile is not UNSET:
            field_dict["profile"] = profile
        if agent is not UNSET:
            field_dict["agent"] = agent
        if agent_sign_in is not UNSET:
            field_dict["agent_sign_in"] = agent_sign_in
        if agents is not UNSET:
            field_dict["agents"] = agents
        if private_network_id is not UNSET:
            field_dict["private_network_id"] = private_network_id
        if egress_secrets is not UNSET:
            field_dict["egress_secrets"] = egress_secrets
        if machine_secrets is not UNSET:
            field_dict["machine_secrets"] = machine_secrets
        if private_owner_only is not UNSET:
            field_dict["private_owner_only"] = private_owner_only
        if workload_identity is not UNSET:
            field_dict["workload_identity"] = workload_identity
        if network is not UNSET:
            field_dict["network"] = network
        if provider is not UNSET:
            field_dict["provider"] = provider
        if labels is not UNSET:
            field_dict["labels"] = labels
        if webhook_url is not UNSET:
            field_dict["webhook_url"] = webhook_url
        if webhook_events is not UNSET:
            field_dict["webhook_events"] = webhook_events
        if webhook_secret is not UNSET:
            field_dict["webhook_secret"] = webhook_secret
        if gpu is not UNSET:
            field_dict["gpu"] = gpu
        if os is not UNSET:
            field_dict["os"] = os
        if allow_reserved_lease is not UNSET:
            field_dict["allow_reserved_lease"] = allow_reserved_lease
        if reservation is not UNSET:
            field_dict["reservation"] = reservation
        if persistent is not UNSET:
            field_dict["persistent"] = persistent
        if accept_storage_billing is not UNSET:
            field_dict["accept_storage_billing"] = accept_storage_billing
        if max_storage_days is not UNSET:
            field_dict["max_storage_days"] = max_storage_days
        if auto_delete_on_storage_expiry is not UNSET:
            field_dict["auto_delete_on_storage_expiry"] = auto_delete_on_storage_expiry
        if command is not UNSET:
            field_dict["command"] = command
        if workdir is not UNSET:
            field_dict["workdir"] = workdir
        if architecture is not UNSET:
            field_dict["architecture"] = architecture
        if isolation is not UNSET:
            field_dict["isolation"] = isolation
        if region is not UNSET:
            field_dict["region"] = region
        if volumes is not UNSET:
            field_dict["volumes"] = volumes
        if bucket_mounts is not UNSET:
            field_dict["bucket_mounts"] = bucket_mounts
        if sidecars is not UNSET:
            field_dict["sidecars"] = sidecars
        if proxy_traffic_via_sidecar is not UNSET:
            field_dict["proxy_traffic_via_sidecar"] = proxy_traffic_via_sidecar
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id
        if snapshot_mounts is not UNSET:
            field_dict["snapshot_mounts"] = snapshot_mounts
        if count is not UNSET:
            field_dict["count"] = count
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bucket_mount import BucketMount  # noqa: PLC0415
        from ..models.machine_agent_spec import MachineAgentSpec  # noqa: PLC0415
        from ..models.machine_create_env import MachineCreateEnv  # noqa: PLC0415
        from ..models.machine_create_gpu import MachineCreateGpu  # noqa: PLC0415
        from ..models.machine_create_labels import MachineCreateLabels  # noqa: PLC0415
        from ..models.machine_create_network import MachineCreateNetwork  # noqa: PLC0415
        from ..models.machine_create_reservation import MachineCreateReservation  # noqa: PLC0415
        from ..models.machine_model_access import MachineModelAccess  # noqa: PLC0415
        from ..models.machine_routing import MachineRouting  # noqa: PLC0415
        from ..models.machine_sidecar_create import MachineSidecarCreate  # noqa: PLC0415
        from ..models.machine_sidecar_proxy import MachineSidecarProxy  # noqa: PLC0415
        from ..models.registry_auth import RegistryAuth  # noqa: PLC0415
        from ..models.resources import Resources  # noqa: PLC0415
        from ..models.snapshot_mount import SnapshotMount  # noqa: PLC0415
        from ..models.volume_mount import VolumeMount  # noqa: PLC0415
        from ..models.workload_identity_request import WorkloadIdentityRequest  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        image = d.pop("image", UNSET)

        image_id = d.pop("image_id", UNSET)

        _registry_auth = d.pop("registry_auth", UNSET)
        registry_auth: RegistryAuth | Unset
        if isinstance(_registry_auth, Unset):
            registry_auth = UNSET
        else:
            registry_auth = RegistryAuth.from_dict(_registry_auth)

        _resources = d.pop("resources", UNSET)
        resources: Resources | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = Resources.from_dict(_resources)

        _env = d.pop("env", UNSET)
        env: MachineCreateEnv | Unset
        if isinstance(_env, Unset):
            env = UNSET
        else:
            env = MachineCreateEnv.from_dict(_env)

        _model_access = d.pop("model_access", UNSET)
        model_access: MachineModelAccess | Unset
        if isinstance(_model_access, Unset):
            model_access = UNSET
        else:
            model_access = MachineModelAccess.from_dict(_model_access)

        timeout_seconds = d.pop("timeout_seconds", UNSET)

        ttl_seconds = d.pop("ttl_seconds", UNSET)

        no_auto_stop = d.pop("no_auto_stop", UNSET)

        environment = d.pop("environment", UNSET)

        no_env = d.pop("no_env", UNSET)

        auto_extend_on_prompt = d.pop("auto_extend_on_prompt", UNSET)

        auto_extend_while_active = d.pop("auto_extend_while_active", UNSET)

        expiring_warning_seconds = d.pop("expiring_warning_seconds", UNSET)

        idle_timeout_seconds = d.pop("idle_timeout_seconds", UNSET)

        queue_timeout_seconds = d.pop("queue_timeout_seconds", UNSET)

        ports = cast(list[int], d.pop("ports", UNSET))

        ssh = d.pop("ssh", UNSET)

        profile = d.pop("profile", UNSET)

        _agent = d.pop("agent", UNSET)
        agent: Agent | Unset
        if isinstance(_agent, Unset):
            agent = UNSET
        else:
            agent = Agent(_agent)

        agent_sign_in = d.pop("agent_sign_in", UNSET)

        _agents = d.pop("agents", UNSET)
        agents: list[MachineAgentSpec] | Unset = UNSET
        if _agents is not UNSET:
            agents = []
            for agents_item_data in _agents:
                agents_item = MachineAgentSpec.from_dict(agents_item_data)

                agents.append(agents_item)

        private_network_id = d.pop("private_network_id", UNSET)

        egress_secrets = cast(list[str], d.pop("egress_secrets", UNSET))

        machine_secrets = cast(list[str], d.pop("machine_secrets", UNSET))

        private_owner_only = d.pop("private_owner_only", UNSET)

        _workload_identity = d.pop("workload_identity", UNSET)
        workload_identity: WorkloadIdentityRequest | Unset
        if isinstance(_workload_identity, Unset):
            workload_identity = UNSET
        else:
            workload_identity = WorkloadIdentityRequest.from_dict(_workload_identity)

        _network = d.pop("network", UNSET)
        network: MachineCreateNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = MachineCreateNetwork.from_dict(_network)

        _provider = d.pop("provider", UNSET)
        provider: MachineRouting | Unset
        if isinstance(_provider, Unset):
            provider = UNSET
        else:
            provider = MachineRouting.from_dict(_provider)

        _labels = d.pop("labels", UNSET)
        labels: MachineCreateLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = MachineCreateLabels.from_dict(_labels)

        webhook_url = d.pop("webhook_url", UNSET)

        webhook_events = cast(list[str], d.pop("webhook_events", UNSET))

        webhook_secret = d.pop("webhook_secret", UNSET)

        def _parse_gpu(data: object) -> MachineCreateGpu | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gpu_type_1 = MachineCreateGpu.from_dict(data)

                return gpu_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MachineCreateGpu | str | Unset, data)

        gpu = _parse_gpu(d.pop("gpu", UNSET))

        _os = d.pop("os", UNSET)
        os: MachineCreateOs | Unset
        if isinstance(_os, Unset):
            os = UNSET
        else:
            os = MachineCreateOs(_os)

        allow_reserved_lease = d.pop("allow_reserved_lease", UNSET)

        _reservation = d.pop("reservation", UNSET)
        reservation: MachineCreateReservation | Unset
        if isinstance(_reservation, Unset):
            reservation = UNSET
        else:
            reservation = MachineCreateReservation.from_dict(_reservation)

        persistent = d.pop("persistent", UNSET)

        accept_storage_billing = d.pop("accept_storage_billing", UNSET)

        max_storage_days = d.pop("max_storage_days", UNSET)

        auto_delete_on_storage_expiry = d.pop("auto_delete_on_storage_expiry", UNSET)

        command = cast(list[str], d.pop("command", UNSET))

        workdir = d.pop("workdir", UNSET)

        _architecture = d.pop("architecture", UNSET)
        architecture: MachineCreateArchitecture | Unset
        if isinstance(_architecture, Unset):
            architecture = UNSET
        else:
            architecture = MachineCreateArchitecture(_architecture)

        _isolation = d.pop("isolation", UNSET)
        isolation: MachineCreateIsolation | Unset
        if isinstance(_isolation, Unset):
            isolation = UNSET
        else:
            isolation = MachineCreateIsolation(_isolation)

        region = d.pop("region", UNSET)

        _volumes = d.pop("volumes", UNSET)
        volumes: list[VolumeMount] | Unset = UNSET
        if _volumes is not UNSET:
            volumes = []
            for volumes_item_data in _volumes:
                volumes_item = VolumeMount.from_dict(volumes_item_data)

                volumes.append(volumes_item)

        _bucket_mounts = d.pop("bucket_mounts", UNSET)
        bucket_mounts: list[BucketMount] | Unset = UNSET
        if _bucket_mounts is not UNSET:
            bucket_mounts = []
            for bucket_mounts_item_data in _bucket_mounts:
                bucket_mounts_item = BucketMount.from_dict(bucket_mounts_item_data)

                bucket_mounts.append(bucket_mounts_item)

        _sidecars = d.pop("sidecars", UNSET)
        sidecars: list[MachineSidecarCreate] | Unset = UNSET
        if _sidecars is not UNSET:
            sidecars = []
            for sidecars_item_data in _sidecars:
                sidecars_item = MachineSidecarCreate.from_dict(sidecars_item_data)

                sidecars.append(sidecars_item)

        _proxy_traffic_via_sidecar = d.pop("proxy_traffic_via_sidecar", UNSET)
        proxy_traffic_via_sidecar: MachineSidecarProxy | Unset
        if isinstance(_proxy_traffic_via_sidecar, Unset):
            proxy_traffic_via_sidecar = UNSET
        else:
            proxy_traffic_via_sidecar = MachineSidecarProxy.from_dict(_proxy_traffic_via_sidecar)

        snapshot_id = d.pop("snapshot_id", UNSET)

        _snapshot_mounts = d.pop("snapshot_mounts", UNSET)
        snapshot_mounts: list[SnapshotMount] | Unset = UNSET
        if _snapshot_mounts is not UNSET:
            snapshot_mounts = []
            for snapshot_mounts_item_data in _snapshot_mounts:
                snapshot_mounts_item = SnapshotMount.from_dict(snapshot_mounts_item_data)

                snapshot_mounts.append(snapshot_mounts_item)

        count = d.pop("count", UNSET)

        capabilities = cast(list[str], d.pop("capabilities", UNSET))

        machine_create = cls(
            name=name,
            image=image,
            image_id=image_id,
            registry_auth=registry_auth,
            resources=resources,
            env=env,
            model_access=model_access,
            timeout_seconds=timeout_seconds,
            ttl_seconds=ttl_seconds,
            no_auto_stop=no_auto_stop,
            environment=environment,
            no_env=no_env,
            auto_extend_on_prompt=auto_extend_on_prompt,
            auto_extend_while_active=auto_extend_while_active,
            expiring_warning_seconds=expiring_warning_seconds,
            idle_timeout_seconds=idle_timeout_seconds,
            queue_timeout_seconds=queue_timeout_seconds,
            ports=ports,
            ssh=ssh,
            profile=profile,
            agent=agent,
            agent_sign_in=agent_sign_in,
            agents=agents,
            private_network_id=private_network_id,
            egress_secrets=egress_secrets,
            machine_secrets=machine_secrets,
            private_owner_only=private_owner_only,
            workload_identity=workload_identity,
            network=network,
            provider=provider,
            labels=labels,
            webhook_url=webhook_url,
            webhook_events=webhook_events,
            webhook_secret=webhook_secret,
            gpu=gpu,
            os=os,
            allow_reserved_lease=allow_reserved_lease,
            reservation=reservation,
            persistent=persistent,
            accept_storage_billing=accept_storage_billing,
            max_storage_days=max_storage_days,
            auto_delete_on_storage_expiry=auto_delete_on_storage_expiry,
            command=command,
            workdir=workdir,
            architecture=architecture,
            isolation=isolation,
            region=region,
            volumes=volumes,
            bucket_mounts=bucket_mounts,
            sidecars=sidecars,
            proxy_traffic_via_sidecar=proxy_traffic_via_sidecar,
            snapshot_id=snapshot_id,
            snapshot_mounts=snapshot_mounts,
            count=count,
            capabilities=capabilities,
        )

        machine_create.additional_properties = d
        return machine_create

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
