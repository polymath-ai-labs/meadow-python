from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_fork_object import SandboxForkObject

if TYPE_CHECKING:
    from ..models.sandbox_batch_item import SandboxBatchItem


T = TypeVar("T", bound="SandboxFork")


@_attrs_define
class SandboxFork:
    """The answer to `POST /v1/sandboxes/{sandbox_id}/fork`: one entry per fork, in order,
    as a `count` batch on `POST /v1/sandboxes`.

        Attributes:
            object_ (SandboxForkObject): Always `list`.
            source_sandbox_id (str): The sandbox that was forked.
            data (list[SandboxBatchItem]):
            vendor_copies_may_remain (list[str]): Providers that may still hold a copy Meadow made for this fork. On Modal
                it
                names `modal` until Meadow has deleted the snapshot the forks start from, which
                it does once every fork is `running` or `failed`. Empty on E2B, which keeps no
                such copy.
    """

    object_: SandboxForkObject
    source_sandbox_id: str
    data: list[SandboxBatchItem]
    vendor_copies_may_remain: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        source_sandbox_id = self.source_sandbox_id

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        vendor_copies_may_remain = self.vendor_copies_may_remain

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "source_sandbox_id": source_sandbox_id,
                "data": data,
                "vendor_copies_may_remain": vendor_copies_may_remain,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_batch_item import SandboxBatchItem  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SandboxForkObject(d.pop("object"))

        source_sandbox_id = d.pop("source_sandbox_id")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = SandboxBatchItem.from_dict(data_item_data)

            data.append(data_item)

        vendor_copies_may_remain = cast(list[str], d.pop("vendor_copies_may_remain"))

        sandbox_fork = cls(
            object_=object_,
            source_sandbox_id=source_sandbox_id,
            data=data,
            vendor_copies_may_remain=vendor_copies_may_remain,
        )

        sandbox_fork.additional_properties = d
        return sandbox_fork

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
