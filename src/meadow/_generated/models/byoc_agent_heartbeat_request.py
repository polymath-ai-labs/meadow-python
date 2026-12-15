from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BYOCAgentHeartbeatRequest")


@_attrs_define
class BYOCAgentHeartbeatRequest:
    """
    Attributes:
        free_slots (int):
        active_machine_id (str | Unset):
        active_job_digest (str | Unset):
        reported_free_vram_gb (int | Unset):
    """

    free_slots: int
    active_machine_id: str | Unset = UNSET
    active_job_digest: str | Unset = UNSET
    reported_free_vram_gb: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        free_slots = self.free_slots

        active_machine_id = self.active_machine_id

        active_job_digest = self.active_job_digest

        reported_free_vram_gb = self.reported_free_vram_gb

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "free_slots": free_slots,
            }
        )
        if active_machine_id is not UNSET:
            field_dict["active_machine_id"] = active_machine_id
        if active_job_digest is not UNSET:
            field_dict["active_job_digest"] = active_job_digest
        if reported_free_vram_gb is not UNSET:
            field_dict["reported_free_vram_gb"] = reported_free_vram_gb

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        free_slots = d.pop("free_slots")

        active_machine_id = d.pop("active_machine_id", UNSET)

        active_job_digest = d.pop("active_job_digest", UNSET)

        reported_free_vram_gb = d.pop("reported_free_vram_gb", UNSET)

        byoc_agent_heartbeat_request = cls(
            free_slots=free_slots,
            active_machine_id=active_machine_id,
            active_job_digest=active_job_digest,
            reported_free_vram_gb=reported_free_vram_gb,
        )

        byoc_agent_heartbeat_request.additional_properties = d
        return byoc_agent_heartbeat_request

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
