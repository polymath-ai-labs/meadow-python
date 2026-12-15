from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.byoc_agent_complete_request_outcome import BYOCAgentCompleteRequestOutcome
from ..types import UNSET, Unset

T = TypeVar("T", bound="BYOCAgentCompleteRequest")


@_attrs_define
class BYOCAgentCompleteRequest:
    """
    Attributes:
        claim_id (str):
        outcome (BYOCAgentCompleteRequestOutcome):
        exit_code (int | Unset):
        detail (str | Unset):
    """

    claim_id: str
    outcome: BYOCAgentCompleteRequestOutcome
    exit_code: int | Unset = UNSET
    detail: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        claim_id = self.claim_id

        outcome = self.outcome.value

        exit_code = self.exit_code

        detail = self.detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "claim_id": claim_id,
                "outcome": outcome,
            }
        )
        if exit_code is not UNSET:
            field_dict["exit_code"] = exit_code
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        claim_id = d.pop("claim_id")

        outcome = BYOCAgentCompleteRequestOutcome(d.pop("outcome"))

        exit_code = d.pop("exit_code", UNSET)

        detail = d.pop("detail", UNSET)

        byoc_agent_complete_request = cls(
            claim_id=claim_id,
            outcome=outcome,
            exit_code=exit_code,
            detail=detail,
        )

        byoc_agent_complete_request.additional_properties = d
        return byoc_agent_complete_request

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
