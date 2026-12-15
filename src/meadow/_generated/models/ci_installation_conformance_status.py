from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.ci_conformance_provider_result import CIConformanceProviderResult


T = TypeVar("T", bound="CIInstallationConformanceStatus")


@_attrs_define
class CIInstallationConformanceStatus:
    additional_properties: dict[str, CIConformanceProviderResult] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ci_conformance_provider_result import CIConformanceProviderResult  # noqa: PLC0415

        d = dict(src_dict)
        ci_installation_conformance_status = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = CIConformanceProviderResult.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        ci_installation_conformance_status.additional_properties = additional_properties
        return ci_installation_conformance_status

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> CIConformanceProviderResult:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: CIConformanceProviderResult) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
