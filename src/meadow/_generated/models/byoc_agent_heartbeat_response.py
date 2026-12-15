from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.byoc_agent_heartbeat_response_object import BYOCAgentHeartbeatResponseObject
from ..models.byoc_agent_heartbeat_response_status import BYOCAgentHeartbeatResponseStatus

T = TypeVar("T", bound="BYOCAgentHeartbeatResponse")


@_attrs_define
class BYOCAgentHeartbeatResponse:
    """
    Attributes:
        object_ (BYOCAgentHeartbeatResponseObject):
        node_id (str):
        epoch (int):
        status (BYOCAgentHeartbeatResponseStatus):
        server_time (datetime.datetime):
        next_heartbeat_seconds (int):
    """

    object_: BYOCAgentHeartbeatResponseObject
    node_id: str
    epoch: int
    status: BYOCAgentHeartbeatResponseStatus
    server_time: datetime.datetime
    next_heartbeat_seconds: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        node_id = self.node_id

        epoch = self.epoch

        status = self.status.value

        server_time = self.server_time.isoformat()

        next_heartbeat_seconds = self.next_heartbeat_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "node_id": node_id,
                "epoch": epoch,
                "status": status,
                "server_time": server_time,
                "next_heartbeat_seconds": next_heartbeat_seconds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = BYOCAgentHeartbeatResponseObject(d.pop("object"))

        node_id = d.pop("node_id")

        epoch = d.pop("epoch")

        status = BYOCAgentHeartbeatResponseStatus(d.pop("status"))

        server_time = datetime.datetime.fromisoformat(d.pop("server_time"))

        next_heartbeat_seconds = d.pop("next_heartbeat_seconds")

        byoc_agent_heartbeat_response = cls(
            object_=object_,
            node_id=node_id,
            epoch=epoch,
            status=status,
            server_time=server_time,
            next_heartbeat_seconds=next_heartbeat_seconds,
        )

        byoc_agent_heartbeat_response.additional_properties = d
        return byoc_agent_heartbeat_response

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
