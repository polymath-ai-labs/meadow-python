from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_conversation_harness import MachineConversationHarness
from ..models.machine_conversation_object import MachineConversationObject
from ..models.machine_conversation_status import MachineConversationStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineConversation")


@_attrs_define
class MachineConversation:
    """Non-secret metadata for one coding agent conversation thread on a machine.

    Attributes:
        object_ (MachineConversationObject): Always `machine_conversation`.
        id (str): The conversation id (`convo_...`).
        machine_id (str): The machine hosting this conversation.
        project_id (str): The project owning the machine.
        title (str): Short non-secret label for the conversation.
        harness (MachineConversationHarness): Coding agent harness running this thread.
        status (MachineConversationStatus): Current turn state.
        last_event_seq (int): Highest event sequence number emitted on this conversation.
        created_at (datetime.datetime): When the conversation was created.
        updated_at (datetime.datetime): When the conversation last changed.
        model (None | str | Unset): Optional model id pinned for this thread.
        active_turn_id (None | str | Unset): Active turn id while running, or null.
    """

    object_: MachineConversationObject
    id: str
    machine_id: str
    project_id: str
    title: str
    harness: MachineConversationHarness
    status: MachineConversationStatus
    last_event_seq: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    model: None | str | Unset = UNSET
    active_turn_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        machine_id = self.machine_id

        project_id = self.project_id

        title = self.title

        harness = self.harness.value

        status = self.status.value

        last_event_seq = self.last_event_seq

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        active_turn_id: None | str | Unset
        if isinstance(self.active_turn_id, Unset):
            active_turn_id = UNSET
        else:
            active_turn_id = self.active_turn_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "machine_id": machine_id,
                "project_id": project_id,
                "title": title,
                "harness": harness,
                "status": status,
                "last_event_seq": last_event_seq,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if model is not UNSET:
            field_dict["model"] = model
        if active_turn_id is not UNSET:
            field_dict["active_turn_id"] = active_turn_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MachineConversationObject(d.pop("object"))

        id = d.pop("id")

        machine_id = d.pop("machine_id")

        project_id = d.pop("project_id")

        title = d.pop("title")

        harness = MachineConversationHarness(d.pop("harness"))

        status = MachineConversationStatus(d.pop("status"))

        last_event_seq = d.pop("last_event_seq")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))

        def _parse_active_turn_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        active_turn_id = _parse_active_turn_id(d.pop("active_turn_id", UNSET))

        machine_conversation = cls(
            object_=object_,
            id=id,
            machine_id=machine_id,
            project_id=project_id,
            title=title,
            harness=harness,
            status=status,
            last_event_seq=last_event_seq,
            created_at=created_at,
            updated_at=updated_at,
            model=model,
            active_turn_id=active_turn_id,
        )

        machine_conversation.additional_properties = d
        return machine_conversation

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
