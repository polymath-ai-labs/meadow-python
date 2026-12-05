from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_rules import NetworkRules
    from ..models.resources_change import ResourcesChange
    from ..models.sandbox_env_update import SandboxEnvUpdate
    from ..models.sandbox_update_labels import SandboxUpdateLabels
    from ..models.sandbox_update_provider_secrets import SandboxUpdateProviderSecrets


T = TypeVar("T", bound="SandboxUpdate")


@_attrs_define
class SandboxUpdate:
    """Send exactly one of `network`, `timeout_seconds`, `labels`, `env`, `resources`, or `provider_secrets`.

    Attributes:
        network (NetworkRules | Unset): Outbound network rules. With `block_all` false and the allow and deny lists
            empty, outbound traffic is open. `block_all` cannot be combined with the allow
            or deny lists. A deny entry wins over an allow entry.
        resources (ResourcesChange | Unset): A new size for a sandbox. Send at least one field; a field left out keeps
            the
            sandbox's value. The units are those of `Resources`. A GPU cannot change.
        timeout_seconds (int | Unset): The sandbox's new total lifetime in seconds from `started_at`. It can
            only grow. Needs the `extend_lifetime` capability.
        labels (SandboxUpdateLabels | Unset): Replaces the caller's labels on a running sandbox at both Meadow and
            the provider. Send `{}` to clear caller labels. Guarded by the
            `sandbox-labels` feature flag. The limits of a create's labels apply,
            and a request over them is refused before the provider is called.
        env (SandboxEnvUpdate | Unset): Updates the default environment inherited by future commands in a running
            sandbox. Send `set`, `unset`, or both. Names must be valid shell variable
            names and cannot start with `MEADOW_`.
        provider_secrets (SandboxUpdateProviderSecrets | Unset): Daytona Linux only. Replaces the Daytona organization
            secrets mounted in the
            running sandbox: each environment variable name maps to a secret name, in the
            shape of `provider.options.daytona.secrets`. `{}` detaches every secret. Every
            name must be in the `allowed_provider_secrets` of the provider key the sandbox
            runs on, or the call returns 403 `provider_secret_not_allowed` and nothing
            changes. Meadow never creates, reads or lists the secrets themselves. A key
            minted into a sandbox cannot send it (403). The names
            appear in the sandbox's `provider_secrets`, and each change is in the audit
            log as `sandbox.provider_secrets_named`. Daytona applies a change to new
            outbound requests within seconds; a new environment variable reaches only
            processes started after it, and a sandbox created with no secrets must be
            restarted before new ones work. Another provider returns 400 `unsupported`.
            While the `sandbox-native-extras-v2` feature is off for the account, sending it
            returns 403 `feature_disabled`.
    """

    network: NetworkRules | Unset = UNSET
    resources: ResourcesChange | Unset = UNSET
    timeout_seconds: int | Unset = UNSET
    labels: SandboxUpdateLabels | Unset = UNSET
    env: SandboxEnvUpdate | Unset = _attrs_field(default=UNSET, repr=False)
    provider_secrets: SandboxUpdateProviderSecrets | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.to_dict()

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        timeout_seconds = self.timeout_seconds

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
        if network is not UNSET:
            field_dict["network"] = network
        if resources is not UNSET:
            field_dict["resources"] = resources
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds
        if labels is not UNSET:
            field_dict["labels"] = labels
        if env is not UNSET:
            field_dict["env"] = env
        if provider_secrets is not UNSET:
            field_dict["provider_secrets"] = provider_secrets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_rules import NetworkRules  # noqa: PLC0415
        from ..models.resources_change import ResourcesChange  # noqa: PLC0415
        from ..models.sandbox_env_update import SandboxEnvUpdate  # noqa: PLC0415
        from ..models.sandbox_update_labels import SandboxUpdateLabels  # noqa: PLC0415
        from ..models.sandbox_update_provider_secrets import SandboxUpdateProviderSecrets  # noqa: PLC0415

        d = dict(src_dict)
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

        _labels = d.pop("labels", UNSET)
        labels: SandboxUpdateLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = SandboxUpdateLabels.from_dict(_labels)

        _env = d.pop("env", UNSET)
        env: SandboxEnvUpdate | Unset
        if isinstance(_env, Unset):
            env = UNSET
        else:
            env = SandboxEnvUpdate.from_dict(_env)

        _provider_secrets = d.pop("provider_secrets", UNSET)
        provider_secrets: SandboxUpdateProviderSecrets | Unset
        if isinstance(_provider_secrets, Unset):
            provider_secrets = UNSET
        else:
            provider_secrets = SandboxUpdateProviderSecrets.from_dict(_provider_secrets)

        sandbox_update = cls(
            network=network,
            resources=resources,
            timeout_seconds=timeout_seconds,
            labels=labels,
            env=env,
            provider_secrets=provider_secrets,
        )

        sandbox_update.additional_properties = d
        return sandbox_update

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
