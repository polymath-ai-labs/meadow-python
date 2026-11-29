from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_usage_requests_response_200_object import ListUsageRequestsResponse200Object

if TYPE_CHECKING:
    from ..models.usage_request import UsageRequest


T = TypeVar("T", bound="ListUsageRequestsResponse200")


@_attrs_define
class ListUsageRequestsResponse200:
    """
    Attributes:
        object_ (ListUsageRequestsResponse200Object): Always `list`, as on OpenAI and Stripe.
        has_more (bool): True when another page follows. Then `next_cursor` is set.
        data (list[UsageRequest]): The records on this page, newest first.
        next_cursor (None | str): Pass as `cursor` to get the next page. `null` on the last page.
    """

    object_: ListUsageRequestsResponse200Object
    has_more: bool
    data: list[UsageRequest]
    next_cursor: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        has_more = self.has_more

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        next_cursor: None | str
        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "has_more": has_more,
                "data": data,
                "next_cursor": next_cursor,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_request import UsageRequest  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ListUsageRequestsResponse200Object(d.pop("object"))

        has_more = d.pop("has_more")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = UsageRequest.from_dict(data_item_data)

            data.append(data_item)

        def _parse_next_cursor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor"))

        list_usage_requests_response_200 = cls(
            object_=object_,
            has_more=has_more,
            data=data,
            next_cursor=next_cursor,
        )

        list_usage_requests_response_200.additional_properties = d
        return list_usage_requests_response_200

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
