from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineSteerRequest")


@_attrs_define
class MachineSteerRequest:
    """Request body for `POST /v1/machines/{machine_id}/steer`.

    Attributes:
        message (str): Mid-turn guidance text delivered to the running harness. Never logged.
        conversation_id (str | Unset): Target running conversation id. Optional when only one conversation is running.
    """

    message: str
    conversation_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        conversation_id = self.conversation_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "message": message,
            }
        )
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        conversation_id = d.pop("conversation_id", UNSET)

        machine_steer_request = cls(
            message=message,
            conversation_id=conversation_id,
        )

        return machine_steer_request
