from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_prompt_response_object import MachinePromptResponseObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_conversation import MachineConversation


T = TypeVar("T", bound="MachinePromptResponse")


@_attrs_define
class MachinePromptResponse:
    """Response from `POST /v1/machines/{machine_id}/prompt`.

    Attributes:
        object_ (MachinePromptResponseObject): Always `machine_prompt`.
        conversation (MachineConversation): Non-secret metadata for one coding agent conversation thread on a machine.
        turn_id (str): The started turn id.
        start_seq (int): Sequence number of the `turn_started` event.
        ttl_extended (bool): True when Meadow extended the machine lifetime for this prompt turn.
        new_expires_at (datetime.datetime | None | Unset): Updated machine expiry when `ttl_extended` is true.
    """

    object_: MachinePromptResponseObject
    conversation: MachineConversation
    turn_id: str
    start_seq: int
    ttl_extended: bool
    new_expires_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        conversation = self.conversation.to_dict()

        turn_id = self.turn_id

        start_seq = self.start_seq

        ttl_extended = self.ttl_extended

        new_expires_at: None | str | Unset
        if isinstance(self.new_expires_at, Unset):
            new_expires_at = UNSET
        elif isinstance(self.new_expires_at, datetime.datetime):
            new_expires_at = self.new_expires_at.isoformat()
        else:
            new_expires_at = self.new_expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "conversation": conversation,
                "turn_id": turn_id,
                "start_seq": start_seq,
                "ttl_extended": ttl_extended,
            }
        )
        if new_expires_at is not UNSET:
            field_dict["new_expires_at"] = new_expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_conversation import MachineConversation  # noqa: PLC0415

        d = dict(src_dict)
        object_ = MachinePromptResponseObject(d.pop("object"))

        conversation = MachineConversation.from_dict(d.pop("conversation"))

        turn_id = d.pop("turn_id")

        start_seq = d.pop("start_seq")

        ttl_extended = d.pop("ttl_extended")

        def _parse_new_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                new_expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return new_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        new_expires_at = _parse_new_expires_at(d.pop("new_expires_at", UNSET))

        machine_prompt_response = cls(
            object_=object_,
            conversation=conversation,
            turn_id=turn_id,
            start_seq=start_seq,
            ttl_extended=ttl_extended,
            new_expires_at=new_expires_at,
        )

        machine_prompt_response.additional_properties = d
        return machine_prompt_response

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
