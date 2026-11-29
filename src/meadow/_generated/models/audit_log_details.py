from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audit_log_details_values import AuditLogDetailsValues


T = TypeVar("T", bound="AuditLogDetails")


@_attrs_define
class AuditLogDetails:
    """What the request set. It never holds a secret or an address.

    Attributes:
        fields (list[str] | Unset): The names of the fields the request sent.
        values (AuditLogDetailsValues | Unset): The new values of the fields that are safe to show. A field that is
            named in `fields` and absent here is withheld.
    """

    fields: list[str] | Unset = UNSET
    values: AuditLogDetailsValues | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        fields: list[str] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = self.fields

        values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if fields is not UNSET:
            field_dict["fields"] = fields
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_log_details_values import AuditLogDetailsValues  # noqa: PLC0415

        d = dict(src_dict)
        fields = cast(list[str], d.pop("fields", UNSET))

        _values = d.pop("values", UNSET)
        values: AuditLogDetailsValues | Unset
        if isinstance(_values, Unset):
            values = UNSET
        else:
            values = AuditLogDetailsValues.from_dict(_values)

        audit_log_details = cls(
            fields=fields,
            values=values,
        )

        audit_log_details.additional_properties = d
        return audit_log_details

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
