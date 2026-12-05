from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SandboxForkCreateLabels")


@_attrs_define
class SandboxForkCreateLabels:
    """Labels added to the source's on every fork. A key here wins over the source's. `forked_from` is always the source's
    id. At most 50 labels. A key is 1 to 63 letters, digits, underscores, dots and hyphens, starting with a letter or
    digit. A value is at most 256 bytes of UTF-8 with no control characters. A provider may take fewer. The limits apply
    to the fork's labels after they are added.

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sandbox_fork_create_labels = cls()

        sandbox_fork_create_labels.additional_properties = d
        return sandbox_fork_create_labels

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
