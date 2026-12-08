from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProviderRegionCapabilities")


@_attrs_define
class ProviderRegionCapabilities:
    """
    Attributes:
        region (str):
        location (str | Unset):
        country (str | Unset):
        continent (str | Unset):
        status (str | Unset):
        generation (str | Unset):
        allowed (bool | Unset):
        proxy_available (bool | Unset):
        mk31_available (bool | Unset):
        drives_available (bool | Unset):
        egress_available (bool | Unset):
    """

    region: str
    location: str | Unset = UNSET
    country: str | Unset = UNSET
    continent: str | Unset = UNSET
    status: str | Unset = UNSET
    generation: str | Unset = UNSET
    allowed: bool | Unset = UNSET
    proxy_available: bool | Unset = UNSET
    mk31_available: bool | Unset = UNSET
    drives_available: bool | Unset = UNSET
    egress_available: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        region = self.region

        location = self.location

        country = self.country

        continent = self.continent

        status = self.status

        generation = self.generation

        allowed = self.allowed

        proxy_available = self.proxy_available

        mk31_available = self.mk31_available

        drives_available = self.drives_available

        egress_available = self.egress_available

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "region": region,
            }
        )
        if location is not UNSET:
            field_dict["location"] = location
        if country is not UNSET:
            field_dict["country"] = country
        if continent is not UNSET:
            field_dict["continent"] = continent
        if status is not UNSET:
            field_dict["status"] = status
        if generation is not UNSET:
            field_dict["generation"] = generation
        if allowed is not UNSET:
            field_dict["allowed"] = allowed
        if proxy_available is not UNSET:
            field_dict["proxy_available"] = proxy_available
        if mk31_available is not UNSET:
            field_dict["mk31_available"] = mk31_available
        if drives_available is not UNSET:
            field_dict["drives_available"] = drives_available
        if egress_available is not UNSET:
            field_dict["egress_available"] = egress_available

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        region = d.pop("region")

        location = d.pop("location", UNSET)

        country = d.pop("country", UNSET)

        continent = d.pop("continent", UNSET)

        status = d.pop("status", UNSET)

        generation = d.pop("generation", UNSET)

        allowed = d.pop("allowed", UNSET)

        proxy_available = d.pop("proxy_available", UNSET)

        mk31_available = d.pop("mk31_available", UNSET)

        drives_available = d.pop("drives_available", UNSET)

        egress_available = d.pop("egress_available", UNSET)

        provider_region_capabilities = cls(
            region=region,
            location=location,
            country=country,
            continent=continent,
            status=status,
            generation=generation,
            allowed=allowed,
            proxy_available=proxy_available,
            mk31_available=mk31_available,
            drives_available=drives_available,
            egress_available=egress_available,
        )

        provider_region_capabilities.additional_properties = d
        return provider_region_capabilities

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
