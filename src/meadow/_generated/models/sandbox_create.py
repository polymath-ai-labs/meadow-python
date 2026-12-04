from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent import Agent
from ..models.sandbox_create_isolation import SandboxCreateIsolation
from ..models.sandbox_create_os import SandboxCreateOs
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resources import Resources
    from ..models.sandbox_create_env import SandboxCreateEnv
    from ..models.sandbox_create_gpu import SandboxCreateGpu
    from ..models.sandbox_create_labels import SandboxCreateLabels
    from ..models.sandbox_create_network import SandboxCreateNetwork
    from ..models.sandbox_create_registry_auth import SandboxCreateRegistryAuth
    from ..models.sandbox_create_reservation import SandboxCreateReservation
    from ..models.sandbox_routing import SandboxRouting
    from ..models.volume_mount import VolumeMount


T = TypeVar("T", bound="SandboxCreate")


@_attrs_define
class SandboxCreate:
    """Send at most one of `image`, `image_id` or `snapshot_id`. With none of them, each
    provider starts its default image: `daytonaio/sandbox:0.11.0` on Daytona and
    `python:3.12-slim` on Modal. Unknown fields and `null` values return 400.

        Attributes:
            name (str | Unset): A label for people. It need not be unique. Must not be empty when sent.
            image (str | Unset): A registry image both providers can pull, with its tag. On Modal the image's default
                command must keep running. If it exits, the sandbox becomes `failed` with `provider_lost`.

                Or a Meadow image id. A value that is exactly `img_` followed by 24 lowercase hex
                digits, with no tag, digest or `/`, and that names an image of this project, starts
                that image as `image_id` does. Any other value stays a registry reference, so a name
                such as `img_runner:stable` keeps its meaning. Sending both `image` and `image_id`
                returns 400, as before.

                Left out, with no `image_id` or `snapshot_id`, each provider starts its default
                image: `daytonaio/sandbox:0.11.0` on Daytona (it has the desktop packages),
                `python:3.12-slim` on Modal, Vercel's managed
                `vcr.vercel.com/vercel/sandbox/universal:latest` on Vercel and
                `blaxel/base-image:latest` on Blaxel and `instabox/agent-browser:latest`
                (InstaBox's default template) on InstaBox. E2B has no default image
                in Meadow yet and is skipped with an `unsupported` attempt. The sandbox's `image` says which image it got. An
                empty
                string returns 400.
            image_id (str | Unset): An image built with `POST /v1/images`. Providers where its build is `ready` start
                at once. A provider with no build yet builds it first, which counts toward
                `create_timeout_seconds`. A provider whose build `failed` is skipped.

                Daytona fixes resources on a snapshot. Meadow keeps one Daytona snapshot per
                image and size (`cpu`, `memory_mb`, `disk_mb`, GPU count and type). The first
                sandbox that asks for a new size makes the snapshot from the image's own
                build, which counts toward `create_timeout_seconds`, and the served attempt's
                `detail` says `provider built a copy of the image for this size`. Later
                sandboxes of that size start at once. A size Daytona cannot serve skips
                Daytona with an `unsupported` attempt that carries Daytona's reason.
            registry_auth (SandboxCreateRegistryAuth | Unset): Login for a private `image`. Both fields are required when it
                is sent. Needs `image`, and cannot be combined with `image_id` or a Meadow image id in `image`. Daytona does not
                support it and is skipped. To give the login once, build the image with `POST /v1/images` and its own
                `registry_auth`, then start sandboxes from the image id.
            resources (Resources | Unset): The size of the sandbox. Unknown fields return 400.
            env (SandboxCreateEnv | Unset): Environment variables for every command in the sandbox. Keys must not be empty.
                Values are never returned by the API.
            timeout_seconds (int | Unset): Longest lifetime, in seconds, from 1 to 86400 (24 hours). The sandbox is
                terminated when it passes. Meadow enforces this itself. Where the provider
                has its own lifetime setting, Meadow sets that too, so the sandbox still ends
                if Meadow is down. A value above 86400 returns 400. A value below 10 skips
                Modal. The default is one hour, so a long job must send this field. Nothing
                else in Meadow ends a running sandbox earlier, apart from
                `idle_timeout_seconds` when you send it, and a spent dollar `limit` on a
                key with `limit_action` `stop_sandboxes`. A vendor whose own lifetime limit
                for your account is lower than `timeout_seconds` is skipped with an
                `unsupported` attempt that says so (checked on Daytona, which reports the
                time it will end a sandbox).

                Leave it out with `capabilities: ["always_on"]`: such a sandbox has no end
                time, and sending `timeout_seconds` with it returns 400. `null` still returns
                400.
                 Default: 3600.
            idle_timeout_seconds (int | Unset): Terminate after this many seconds with no API call for the sandbox and no
                background command running. At least 1. Left out, the sandbox never ends for
                being idle. A foreground or streamed `exec` call, a file upload, and a file
                download count as activity for as long as they are open.

                With `capabilities: ["always_on"]` the idle timeout is on by default: left
                out, it is 3600. An idle always-on sandbox is paused, not ended, on a
                provider that can pause, and its `status_reason` reads `idle`. `0` turns the
                idle timeout off, and is accepted only with `always_on`.
            ports (list[int] | Unset): Ports inside the sandbox to make reachable from outside. They must be listed here:
                a port cannot be opened after create. Get the address with
                `GET /v1/sandboxes/{sandbox_id}/ports/{port}`.
            ssh (bool | Unset): Make the sandbox reachable over SSH. It must be set here: SSH cannot be turned on
                after create. Get the address and key with `POST /v1/sandboxes/{sandbox_id}/ssh`.
                 Default: False.
            agent (Agent | Unset): Start the sandbox with this coding agent signed in, using a sign-in the
                project stores (`PUT /v1/agent-credentials/{agent}`). The sandbox's
                `agent_sign_in` says which one. For `codex`, Meadow writes the stored
                `auth.json` to `$HOME/.codex/auth.json` of the sandbox's default user, mode
                0600. For `claude-code`, Meadow sets `CLAUDE_CODE_OAUTH_TOKEN` in the `env`
                of `$HOME/.claude/settings.json` (mode 0600), keeping any other settings the
                image has there, so `claude -p` in any `exec` runs on that Claude account.
                Both happen before the sandbox becomes `running`. A `claude-code` sign-in
                belongs to the person who stored it: only that person, or a key they
                created, can start a sandbox with it, and the pick without
                `agent_sign_in` takes only that person's sign-ins. Another key, or a key
                no person created, gets 403 `agent_sign_in_not_yours`. Commands run as another
                `user` do not see the sign-in. Meadow does not install the agent: use an
                image that has it, or install it with `exec`. Returns 400
                `parameter_invalid` when the project stores no sign-in for the agent. With
                `codex`, also when `env` sets `CODEX_API_KEY` or `CODEX_HOME`. With
                `claude-code`, also when `env` or `model_access.env_aliases` sets
                `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_BASE_URL`,
                `CLAUDE_CODE_OAUTH_TOKEN`, `CLAUDE_CONFIG_DIR`, `CLAUDE_CODE_USE_BEDROCK`,
                `CLAUDE_CODE_USE_VERTEX` or `CLAUDE_CODE_USE_FOUNDRY`, each of which would
                make Claude Code use another credential or send the token elsewhere. If
                Meadow cannot write the file, the attempt fails and the create moves on to
                the next provider.
            agent_sign_in (str | Unset): With `agent`, the name of the stored sign-in to use. Left out, Meadow picks
                the caller's own sign-in for the agent that no create has used for
                longest, so creates spread across that person's sign-ins. A `codex` sign-in is always named
                `default`. Returns 400 `parameter_invalid` when the project has no sign-in
                with this name, and when `agent` is left out.
            network (SandboxCreateNetwork | Unset): Outbound network rules. Left out, outbound traffic is open. `block_all`
                cannot be combined with the allow lists. On Modal `block_all` also blocks
                inbound connections, so Modal is skipped for `block_all` with `ports` or
                `ssh: true`. Daytona cannot combine
                `allow_domains` with `allow_cidrs`, takes at most 10 `allow_cidrs` entries
                and 100 `allow_domains` entries, and takes IPv4 ranges only. It is skipped
                for a request outside those limits. The rules can be replaced later with
                `PATCH /v1/sandboxes/{sandbox_id}`. On Modal that works only for a sandbox
                created with `allow_domains` or `allow_cidrs`: see that operation.
            provider (SandboxRouting | Unset): Which sandbox providers may host a sandbox, and in what order. Send it as
                `provider` on `POST /v1/sandboxes`, or store it on a project as
                `routing.sandboxes`. A field set on the request replaces the same field from the
                project. A provider that cannot meet the request (GPU type, lifetime, network
                rule, private registry) is skipped and recorded in `attempts` as `unsupported`.
            labels (SandboxCreateLabels | Unset): Your own key and value pairs, returned with the sandbox and usable as a
                filter on `GET /v1/sandboxes`. Keys must not be empty.
            webhook_url (str | Unset): Where to send this sandbox's status events. Must be `https`, and its host must
                resolve now, only to public addresses. Left out, the project's `webhook_url` is used.
            gpu (SandboxCreateGpu | str | Unset): The GPUs to attach. A string such as `H100` means one GPU of that type. An
                object is the same as `resources.gpu`. When both are sent they must ask for the
                same types in the same order and the same count, or the call returns 400
                `parameter_invalid`. The sandbox returns the GPUs in both `gpu` and
                `resources.gpu`.
            os (SandboxCreateOs | Unset): The guest operating system. `linux` is the default of every provider.
                `macos` runs on Daytona only where the `sandbox-macos` feature flag is on, else
                it returns 403 `feature_disabled`; and only with
                `reservation.accept_minimum_charge: true`, because each such create buys a Mac
                for at least 24 hours (see `reservation`). `windows` leaves no provider and
                returns 400 `no_eligible_provider`.
            reservation (SandboxCreateReservation | Unset): Only with `os: "macos"`; with any other `os` the call returns
                400
                `parameter_invalid`. A macOS create buys one Mac for one period of at least 24
                hours, Apple's minimum lease. The provider charges the whole period when it
                sells the Mac, even when the sandbox ends early, never starts, or is deleted
                within the hour. Meadow buys the Mac with automatic renewal off, so the
                reservation ends with its period and nothing renews. The create holds the whole
                period's price against the key's limit and hard budgets, so a key with less
                room left is refused with 402 before anything is bought. A macOS create takes
                `count` 1 only.
            isolation (SandboxCreateIsolation | Unset): The weakest isolation the sandbox may get, ordered `container`,
                `gvisor`, `vm`.
                A provider configuration below it is left out, with reason `isolation`.
                Meadow's Daytona sandboxes are `container`. Modal runs `gvisor` by default and
                `vm` with `provider.options.modal.runtime: "vm"`, so `isolation: "vm"` sends a
                Modal create to its VM runtime, unless `provider.options.modal.runtime` says
                `gvisor`, which leaves Modal out. With a GPU in the request, a configuration
                with no GPU types is left out. Left out, each provider uses its default
                configuration.
            volumes (list[VolumeMount] | Unset): Volumes to mount, at most 8. A volume bound to a provider keeps the create
                on
                that provider and key. Every unbound volume in the request is bound to one
                provider and key, the one the create picks, in one step before any sandbox
                starts, so every copy of a `count` batch mounts the same volumes. A volume
                bound elsewhere leaves that provider out with reason `volume_on_other_provider`.
            snapshot_id (str | Unset): Start from a snapshot taken with `POST /v1/sandboxes/{sandbox_id}/snapshot`,
                instead of `image` or `image_id`. The create runs only on the snapshot's
                provider and key. The snapshot must be `ready`. Resources left out are the
                snapshot's. On Daytona, and for a memory snapshot on Modal, different
                resources return 400. Other providers leave the route with reason
                `snapshot_on_other_provider`.
            count (int | Unset): How many sandboxes to start from this request, from 1 to 20. Above 1 the answer
                is a batch (`object: list`): one entry per copy, in order, each with its sandbox
                or the error that kept it from being created. Each copy is its own sandbox.
                The `max_sandboxes` limits and dollar limits are checked for the whole batch
                before anything starts. One `Idempotency-Key` covers the batch.
                 Default: 1.
            capabilities (list[str] | Unset): Keep only providers with a configuration that has every capability named here.
                `GET /v1/providers` lists the names, what they mean, and which configuration
                has each. An unknown name returns 400 `parameter_invalid`. When the
                capabilities leave no provider in the route, the call returns 400 with code
                `no_eligible_provider` and `details.excluded` (as `excluded` in
                `POST /v1/sandboxes/route`), and creates nothing.

                When a provider's default configuration lacks a capability and another of its
                configurations has them all, Meadow uses that one. `docker` on Modal sets
                `runtime: "vm"`, and a `provider.options.modal.runtime` of `gvisor` leaves
                Modal out instead. On Modal, `memory_snapshot` also turns on memory snapshots
                for this sandbox: Modal allows that only at create, and not with a GPU. On
                Daytona, `pause` also makes Daytona keep the sandbox when it stops, which
                Daytona allows only at create: a sandbox created without it cannot pause.

                `ssh` also turns SSH on, as `ssh: true` does. `ports` only filters: list the
                ports in `ports` as before. `volumes` filters providers now, and the routes that use it are not
                available yet (see Known limits). `desktop` routes the create to Daytona.
                `desktop_stream` does too, where the `desktop-stream` feature flag is on; where it
                is off, asking for it returns 403 `feature_disabled`.
                Meadow does not check the image at create: the desktop routes say what an
                image lacks on first use.

                `always_on` asks for a sandbox with no end time. Leave `timeout_seconds` out.
                Only Daytona lists it. The project must allow it with
                `max_always_on_sandboxes`, which is 0 until an admin raises it, and the
                account needs the feature turned on (403 `feature_disabled` otherwise). The
                sandbox costs money for as long as it runs or is paused, with no end:
                Meadow holds 24 hours of its list price against the key's `limit` and the
                hard budgets, and renews the hold about every 22 hours, charging the time it
                ran. When the next 24 hours do not fit, or the key that created the sandbox
                is revoked, expired or disabled, Meadow pauses the sandbox (or ends it on a
                provider that cannot pause) and says why in `status_reason`. `model_access`
                and `sandbox_access` cannot be combined with it yet.
    """

    name: str | Unset = UNSET
    image: str | Unset = UNSET
    image_id: str | Unset = UNSET
    registry_auth: SandboxCreateRegistryAuth | Unset = UNSET
    resources: Resources | Unset = UNSET
    env: SandboxCreateEnv | Unset = _attrs_field(default=UNSET, repr=False)
    timeout_seconds: int | Unset = 3600
    idle_timeout_seconds: int | Unset = UNSET
    ports: list[int] | Unset = UNSET
    ssh: bool | Unset = False
    agent: Agent | Unset = UNSET
    agent_sign_in: str | Unset = UNSET
    network: SandboxCreateNetwork | Unset = UNSET
    provider: SandboxRouting | Unset = UNSET
    labels: SandboxCreateLabels | Unset = UNSET
    webhook_url: str | Unset = UNSET
    gpu: SandboxCreateGpu | str | Unset = UNSET
    os: SandboxCreateOs | Unset = UNSET
    reservation: SandboxCreateReservation | Unset = UNSET
    isolation: SandboxCreateIsolation | Unset = UNSET
    volumes: list[VolumeMount] | Unset = UNSET
    snapshot_id: str | Unset = UNSET
    count: int | Unset = 1
    capabilities: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.sandbox_create_gpu import SandboxCreateGpu  # noqa: PLC0415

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

        timeout_seconds = self.timeout_seconds

        idle_timeout_seconds = self.idle_timeout_seconds

        ports: list[int] | Unset = UNSET
        if not isinstance(self.ports, Unset):
            ports = self.ports

        ssh = self.ssh

        agent: str | Unset = UNSET
        if not isinstance(self.agent, Unset):
            agent = self.agent.value

        agent_sign_in = self.agent_sign_in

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

        gpu: dict[str, Any] | str | Unset
        if isinstance(self.gpu, Unset):
            gpu = UNSET
        elif isinstance(self.gpu, SandboxCreateGpu):
            gpu = self.gpu.to_dict()
        else:
            gpu = self.gpu

        os: str | Unset = UNSET
        if not isinstance(self.os, Unset):
            os = self.os.value

        reservation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reservation, Unset):
            reservation = self.reservation.to_dict()

        isolation: str | Unset = UNSET
        if not isinstance(self.isolation, Unset):
            isolation = self.isolation.value

        volumes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.volumes, Unset):
            volumes = []
            for volumes_item_data in self.volumes:
                volumes_item = volumes_item_data.to_dict()
                volumes.append(volumes_item)

        snapshot_id = self.snapshot_id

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
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds
        if idle_timeout_seconds is not UNSET:
            field_dict["idle_timeout_seconds"] = idle_timeout_seconds
        if ports is not UNSET:
            field_dict["ports"] = ports
        if ssh is not UNSET:
            field_dict["ssh"] = ssh
        if agent is not UNSET:
            field_dict["agent"] = agent
        if agent_sign_in is not UNSET:
            field_dict["agent_sign_in"] = agent_sign_in
        if network is not UNSET:
            field_dict["network"] = network
        if provider is not UNSET:
            field_dict["provider"] = provider
        if labels is not UNSET:
            field_dict["labels"] = labels
        if webhook_url is not UNSET:
            field_dict["webhook_url"] = webhook_url
        if gpu is not UNSET:
            field_dict["gpu"] = gpu
        if os is not UNSET:
            field_dict["os"] = os
        if reservation is not UNSET:
            field_dict["reservation"] = reservation
        if isolation is not UNSET:
            field_dict["isolation"] = isolation
        if volumes is not UNSET:
            field_dict["volumes"] = volumes
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id
        if count is not UNSET:
            field_dict["count"] = count
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resources import Resources  # noqa: PLC0415
        from ..models.sandbox_create_env import SandboxCreateEnv  # noqa: PLC0415
        from ..models.sandbox_create_gpu import SandboxCreateGpu  # noqa: PLC0415
        from ..models.sandbox_create_labels import SandboxCreateLabels  # noqa: PLC0415
        from ..models.sandbox_create_network import SandboxCreateNetwork  # noqa: PLC0415
        from ..models.sandbox_create_registry_auth import SandboxCreateRegistryAuth  # noqa: PLC0415
        from ..models.sandbox_create_reservation import SandboxCreateReservation  # noqa: PLC0415
        from ..models.sandbox_routing import SandboxRouting  # noqa: PLC0415
        from ..models.volume_mount import VolumeMount  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        image = d.pop("image", UNSET)

        image_id = d.pop("image_id", UNSET)

        _registry_auth = d.pop("registry_auth", UNSET)
        registry_auth: SandboxCreateRegistryAuth | Unset
        if isinstance(_registry_auth, Unset):
            registry_auth = UNSET
        else:
            registry_auth = SandboxCreateRegistryAuth.from_dict(_registry_auth)

        _resources = d.pop("resources", UNSET)
        resources: Resources | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = Resources.from_dict(_resources)

        _env = d.pop("env", UNSET)
        env: SandboxCreateEnv | Unset
        if isinstance(_env, Unset):
            env = UNSET
        else:
            env = SandboxCreateEnv.from_dict(_env)

        timeout_seconds = d.pop("timeout_seconds", UNSET)

        idle_timeout_seconds = d.pop("idle_timeout_seconds", UNSET)

        ports = cast(list[int], d.pop("ports", UNSET))

        ssh = d.pop("ssh", UNSET)

        _agent = d.pop("agent", UNSET)
        agent: Agent | Unset
        if isinstance(_agent, Unset):
            agent = UNSET
        else:
            agent = Agent(_agent)

        agent_sign_in = d.pop("agent_sign_in", UNSET)

        _network = d.pop("network", UNSET)
        network: SandboxCreateNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = SandboxCreateNetwork.from_dict(_network)

        _provider = d.pop("provider", UNSET)
        provider: SandboxRouting | Unset
        if isinstance(_provider, Unset):
            provider = UNSET
        else:
            provider = SandboxRouting.from_dict(_provider)

        _labels = d.pop("labels", UNSET)
        labels: SandboxCreateLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = SandboxCreateLabels.from_dict(_labels)

        webhook_url = d.pop("webhook_url", UNSET)

        def _parse_gpu(data: object) -> SandboxCreateGpu | str | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gpu_type_1 = SandboxCreateGpu.from_dict(data)

                return gpu_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(SandboxCreateGpu | str | Unset, data)

        gpu = _parse_gpu(d.pop("gpu", UNSET))

        _os = d.pop("os", UNSET)
        os: SandboxCreateOs | Unset
        if isinstance(_os, Unset):
            os = UNSET
        else:
            os = SandboxCreateOs(_os)

        _reservation = d.pop("reservation", UNSET)
        reservation: SandboxCreateReservation | Unset
        if isinstance(_reservation, Unset):
            reservation = UNSET
        else:
            reservation = SandboxCreateReservation.from_dict(_reservation)

        _isolation = d.pop("isolation", UNSET)
        isolation: SandboxCreateIsolation | Unset
        if isinstance(_isolation, Unset):
            isolation = UNSET
        else:
            isolation = SandboxCreateIsolation(_isolation)

        _volumes = d.pop("volumes", UNSET)
        volumes: list[VolumeMount] | Unset = UNSET
        if _volumes is not UNSET:
            volumes = []
            for volumes_item_data in _volumes:
                volumes_item = VolumeMount.from_dict(volumes_item_data)

                volumes.append(volumes_item)

        snapshot_id = d.pop("snapshot_id", UNSET)

        count = d.pop("count", UNSET)

        capabilities = cast(list[str], d.pop("capabilities", UNSET))

        sandbox_create = cls(
            name=name,
            image=image,
            image_id=image_id,
            registry_auth=registry_auth,
            resources=resources,
            env=env,
            timeout_seconds=timeout_seconds,
            idle_timeout_seconds=idle_timeout_seconds,
            ports=ports,
            ssh=ssh,
            agent=agent,
            agent_sign_in=agent_sign_in,
            network=network,
            provider=provider,
            labels=labels,
            webhook_url=webhook_url,
            gpu=gpu,
            os=os,
            reservation=reservation,
            isolation=isolation,
            volumes=volumes,
            snapshot_id=snapshot_id,
            count=count,
            capabilities=capabilities,
        )

        sandbox_create.additional_properties = d
        return sandbox_create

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
