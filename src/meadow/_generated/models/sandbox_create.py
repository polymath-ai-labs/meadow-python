from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resources import Resources
    from ..models.sandbox_create_env import SandboxCreateEnv
    from ..models.sandbox_create_labels import SandboxCreateLabels
    from ..models.sandbox_create_network import SandboxCreateNetwork
    from ..models.sandbox_create_registry_auth import SandboxCreateRegistryAuth
    from ..models.sandbox_routing import SandboxRouting


T = TypeVar("T", bound="SandboxCreate")


@_attrs_define
class SandboxCreate:
    """Exactly one of `image` or `image_id` is required. Unknown fields and `null` values return 400.

    Attributes:
        name (str | Unset): A label for people. It need not be unique. Must not be empty when sent.
        image (str | Unset): A registry image both providers can pull, with its tag. On Modal the image's default
            command must keep running. If it exits, the sandbox becomes `failed` with `provider_lost`.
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
            is sent. Cannot be combined with `image_id`. Daytona does not support it and is skipped.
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
             Default: 3600.
        idle_timeout_seconds (int | Unset): Terminate after this many seconds with no API call for the sandbox and no
            background command running. At least 1. Left out, the sandbox never ends for
            being idle. A foreground or streamed `exec` call, a file upload, and a file
            download count as activity for as long as they are open.
        ports (list[int] | Unset): Ports inside the sandbox to make reachable from outside. They must be listed here:
            a port cannot be opened after create. Get the address with
            `GET /v1/sandboxes/{sandbox_id}/ports/{port}`.
        ssh (bool | Unset): Make the sandbox reachable over SSH. It must be set here: SSH cannot be turned on
            after create. Get the address and key with `POST /v1/sandboxes/{sandbox_id}/ssh`.
             Default: False.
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
    network: SandboxCreateNetwork | Unset = UNSET
    provider: SandboxRouting | Unset = UNSET
    labels: SandboxCreateLabels | Unset = UNSET
    webhook_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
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
        if network is not UNSET:
            field_dict["network"] = network
        if provider is not UNSET:
            field_dict["provider"] = provider
        if labels is not UNSET:
            field_dict["labels"] = labels
        if webhook_url is not UNSET:
            field_dict["webhook_url"] = webhook_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resources import Resources  # noqa: PLC0415
        from ..models.sandbox_create_env import SandboxCreateEnv  # noqa: PLC0415
        from ..models.sandbox_create_labels import SandboxCreateLabels  # noqa: PLC0415
        from ..models.sandbox_create_network import SandboxCreateNetwork  # noqa: PLC0415
        from ..models.sandbox_create_registry_auth import SandboxCreateRegistryAuth  # noqa: PLC0415
        from ..models.sandbox_routing import SandboxRouting  # noqa: PLC0415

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
            network=network,
            provider=provider,
            labels=labels,
            webhook_url=webhook_url,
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
