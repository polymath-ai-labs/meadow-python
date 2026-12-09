from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_secret_kind import MachineSecretKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineSecretPut")


@_attrs_define
class MachineSecretPut:
    """Unknown fields return 400.

    Attributes:
        value (str): The value Meadow writes into the machine. Never returned.
        kind (MachineSecretKind): `env` sets an environment variable; `file` writes a mode 0600 file under `$HOME`.
        target (str): For `env`, the variable name, such as `GH_TOKEN`. For `file`, a path relative to `$HOME`, such as
            `.config/bk.yaml`.
        keys_may_use (bool | Unset): Let an API key with the `machines` and `machine_secrets` scopes name the secret.
            Default false.
    """

    value: str = _attrs_field(repr=False)
    kind: MachineSecretKind
    target: str
    keys_may_use: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        kind = self.kind.value

        target = self.target

        keys_may_use = self.keys_may_use

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "kind": kind,
                "target": target,
            }
        )
        if keys_may_use is not UNSET:
            field_dict["keys_may_use"] = keys_may_use

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        kind = MachineSecretKind(d.pop("kind"))

        target = d.pop("target")

        keys_may_use = d.pop("keys_may_use", UNSET)

        machine_secret_put = cls(
            value=value,
            kind=kind,
            target=target,
            keys_may_use=keys_may_use,
        )

        return machine_secret_put
