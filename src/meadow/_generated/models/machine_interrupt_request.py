from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineInterruptRequest")


@_attrs_define
class MachineInterruptRequest:
    """Optional request body for `POST /v1/machines/{machine_id}/interrupt`.

    Attributes:
        conversation_id (str | Unset): Target running conversation id. Optional when only one conversation is running.
    """

    conversation_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        conversation_id = self.conversation_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        conversation_id = d.pop("conversation_id", UNSET)

        machine_interrupt_request = cls(
            conversation_id=conversation_id,
        )

        return machine_interrupt_request
