from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_interrupt_response_object import MachineInterruptResponseObject
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineInterruptResponse")


@_attrs_define
class MachineInterruptResponse:
    """Response from `POST /v1/machines/{machine_id}/interrupt`.

    Attributes:
        object_ (MachineInterruptResponseObject): Always `machine_interrupt`.
        conversation_id (str): Interrupted conversation id.
        signaled (bool): True when SIGINT was sent to the conversation process group.
        turn_id (None | str | Unset): Turn id that received SIGINT.
    """

    object_: MachineInterruptResponseObject
    conversation_id: str
    signaled: bool
    turn_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        conversation_id = self.conversation_id

        signaled = self.signaled

        turn_id: None | str | Unset
        if isinstance(self.turn_id, Unset):
            turn_id = UNSET
        else:
            turn_id = self.turn_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "conversation_id": conversation_id,
                "signaled": signaled,
            }
        )
        if turn_id is not UNSET:
            field_dict["turn_id"] = turn_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MachineInterruptResponseObject(d.pop("object"))

        conversation_id = d.pop("conversation_id")

        signaled = d.pop("signaled")

        def _parse_turn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        turn_id = _parse_turn_id(d.pop("turn_id", UNSET))

        machine_interrupt_response = cls(
            object_=object_,
            conversation_id=conversation_id,
            signaled=signaled,
            turn_id=turn_id,
        )

        machine_interrupt_response.additional_properties = d
        return machine_interrupt_response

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
