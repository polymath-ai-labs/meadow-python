from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_env_update import MachineEnvUpdate
    from ..models.machine_update_labels import MachineUpdateLabels
    from ..models.machine_update_provider_secrets import MachineUpdateProviderSecrets
    from ..models.network_rules import NetworkRules
    from ..models.resources_change import ResourcesChange


T = TypeVar("T", bound="MachineUpdate")


@_attrs_define
class MachineUpdate:
    """Send exactly one of `network`, `timeout_seconds`, `extend_by_seconds`, `idle_timeout_seconds`, `labels`, `env`,
    `resources`, or `provider_secrets`.

        Attributes:
            idle_timeout_seconds (int | None | Unset): The machine's new idle timeout in seconds. Send `null` to turn the
                idle
                timeout off. A running or paused machine can change it. It changes no
                hold, charge or `expires_at`. Setting a timeout on a running machine
                restarts its idle count from the change. A key minted into a machine
                cannot send it (403).
            network (NetworkRules | Unset): Outbound network rules. With `block_all` false and the allow and deny lists
                empty, outbound traffic is open. `block_all` cannot be combined with the allow
                or deny lists. A deny entry wins over an allow entry.
            resources (ResourcesChange | Unset): A new size for a machine. Send at least one field; a field left out keeps
                the
                machine's value. The units are those of `Resources`. A GPU cannot change.
            timeout_seconds (int | Unset): The machine's new total lifetime in seconds from `started_at`. It can
                only grow. Needs the `extend_lifetime` capability.
            extend_by_seconds (int | Unset): Add this many seconds to the current lifetime. Each successful retry
                adds the time again. To retry safely, use `timeout_seconds` alone
                with a fixed total from `started_at`. You cannot send both fields.
                The total cannot exceed 86400 seconds or a lower provider cap.
                Needs the `extend_lifetime` capability.
            labels (MachineUpdateLabels | Unset): Replaces the caller's labels on a running machine at both Meadow and
                the provider. Send `{}` to clear caller labels. Guarded by the
                `sandbox-labels` feature flag. The limits of a create's labels apply,
                and a request over them is refused before the provider is called.
            env (MachineEnvUpdate | Unset): Updates the default environment inherited by future commands in a running
                machine. Send `set`, `unset`, or both. Names must be valid shell variable
                names and cannot start with `MEADOW_`.
            provider_secrets (MachineUpdateProviderSecrets | Unset): Daytona Linux only. Replaces the Daytona organization
                secrets mounted in the
                running machine: each environment variable name maps to a secret name, in the
                shape of `provider.options.daytona.secrets`. `{}` detaches every secret. Every
                name must be in the `allowed_provider_secrets` of the provider key the machine
                runs on, or the call returns 403 `provider_secret_not_allowed` and nothing
                changes. Meadow never creates, reads or lists the secrets themselves. A key
                minted into a machine cannot send it (403). The names
                appear in the machine's `provider_secrets`, and each change is in the audit
                log as `machine.provider_secrets_named`. Daytona applies a change to new
                outbound requests within seconds; a new environment variable reaches only
                processes started after it, and a machine created with no secrets must be
                restarted before new ones work. Another provider returns 400 `unsupported`.
                While the `sandbox-native-extras-v2` feature is off for the account, sending it
                returns 403 `feature_disabled`.
    """

    idle_timeout_seconds: int | None | Unset = UNSET
    network: NetworkRules | Unset = UNSET
    resources: ResourcesChange | Unset = UNSET
    timeout_seconds: int | Unset = UNSET
    extend_by_seconds: int | Unset = UNSET
    labels: MachineUpdateLabels | Unset = UNSET
    env: MachineEnvUpdate | Unset = _attrs_field(default=UNSET, repr=False)
    provider_secrets: MachineUpdateProviderSecrets | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        idle_timeout_seconds: int | None | Unset
        if isinstance(self.idle_timeout_seconds, Unset):
            idle_timeout_seconds = UNSET
        else:
            idle_timeout_seconds = self.idle_timeout_seconds

        network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.to_dict()

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        timeout_seconds = self.timeout_seconds

        extend_by_seconds = self.extend_by_seconds

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        env: dict[str, Any] | Unset = UNSET
        if not isinstance(self.env, Unset):
            env = self.env.to_dict()

        provider_secrets: dict[str, Any] | Unset = UNSET
        if not isinstance(self.provider_secrets, Unset):
            provider_secrets = self.provider_secrets.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if idle_timeout_seconds is not UNSET:
            field_dict["idle_timeout_seconds"] = idle_timeout_seconds
        if network is not UNSET:
            field_dict["network"] = network
        if resources is not UNSET:
            field_dict["resources"] = resources
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds
        if extend_by_seconds is not UNSET:
            field_dict["extend_by_seconds"] = extend_by_seconds
        if labels is not UNSET:
            field_dict["labels"] = labels
        if env is not UNSET:
            field_dict["env"] = env
        if provider_secrets is not UNSET:
            field_dict["provider_secrets"] = provider_secrets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_env_update import MachineEnvUpdate  # noqa: PLC0415
        from ..models.machine_update_labels import MachineUpdateLabels  # noqa: PLC0415
        from ..models.machine_update_provider_secrets import MachineUpdateProviderSecrets  # noqa: PLC0415
        from ..models.network_rules import NetworkRules  # noqa: PLC0415
        from ..models.resources_change import ResourcesChange  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_idle_timeout_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        idle_timeout_seconds = _parse_idle_timeout_seconds(d.pop("idle_timeout_seconds", UNSET))

        _network = d.pop("network", UNSET)
        network: NetworkRules | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = NetworkRules.from_dict(_network)

        _resources = d.pop("resources", UNSET)
        resources: ResourcesChange | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = ResourcesChange.from_dict(_resources)

        timeout_seconds = d.pop("timeout_seconds", UNSET)

        extend_by_seconds = d.pop("extend_by_seconds", UNSET)

        _labels = d.pop("labels", UNSET)
        labels: MachineUpdateLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = MachineUpdateLabels.from_dict(_labels)

        _env = d.pop("env", UNSET)
        env: MachineEnvUpdate | Unset
        if isinstance(_env, Unset):
            env = UNSET
        else:
            env = MachineEnvUpdate.from_dict(_env)

        _provider_secrets = d.pop("provider_secrets", UNSET)
        provider_secrets: MachineUpdateProviderSecrets | Unset
        if isinstance(_provider_secrets, Unset):
            provider_secrets = UNSET
        else:
            provider_secrets = MachineUpdateProviderSecrets.from_dict(_provider_secrets)

        machine_update = cls(
            idle_timeout_seconds=idle_timeout_seconds,
            network=network,
            resources=resources,
            timeout_seconds=timeout_seconds,
            extend_by_seconds=extend_by_seconds,
            labels=labels,
            env=env,
            provider_secrets=provider_secrets,
        )

        machine_update.additional_properties = d
        return machine_update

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
