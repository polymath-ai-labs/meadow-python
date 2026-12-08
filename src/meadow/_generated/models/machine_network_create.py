from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_network_create_provider import MachineNetworkCreateProvider
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineNetworkCreate")


@_attrs_define
class MachineNetworkCreate:
    """The body of `POST /v1/networks`. Unknown fields return 400.

    Attributes:
        name (str): A name for the network, unique in the project among networks that are not deleted. A name in use
            returns 409.
        provider (MachineNetworkCreateProvider): The provider every member runs on.
        provider_key_id (str | Unset): The `id` of the project's stored provider key every member uses. Left out,
            the provider's first usable key of the project. A key of another project, or
            of another provider, returns 404.
        accept_provider_wide_mesh (bool | Unset): Required as `true` for `modal`: confirms that every I6PN machine in
            the key's
            Modal workspace and region can reach the members. Left out or false for
            `modal` returns 400. Refused for any other provider.
    """

    name: str
    provider: MachineNetworkCreateProvider
    provider_key_id: str | Unset = UNSET
    accept_provider_wide_mesh: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        provider = self.provider.value

        provider_key_id = self.provider_key_id

        accept_provider_wide_mesh = self.accept_provider_wide_mesh

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "provider": provider,
            }
        )
        if provider_key_id is not UNSET:
            field_dict["provider_key_id"] = provider_key_id
        if accept_provider_wide_mesh is not UNSET:
            field_dict["accept_provider_wide_mesh"] = accept_provider_wide_mesh

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        provider = MachineNetworkCreateProvider(d.pop("provider"))

        provider_key_id = d.pop("provider_key_id", UNSET)

        accept_provider_wide_mesh = d.pop("accept_provider_wide_mesh", UNSET)

        machine_network_create = cls(
            name=name,
            provider=provider,
            provider_key_id=provider_key_id,
            accept_provider_wide_mesh=accept_provider_wide_mesh,
        )

        machine_network_create.additional_properties = d
        return machine_network_create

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
