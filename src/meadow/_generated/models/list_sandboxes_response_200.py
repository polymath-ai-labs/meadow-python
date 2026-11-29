from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_sandboxes_response_200_object import ListSandboxesResponse200Object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sandbox import Sandbox


T = TypeVar("T", bound="ListSandboxesResponse200")


@_attrs_define
class ListSandboxesResponse200:
    """
    Attributes:
        data (list[Sandbox]): The sandboxes on this page, newest first.
        object_ (ListSandboxesResponse200Object | Unset): Always `list`, as on OpenAI and Stripe.
        has_more (bool | Unset): True when another page follows. Then `next_cursor` is set.
        next_cursor (None | str | Unset): Pass as `cursor` to get the next page. `null` on the last page.
    """

    data: list[Sandbox]
    object_: ListSandboxesResponse200Object | Unset = UNSET
    has_more: bool | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        object_: str | Unset = UNSET
        if not isinstance(self.object_, Unset):
            object_ = self.object_.value

        has_more = self.has_more

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
            }
        )
        if object_ is not UNSET:
            field_dict["object"] = object_
        if has_more is not UNSET:
            field_dict["has_more"] = has_more
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox import Sandbox  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = Sandbox.from_dict(data_item_data)

            data.append(data_item)

        _object_ = d.pop("object", UNSET)
        object_: ListSandboxesResponse200Object | Unset
        if isinstance(_object_, Unset):
            object_ = UNSET
        else:
            object_ = ListSandboxesResponse200Object(_object_)

        has_more = d.pop("has_more", UNSET)

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor", UNSET))

        list_sandboxes_response_200 = cls(
            data=data,
            object_=object_,
            has_more=has_more,
            next_cursor=next_cursor,
        )

        list_sandboxes_response_200.additional_properties = d
        return list_sandboxes_response_200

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
