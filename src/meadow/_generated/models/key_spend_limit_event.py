from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.key_spend_limit_event_type import KeySpendLimitEventType

if TYPE_CHECKING:
    from ..models.key_spend_limit_event_key import KeySpendLimitEventKey


T = TypeVar("T", bound="KeySpendLimitEvent")


@_attrs_define
class KeySpendLimitEvent:
    """The body of a `key.spend_limit_exceeded` webhook delivery. Never includes key secrets.

    Attributes:
        id (str): The event id. The same on every retry of one event.
        type_ (KeySpendLimitEventType): Always `key.spend_limit_exceeded`.
        created_at (datetime.datetime): When Meadow observed the key spend limit exceeded.
        key (KeySpendLimitEventKey):
    """

    id: str
    type_: KeySpendLimitEventType
    created_at: datetime.datetime
    key: KeySpendLimitEventKey
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        created_at = self.created_at.isoformat()

        key = self.key.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "created_at": created_at,
                "key": key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.key_spend_limit_event_key import KeySpendLimitEventKey  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        type_ = KeySpendLimitEventType(d.pop("type"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        key = KeySpendLimitEventKey.from_dict(d.pop("key"))

        key_spend_limit_event = cls(
            id=id,
            type_=type_,
            created_at=created_at,
            key=key,
        )

        key_spend_limit_event.additional_properties = d
        return key_spend_limit_event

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
