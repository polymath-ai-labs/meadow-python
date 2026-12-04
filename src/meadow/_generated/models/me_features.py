from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MeFeatures")


@_attrs_define
class MeFeatures:
    """Every feature flag and whether it is on for the person's account, and for the
    project `x-meadow-project` names when the request sends it. Keyed by flag key,
    such as `sandboxes-create` or `provider-e2b`. A route whose flag is off answers
    403 `feature_disabled`. The dashboard hides the sections that are off. The
    Meadow team turns flags on and off; a flag never replaces a role or scope check.

    """

    additional_properties: dict[str, bool] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        me_features = cls()

        me_features.additional_properties = d
        return me_features

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> bool:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: bool) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
