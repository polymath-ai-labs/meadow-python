from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_event_type import SandboxEventType

if TYPE_CHECKING:
    from ..models.sandbox import Sandbox


T = TypeVar("T", bound="SandboxEvent")


@_attrs_define
class SandboxEvent:
    """The body of a webhook delivery.

    Attributes:
        id (str): The event id. The same on every retry of one event.
        type_ (SandboxEventType): What happened. See the `sandboxEvent` webhook.
        created_at (datetime.datetime): When the event happened.
        sandbox (Sandbox):
    """

    id: str
    type_: SandboxEventType
    created_at: datetime.datetime
    sandbox: Sandbox
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        created_at = self.created_at.isoformat()

        sandbox = self.sandbox.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "created_at": created_at,
                "sandbox": sandbox,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox import Sandbox  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        type_ = SandboxEventType(d.pop("type"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        sandbox = Sandbox.from_dict(d.pop("sandbox"))

        sandbox_event = cls(
            id=id,
            type_=type_,
            created_at=created_at,
            sandbox=sandbox,
        )

        sandbox_event.additional_properties = d
        return sandbox_event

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
