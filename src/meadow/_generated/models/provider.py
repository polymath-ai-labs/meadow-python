from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.provider_configuration import ProviderConfiguration


T = TypeVar("T", bound="Provider")


@_attrs_define
class Provider:
    """One sandbox provider, with each way it can run a sandbox.

    Attributes:
        id (str): The provider, `daytona`, `modal`, `e2b`, `blaxel`, `vercel` or `vercel`.
        access (str): - `direct`: the key's project stores a usable key for this provider, and
              the provider bills that account.
            - `unavailable`: the project stores no usable key for it.
        configurations (list[ProviderConfiguration]): The ways this provider can run a sandbox. Each has its own
            isolation, GPU types
            and capabilities. A create uses the first configuration that has every
            capability it asks for and meets its `os` and `isolation`. The caller does not
            pick one by name.
    """

    id: str
    access: str
    configurations: list[ProviderConfiguration]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        access = self.access

        configurations = []
        for configurations_item_data in self.configurations:
            configurations_item = configurations_item_data.to_dict()
            configurations.append(configurations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "access": access,
                "configurations": configurations,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_configuration import ProviderConfiguration  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        access = d.pop("access")

        configurations = []
        _configurations = d.pop("configurations")
        for configurations_item_data in _configurations:
            configurations_item = ProviderConfiguration.from_dict(configurations_item_data)

            configurations.append(configurations_item)

        provider = cls(
            id=id,
            access=access,
            configurations=configurations,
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
