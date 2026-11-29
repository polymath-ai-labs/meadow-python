from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.retention_object import RetentionObject

T = TypeVar("T", bound="Retention")


@_attrs_define
class Retention:
    """
    Attributes:
        object_ (RetentionObject):
        usage_records_days (int | None): Days usage records are kept before only daily sums remain. `null`: kept with no
            limit.
        audit_log_days (int | None): Days audit log entries are kept. `null`: kept with no limit.
    """

    object_: RetentionObject
    usage_records_days: int | None
    audit_log_days: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        usage_records_days: int | None
        usage_records_days = self.usage_records_days

        audit_log_days: int | None
        audit_log_days = self.audit_log_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "usage_records_days": usage_records_days,
                "audit_log_days": audit_log_days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = RetentionObject(d.pop("object"))

        def _parse_usage_records_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        usage_records_days = _parse_usage_records_days(d.pop("usage_records_days"))

        def _parse_audit_log_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        audit_log_days = _parse_audit_log_days(d.pop("audit_log_days"))

        retention = cls(
            object_=object_,
            usage_records_days=usage_records_days,
            audit_log_days=audit_log_days,
        )

        retention.additional_properties = d
        return retention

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
