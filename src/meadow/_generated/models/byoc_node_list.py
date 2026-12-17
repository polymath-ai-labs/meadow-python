from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.byoc_node_list_object import BYOCNodeListObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.byoc_node import BYOCNode
    from ..models.byoc_review import BYOCReview


T = TypeVar("T", bound="BYOCNodeList")


@_attrs_define
class BYOCNodeList:
    """
    Attributes:
        object_ (BYOCNodeListObject):
        data (list[BYOCNode]):
        has_more (bool): True when another page follows. Then `next_cursor` is set.
        pending_reviews (list[BYOCReview] | Unset): Unexpired dashboard requests for this owner and project. Excludes
            verification codes.
        next_cursor (None | str | Unset): Pass as `cursor` to get the next page. `null` on the last page.
    """

    object_: BYOCNodeListObject
    data: list[BYOCNode]
    has_more: bool
    pending_reviews: list[BYOCReview] | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        has_more = self.has_more

        pending_reviews: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pending_reviews, Unset):
            pending_reviews = []
            for pending_reviews_item_data in self.pending_reviews:
                pending_reviews_item = pending_reviews_item_data.to_dict()
                pending_reviews.append(pending_reviews_item)

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "data": data,
                "has_more": has_more,
            }
        )
        if pending_reviews is not UNSET:
            field_dict["pending_reviews"] = pending_reviews
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.byoc_node import BYOCNode  # noqa: PLC0415
        from ..models.byoc_review import BYOCReview  # noqa: PLC0415

        d = dict(src_dict)
        object_ = BYOCNodeListObject(d.pop("object"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = BYOCNode.from_dict(data_item_data)

            data.append(data_item)

        has_more = d.pop("has_more")

        _pending_reviews = d.pop("pending_reviews", UNSET)
        pending_reviews: list[BYOCReview] | Unset = UNSET
        if _pending_reviews is not UNSET:
            pending_reviews = []
            for pending_reviews_item_data in _pending_reviews:
                pending_reviews_item = BYOCReview.from_dict(pending_reviews_item_data)

                pending_reviews.append(pending_reviews_item)

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor", UNSET))

        byoc_node_list = cls(
            object_=object_,
            data=data,
            has_more=has_more,
            pending_reviews=pending_reviews,
            next_cursor=next_cursor,
        )

        byoc_node_list.additional_properties = d
        return byoc_node_list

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
