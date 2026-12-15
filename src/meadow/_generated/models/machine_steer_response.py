from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_steer_response_object import MachineSteerResponseObject

T = TypeVar("T", bound="MachineSteerResponse")


@_attrs_define
class MachineSteerResponse:
    """Response from `POST /v1/machines/{machine_id}/steer`.

    Attributes:
        object_ (MachineSteerResponseObject): Always `machine_steer`.
        conversation_id (str): Steered conversation id.
        turn_id (str): Active turn id that received the steer message.
        queued_seq (int): Sequence number of the `steer_queued` event.
        applied_seq (int): Sequence number of the `steer_applied` event.
    """

    object_: MachineSteerResponseObject
    conversation_id: str
    turn_id: str
    queued_seq: int
    applied_seq: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        conversation_id = self.conversation_id

        turn_id = self.turn_id

        queued_seq = self.queued_seq

        applied_seq = self.applied_seq

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "conversation_id": conversation_id,
                "turn_id": turn_id,
                "queued_seq": queued_seq,
                "applied_seq": applied_seq,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MachineSteerResponseObject(d.pop("object"))

        conversation_id = d.pop("conversation_id")

        turn_id = d.pop("turn_id")

        queued_seq = d.pop("queued_seq")

        applied_seq = d.pop("applied_seq")

        machine_steer_response = cls(
            object_=object_,
            conversation_id=conversation_id,
            turn_id=turn_id,
            queued_seq=queued_seq,
            applied_seq=applied_seq,
        )

        machine_steer_response.additional_properties = d
        return machine_steer_response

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
