from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BYOCNodeLease")


@_attrs_define
class BYOCNodeLease:
    """
    Attributes:
        epoch (int):
        heartbeat_at (datetime.datetime):
        free_slots (int):
        consecutive_prepare_failures (int):
        active_machine_id (None | str | Unset):
        active_job_digest (None | str | Unset):
        degraded_until (datetime.datetime | None | Unset):
        reported_free_vram_gb (int | None | Unset):
    """

    epoch: int
    heartbeat_at: datetime.datetime
    free_slots: int
    consecutive_prepare_failures: int
    active_machine_id: None | str | Unset = UNSET
    active_job_digest: None | str | Unset = UNSET
    degraded_until: datetime.datetime | None | Unset = UNSET
    reported_free_vram_gb: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        heartbeat_at = self.heartbeat_at.isoformat()

        free_slots = self.free_slots

        consecutive_prepare_failures = self.consecutive_prepare_failures

        active_machine_id: None | str | Unset
        if isinstance(self.active_machine_id, Unset):
            active_machine_id = UNSET
        else:
            active_machine_id = self.active_machine_id

        active_job_digest: None | str | Unset
        if isinstance(self.active_job_digest, Unset):
            active_job_digest = UNSET
        else:
            active_job_digest = self.active_job_digest

        degraded_until: None | str | Unset
        if isinstance(self.degraded_until, Unset):
            degraded_until = UNSET
        elif isinstance(self.degraded_until, datetime.datetime):
            degraded_until = self.degraded_until.isoformat()
        else:
            degraded_until = self.degraded_until

        reported_free_vram_gb: int | None | Unset
        if isinstance(self.reported_free_vram_gb, Unset):
            reported_free_vram_gb = UNSET
        else:
            reported_free_vram_gb = self.reported_free_vram_gb

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "epoch": epoch,
                "heartbeat_at": heartbeat_at,
                "free_slots": free_slots,
                "consecutive_prepare_failures": consecutive_prepare_failures,
            }
        )
        if active_machine_id is not UNSET:
            field_dict["active_machine_id"] = active_machine_id
        if active_job_digest is not UNSET:
            field_dict["active_job_digest"] = active_job_digest
        if degraded_until is not UNSET:
            field_dict["degraded_until"] = degraded_until
        if reported_free_vram_gb is not UNSET:
            field_dict["reported_free_vram_gb"] = reported_free_vram_gb

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        epoch = d.pop("epoch")

        heartbeat_at = datetime.datetime.fromisoformat(d.pop("heartbeat_at"))

        free_slots = d.pop("free_slots")

        consecutive_prepare_failures = d.pop("consecutive_prepare_failures")

        def _parse_active_machine_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        active_machine_id = _parse_active_machine_id(d.pop("active_machine_id", UNSET))

        def _parse_active_job_digest(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        active_job_digest = _parse_active_job_digest(d.pop("active_job_digest", UNSET))

        def _parse_degraded_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                degraded_until_type_0 = datetime.datetime.fromisoformat(data)

                return degraded_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        degraded_until = _parse_degraded_until(d.pop("degraded_until", UNSET))

        def _parse_reported_free_vram_gb(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reported_free_vram_gb = _parse_reported_free_vram_gb(d.pop("reported_free_vram_gb", UNSET))

        byoc_node_lease = cls(
            epoch=epoch,
            heartbeat_at=heartbeat_at,
            free_slots=free_slots,
            consecutive_prepare_failures=consecutive_prepare_failures,
            active_machine_id=active_machine_id,
            active_job_digest=active_job_digest,
            degraded_until=degraded_until,
            reported_free_vram_gb=reported_free_vram_gb,
        )

        byoc_node_lease.additional_properties = d
        return byoc_node_lease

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
