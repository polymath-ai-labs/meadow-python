from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BYOCAgentStartAckRequest")


@_attrs_define
class BYOCAgentStartAckRequest:
    """
    Attributes:
        claim_id (str):
        start_auth_nonce (str):
    """

    claim_id: str
    start_auth_nonce: str = _attrs_field(repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        claim_id = self.claim_id

        start_auth_nonce = self.start_auth_nonce

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "claim_id": claim_id,
                "start_auth_nonce": start_auth_nonce,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        claim_id = d.pop("claim_id")

        start_auth_nonce = d.pop("start_auth_nonce")

        byoc_agent_start_ack_request = cls(
            claim_id=claim_id,
            start_auth_nonce=start_auth_nonce,
        )

        byoc_agent_start_ack_request.additional_properties = d
        return byoc_agent_start_ack_request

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
