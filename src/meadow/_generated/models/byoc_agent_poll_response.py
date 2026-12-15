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
        claim (BYOCClaim | Unset):
    """

    object_: BYOCAgentPollResponseObject
    node_id: str
    epoch: int
    server_time: datetime.datetime
    claim: BYOCClaim | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        node_id = self.node_id

        epoch = self.epoch

        server_time = self.server_time.isoformat()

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
