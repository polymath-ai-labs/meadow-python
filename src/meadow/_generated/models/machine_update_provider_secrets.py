from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MachineUpdateProviderSecrets")


@_attrs_define
class MachineUpdateProviderSecrets:
    """Daytona Linux only. Replaces the Daytona organization secrets mounted in the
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

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        machine_update_provider_secrets = cls()

        machine_update_provider_secrets.additional_properties = d
        return machine_update_provider_secrets

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
