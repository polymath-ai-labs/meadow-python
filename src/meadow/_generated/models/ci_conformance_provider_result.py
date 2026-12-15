from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CIConformanceProviderResult")


@_attrs_define
class CIConformanceProviderResult:
    """
    Attributes:
        provider (str):
        eligible (bool):
        checked_at (datetime.datetime):
        isolation (str | Unset):
        detail (str | Unset):
    """

    provider: str
    eligible: bool
    checked_at: datetime.datetime
    isolation: str | Unset = UNSET
    detail: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        eligible = self.eligible

        checked_at = self.checked_at.isoformat()

        isolation = self.isolation

        detail = self.detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "eligible": eligible,
                "checked_at": checked_at,
            }
        )
        if isolation is not UNSET:
            field_dict["isolation"] = isolation
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        eligible = d.pop("eligible")

        checked_at = datetime.datetime.fromisoformat(d.pop("checked_at"))

        isolation = d.pop("isolation", UNSET)

        detail = d.pop("detail", UNSET)

        ci_conformance_provider_result = cls(
            provider=provider,
            eligible=eligible,
            checked_at=checked_at,
            isolation=isolation,
            detail=detail,
        )

        ci_conformance_provider_result.additional_properties = d
        return ci_conformance_provider_result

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
