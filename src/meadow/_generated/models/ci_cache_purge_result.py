from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ci_cache_purge_result_object import CICachePurgeResultObject

T = TypeVar("T", bound="CICachePurgeResult")


@_attrs_define
class CICachePurgeResult:
    """
    Attributes:
        object_ (CICachePurgeResultObject):
        purged_count (int):
    """

    object_: CICachePurgeResultObject
    purged_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        purged_count = self.purged_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "purged_count": purged_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = CICachePurgeResultObject(d.pop("object"))

        purged_count = d.pop("purged_count")

        ci_cache_purge_result = cls(
            object_=object_,
            purged_count=purged_count,
        )

        ci_cache_purge_result.additional_properties = d
        return ci_cache_purge_result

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
