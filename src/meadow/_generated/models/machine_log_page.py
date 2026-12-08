from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_log_page_object import MachineLogPageObject

if TYPE_CHECKING:
    from ..models.machine_log_entry import MachineLogEntry


T = TypeVar("T", bound="MachineLogPage")


@_attrs_define
class MachineLogPage:
    """One page of a provider's log of a machine.

    Attributes:
        object_ (MachineLogPageObject):
        machine_id (str):
        provider (str): The provider whose log this is.
        data (list[MachineLogEntry]):
        has_more (bool): True when more lines follow now. Pass `next_cursor` to read them.
        next_cursor (str): Pass as `cursor` to read on from the last line of this page, now or later.
    """

    object_: MachineLogPageObject
    machine_id: str
    provider: str
    data: list[MachineLogEntry]
    has_more: bool
    next_cursor: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        machine_id = self.machine_id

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
                "machine_id": machine_id,
                "provider": provider,
                "data": data,
                "has_more": has_more,
                "next_cursor": next_cursor,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_log_entry import MachineLogEntry  # noqa: PLC0415

        d = dict(src_dict)
        object_ = MachineLogPageObject(d.pop("object"))

        machine_id = d.pop("machine_id")

        provider = d.pop("provider")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = MachineLogEntry.from_dict(data_item_data)

            data.append(data_item)

        has_more = d.pop("has_more")

        next_cursor = d.pop("next_cursor")

        machine_log_page = cls(
            object_=object_,
            machine_id=machine_id,
            provider=provider,
            data=data,
            has_more=has_more,
            next_cursor=next_cursor,
        )

        machine_log_page.additional_properties = d
        return machine_log_page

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
