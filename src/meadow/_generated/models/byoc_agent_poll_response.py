from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.byoc_agent_poll_response_object import BYOCAgentPollResponseObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.byoc_claim import BYOCClaim


T = TypeVar("T", bound="BYOCAgentPollResponse")


@_attrs_define
class BYOCAgentPollResponse:
    """
    Attributes:
        object_ (BYOCAgentPollResponseObject):
        node_id (str):
        epoch (int):
        server_time (datetime.datetime):
        session_active (bool | Unset):
        operation_active (bool | Unset):
        operation_deadline (datetime.datetime | Unset): Absolute cutoff for executing the delivered operation.
        operation_id (str | Unset):
        operation (str | Unset): A single JSON host operation encoded as base64. Delivered at most once.
        accepted (bool | Unset): The server accepted this sequence. Otherwise retry while the operation is active.
        claim (BYOCClaim | Unset):
    """

    object_: BYOCAgentPollResponseObject
    node_id: str
    epoch: int
    server_time: datetime.datetime
    session_active: bool | Unset = UNSET
    operation_active: bool | Unset = UNSET
    operation_deadline: datetime.datetime | Unset = UNSET
    operation_id: str | Unset = UNSET
    operation: str | Unset = UNSET
    accepted: bool | Unset = UNSET
    claim: BYOCClaim | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        node_id = self.node_id

        epoch = self.epoch

        server_time = self.server_time.isoformat()

        session_active = self.session_active

        operation_active = self.operation_active

        operation_deadline: str | Unset = UNSET
        if not isinstance(self.operation_deadline, Unset):
            operation_deadline = self.operation_deadline.isoformat()

        operation_id = self.operation_id

        operation = self.operation

        accepted = self.accepted

        claim: dict[str, Any] | Unset = UNSET
        if not isinstance(self.claim, Unset):
            claim = self.claim.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "node_id": node_id,
                "epoch": epoch,
                "server_time": server_time,
            }
        )
        if session_active is not UNSET:
            field_dict["session_active"] = session_active
        if operation_active is not UNSET:
            field_dict["operation_active"] = operation_active
        if operation_deadline is not UNSET:
            field_dict["operation_deadline"] = operation_deadline
        if operation_id is not UNSET:
            field_dict["operation_id"] = operation_id
        if operation is not UNSET:
            field_dict["operation"] = operation
        if accepted is not UNSET:
            field_dict["accepted"] = accepted
        if claim is not UNSET:
            field_dict["claim"] = claim

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.byoc_claim import BYOCClaim  # noqa: PLC0415

        d = dict(src_dict)
        object_ = BYOCAgentPollResponseObject(d.pop("object"))

        node_id = d.pop("node_id")

        epoch = d.pop("epoch")

        server_time = datetime.datetime.fromisoformat(d.pop("server_time"))

        session_active = d.pop("session_active", UNSET)

        operation_active = d.pop("operation_active", UNSET)

        _operation_deadline = d.pop("operation_deadline", UNSET)
        operation_deadline: datetime.datetime | Unset
        if isinstance(_operation_deadline, Unset):
            operation_deadline = UNSET
        else:
            operation_deadline = datetime.datetime.fromisoformat(_operation_deadline)

        operation_id = d.pop("operation_id", UNSET)

        operation = d.pop("operation", UNSET)

        accepted = d.pop("accepted", UNSET)

        _claim = d.pop("claim", UNSET)
        claim: BYOCClaim | Unset
        if isinstance(_claim, Unset):
            claim = UNSET
        else:
            claim = BYOCClaim.from_dict(_claim)

        byoc_agent_poll_response = cls(
            object_=object_,
            node_id=node_id,
            epoch=epoch,
            server_time=server_time,
            session_active=session_active,
            operation_active=operation_active,
            operation_deadline=operation_deadline,
            operation_id=operation_id,
            operation=operation,
            accepted=accepted,
            claim=claim,
        )

        byoc_agent_poll_response.additional_properties = d
        return byoc_agent_poll_response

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
