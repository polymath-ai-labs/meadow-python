from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_log_page_object import SandboxLogPageObject

if TYPE_CHECKING:
    from ..models.sandbox_log_entry import SandboxLogEntry


T = TypeVar("T", bound="SandboxLogPage")


@_attrs_define
class SandboxLogPage:
    """One page of a provider's log of a sandbox.

    Attributes:
        object_ (SandboxLogPageObject):
        sandbox_id (str):
        provider (str): The provider whose log this is.
        data (list[SandboxLogEntry]):
        has_more (bool): True when more lines follow now. Pass `next_cursor` to read them.
        next_cursor (str): Pass as `cursor` to read on from the last line of this page, now or later.
    """

    object_: SandboxLogPageObject
    sandbox_id: str
    provider: str
    data: list[SandboxLogEntry]
    has_more: bool
    next_cursor: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        sandbox_id = self.sandbox_id

        provider = self.provider

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        has_more = self.has_more

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "sandbox_id": sandbox_id,
                "provider": provider,
                "data": data,
                "has_more": has_more,
                "next_cursor": next_cursor,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_log_entry import SandboxLogEntry  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SandboxLogPageObject(d.pop("object"))

        sandbox_id = d.pop("sandbox_id")

        provider = d.pop("provider")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = SandboxLogEntry.from_dict(data_item_data)

            data.append(data_item)

        has_more = d.pop("has_more")

        next_cursor = d.pop("next_cursor")

        sandbox_log_page = cls(
            object_=object_,
            sandbox_id=sandbox_id,
            provider=provider,
            data=data,
            has_more=has_more,
            next_cursor=next_cursor,
        )

        sandbox_log_page.additional_properties = d
        return sandbox_log_page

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
