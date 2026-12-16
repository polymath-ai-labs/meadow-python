from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BYOCAgentPollRequest")


@_attrs_define
class BYOCAgentPollRequest:
    """
    Attributes:
        session_claim_id (str | Unset): Check a running claim and receive its next operation.
        operation_id (str | Unset):
        sequence (int | Unset):
        reply (str | Unset): One JSON operation result frame encoded as base64.
        max_wait_seconds (int | Unset):
    """

    session_claim_id: str | Unset = UNSET
    operation_id: str | Unset = UNSET
    sequence: int | Unset = UNSET
    reply: str | Unset = UNSET
    max_wait_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        session_claim_id = self.session_claim_id

        operation_id = self.operation_id

        sequence = self.sequence

        reply = self.reply

        max_wait_seconds = self.max_wait_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if session_claim_id is not UNSET:
            field_dict["session_claim_id"] = session_claim_id
        if operation_id is not UNSET:
            field_dict["operation_id"] = operation_id
        if sequence is not UNSET:
            field_dict["sequence"] = sequence
        if reply is not UNSET:
            field_dict["reply"] = reply
        if max_wait_seconds is not UNSET:
            field_dict["max_wait_seconds"] = max_wait_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        session_claim_id = d.pop("session_claim_id", UNSET)

        operation_id = d.pop("operation_id", UNSET)

        sequence = d.pop("sequence", UNSET)

        reply = d.pop("reply", UNSET)

        max_wait_seconds = d.pop("max_wait_seconds", UNSET)

        byoc_agent_poll_request = cls(
            session_claim_id=session_claim_id,
            operation_id=operation_id,
            sequence=sequence,
            reply=reply,
            max_wait_seconds=max_wait_seconds,
        )

        byoc_agent_poll_request.additional_properties = d
        return byoc_agent_poll_request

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
