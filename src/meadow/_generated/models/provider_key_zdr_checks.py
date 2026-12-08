from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_key_zdr_checks_additional_property import ProviderKeyZDRChecksAdditionalProperty

T = TypeVar("T", bound="ProviderKeyZDRChecks")


@_attrs_define
class ProviderKeyZDRChecks:
    """Each setting Meadow read at `checked_at` and what it found: `xai_zero_data_retention_header`,
    `bedrock_data_retention`, `bedrock_invocation_logging`, `vertex_cache`, `vertex_abuse_logging` (never readable).

    """

    additional_properties: dict[str, ProviderKeyZDRChecksAdditionalProperty] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider_key_zdr_checks = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ProviderKeyZDRChecksAdditionalProperty(prop_dict)

            additional_properties[prop_name] = additional_property

        provider_key_zdr_checks.additional_properties = additional_properties
        return provider_key_zdr_checks

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ProviderKeyZDRChecksAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ProviderKeyZDRChecksAdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
