from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_access import ProviderAccess
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.provider_configuration import ProviderConfiguration
    from ..models.provider_egress_price import ProviderEgressPrice


T = TypeVar("T", bound="Provider")


@_attrs_define
class Provider:
    """One machine provider, with each way it can run a machine.

    Attributes:
        id (str): The provider, `daytona`, `modal`, `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`,
            `munito`, `blacksmith`, `hyperbrowser`, `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`,
            `starsling`, `digitalocean`, `boxd`, `byoc`, `aws`, `gcp`, `runpod`, `lambda` or `beam`.
        access (ProviderAccess): - `direct`: the key's project stores a usable key for this provider, and
              the provider bills that account.
            - `unavailable`: the project stores no usable key for it.
            - `not_allowed`: the provider is outside the `allowed_machine_providers` of
              the calling key or of a key above it, so a create by this key never uses
              it. It does not say whether the project stores a key for it.
        configurations (list[ProviderConfiguration]): The ways this provider can run a machine. Each has its own
            isolation, GPU types
            and capabilities. A create uses the first configuration that has every
            capability it asks for and meets its `os` and `isolation`. The caller does not
            pick one by name. Empty when `access` is `not_allowed`.
        egress (ProviderEgressPrice | Unset): What the provider lists for data a machine sends out, as Meadow prices it
            for
            `egress_cost`. Meadow takes no free allowance off, because it cannot see the
            account's other traffic.
    """

    id: str
    access: ProviderAccess
    configurations: list[ProviderConfiguration]
    egress: ProviderEgressPrice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        access = self.access.value

        configurations = []
        for configurations_item_data in self.configurations:
            configurations_item = configurations_item_data.to_dict()
            configurations.append(configurations_item)

        egress: dict[str, Any] | Unset = UNSET
        if not isinstance(self.egress, Unset):
            egress = self.egress.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "access": access,
                "configurations": configurations,
            }
        )
        if egress is not UNSET:
            field_dict["egress"] = egress

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_configuration import ProviderConfiguration  # noqa: PLC0415
        from ..models.provider_egress_price import ProviderEgressPrice  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        access = ProviderAccess(d.pop("access"))

        configurations = []
        _configurations = d.pop("configurations")
        for configurations_item_data in _configurations:
            configurations_item = ProviderConfiguration.from_dict(configurations_item_data)

            configurations.append(configurations_item)

        _egress = d.pop("egress", UNSET)
        egress: ProviderEgressPrice | Unset
        if isinstance(_egress, Unset):
            egress = UNSET
        else:
            egress = ProviderEgressPrice.from_dict(_egress)

        provider = cls(
            id=id,
            access=access,
            configurations=configurations,
            egress=egress,
        )

        provider.additional_properties = d
        return provider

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
