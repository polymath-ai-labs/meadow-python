from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_object import ListObject

if TYPE_CHECKING:
    from ..models.sandbox_batch_item import SandboxBatchItem


T = TypeVar("T", bound="SandboxBatch")


@_attrs_define
class SandboxBatch:
    """The answer to `POST /v1/sandboxes` with `count` above 1: one entry per copy asked
    for, in order. Each entry holds the copy's sandbox, or the error that kept it
    from being created. Each copy is its own sandbox with its own attempts and
    status, so some copies can fail while others run.

        Attributes:
            object_ (ListObject): Always `list`.
            data (list[SandboxBatchItem]):
    """

    object_: ListObject
    data: list[SandboxBatchItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_batch_item import SandboxBatchItem  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ListObject(d.pop("object"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = SandboxBatchItem.from_dict(data_item_data)

            data.append(data_item)

        sandbox_batch = cls(
            object_=object_,
            data=data,
        )

        sandbox_batch.additional_properties = d
        return sandbox_batch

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
