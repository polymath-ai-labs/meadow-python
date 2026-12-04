from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProviderPublicIPRange")


@_attrs_define
class ProviderPublicIPRange:
    """
    Attributes:
        region (str):
        ipv4_cidrs (list[str]):
        ipv6_cidrs (list[str]):
        description (str | Unset):
    """

    region: str
    ipv4_cidrs: list[str]
    ipv6_cidrs: list[str]
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        region = self.region

        ipv4_cidrs = self.ipv4_cidrs

        ipv6_cidrs = self.ipv6_cidrs

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "region": region,
                "ipv4_cidrs": ipv4_cidrs,
                "ipv6_cidrs": ipv6_cidrs,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        region = d.pop("region")

        ipv4_cidrs = cast(list[str], d.pop("ipv4_cidrs"))

        ipv6_cidrs = cast(list[str], d.pop("ipv6_cidrs"))

        description = d.pop("description", UNSET)

        provider_public_ip_range = cls(
            region=region,
            ipv4_cidrs=ipv4_cidrs,
            ipv6_cidrs=ipv6_cidrs,
            description=description,
        )

        provider_public_ip_range.additional_properties = d
        return provider_public_ip_range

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
