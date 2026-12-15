from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CIWebhookAck")


@_attrs_define
class CIWebhookAck:
    """
    Attributes:
        delivery_id (str):
        outcome (str):
        job_id (str | Unset):
        duplicate (bool | Unset):
    """

    delivery_id: str
    outcome: str
    job_id: str | Unset = UNSET
    duplicate: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        delivery_id = self.delivery_id

        outcome = self.outcome

        job_id = self.job_id

        duplicate = self.duplicate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "delivery_id": delivery_id,
                "outcome": outcome,
            }
        )
        if job_id is not UNSET:
            field_dict["job_id"] = job_id
        if duplicate is not UNSET:
            field_dict["duplicate"] = duplicate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        delivery_id = d.pop("delivery_id")

        outcome = d.pop("outcome")

        job_id = d.pop("job_id", UNSET)

        duplicate = d.pop("duplicate", UNSET)

        ci_webhook_ack = cls(
            delivery_id=delivery_id,
            outcome=outcome,
            job_id=job_id,
            duplicate=duplicate,
        )

        ci_webhook_ack.additional_properties = d
        return ci_webhook_ack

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
