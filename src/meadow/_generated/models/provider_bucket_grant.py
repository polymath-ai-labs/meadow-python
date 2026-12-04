from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProviderBucketGrant")


@_attrs_define
class ProviderBucketGrant:
    """
    Attributes:
        name (str): A bucket name: 3 to 63 of lowercase letters, digits, `.` and `-`, starting and ending with a letter
            or digit.
        read_write (bool | Unset): Allow a read-write mount. Without it the bucket mounts read-only only. Default:
            False.
    """

    name: str
    read_write: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        read_write = self.read_write

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if read_write is not UNSET:
            field_dict["read_write"] = read_write

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        read_write = d.pop("read_write", UNSET)

        provider_bucket_grant = cls(
            name=name,
            read_write=read_write,
        )

        provider_bucket_grant.additional_properties = d
        return provider_bucket_grant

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
