from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProviderTemplateCleanupRequest")


@_attrs_define
class ProviderTemplateCleanupRequest:
    """
    Attributes:
        older_than_seconds (int | Unset): Only delete `meadow-*` templates last updated at least this many seconds ago.
            Default 0 (all eligible).
        keep_template_ids (list[str] | Unset): Template IDs to skip during cleanup.
    """

    older_than_seconds: int | Unset = UNSET
    keep_template_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        older_than_seconds = self.older_than_seconds

        keep_template_ids: list[str] | Unset = UNSET
        if not isinstance(self.keep_template_ids, Unset):
            keep_template_ids = self.keep_template_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if older_than_seconds is not UNSET:
            field_dict["older_than_seconds"] = older_than_seconds
        if keep_template_ids is not UNSET:
            field_dict["keep_template_ids"] = keep_template_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        older_than_seconds = d.pop("older_than_seconds", UNSET)

        keep_template_ids = cast(list[str], d.pop("keep_template_ids", UNSET))

        provider_template_cleanup_request = cls(
            older_than_seconds=older_than_seconds,
            keep_template_ids=keep_template_ids,
        )

        provider_template_cleanup_request.additional_properties = d
        return provider_template_cleanup_request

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
