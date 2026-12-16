from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.byoc_pairing_approve_request_approved_arch import BYOCPairingApproveRequestApprovedArch
from ..models.byoc_pairing_approve_request_approved_os import BYOCPairingApproveRequestApprovedOs
from ..types import UNSET, Unset

T = TypeVar("T", bound="BYOCPairingApproveRequest")


@_attrs_define
class BYOCPairingApproveRequest:
    """
    Attributes:
        user_code (str):
        key_fingerprint (str):
        approved_os (BYOCPairingApproveRequestApprovedOs):
        approved_arch (BYOCPairingApproveRequestApprovedArch):
        approved_cpu (int):
        approved_memory_mb (int):
        approved_name (str | Unset): Display name selected during interactive review.
        interactive (bool | Unset): Allow foreground operations in a private host workspace until the claim ends.
            Required to be true when approving a dashboard-reviewed pairing.
        available_until (datetime.datetime | Unset): Hard cutoff for this host. Required if proposed and may only be
            shortened.
        approved_disk_mb (int | Unset):
        approved_gpu_sku (str | Unset):
        approved_gpu_count (int | Unset):
        approved_gpu_vram_gb (int | Unset):
        approved_tags (list[str] | Unset):
    """

    user_code: str
    key_fingerprint: str
    approved_os: BYOCPairingApproveRequestApprovedOs
    approved_arch: BYOCPairingApproveRequestApprovedArch
    approved_cpu: int
    approved_memory_mb: int
    approved_name: str | Unset = UNSET
    interactive: bool | Unset = UNSET
    available_until: datetime.datetime | Unset = UNSET
    approved_disk_mb: int | Unset = UNSET
    approved_gpu_sku: str | Unset = UNSET
    approved_gpu_count: int | Unset = UNSET
    approved_gpu_vram_gb: int | Unset = UNSET
    approved_tags: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        user_code = self.user_code

        key_fingerprint = self.key_fingerprint

        approved_os = self.approved_os.value

        approved_arch = self.approved_arch.value

        approved_cpu = self.approved_cpu

        approved_memory_mb = self.approved_memory_mb

        approved_name = self.approved_name

        interactive = self.interactive

        available_until: str | Unset = UNSET
        if not isinstance(self.available_until, Unset):
            available_until = self.available_until.isoformat()

        approved_disk_mb = self.approved_disk_mb

        approved_gpu_sku = self.approved_gpu_sku

        approved_gpu_count = self.approved_gpu_count

        approved_gpu_vram_gb = self.approved_gpu_vram_gb

        approved_tags: list[str] | Unset = UNSET
        if not isinstance(self.approved_tags, Unset):
            approved_tags = self.approved_tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_code": user_code,
                "key_fingerprint": key_fingerprint,
                "approved_os": approved_os,
                "approved_arch": approved_arch,
                "approved_cpu": approved_cpu,
                "approved_memory_mb": approved_memory_mb,
            }
        )
        if approved_name is not UNSET:
            field_dict["approved_name"] = approved_name
        if interactive is not UNSET:
            field_dict["interactive"] = interactive
        if available_until is not UNSET:
            field_dict["available_until"] = available_until
        if approved_disk_mb is not UNSET:
            field_dict["approved_disk_mb"] = approved_disk_mb
        if approved_gpu_sku is not UNSET:
            field_dict["approved_gpu_sku"] = approved_gpu_sku
        if approved_gpu_count is not UNSET:
            field_dict["approved_gpu_count"] = approved_gpu_count
        if approved_gpu_vram_gb is not UNSET:
            field_dict["approved_gpu_vram_gb"] = approved_gpu_vram_gb
        if approved_tags is not UNSET:
            field_dict["approved_tags"] = approved_tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_code = d.pop("user_code")

        key_fingerprint = d.pop("key_fingerprint")

        approved_os = BYOCPairingApproveRequestApprovedOs(d.pop("approved_os"))

        approved_arch = BYOCPairingApproveRequestApprovedArch(d.pop("approved_arch"))

        approved_cpu = d.pop("approved_cpu")

        approved_memory_mb = d.pop("approved_memory_mb")

        approved_name = d.pop("approved_name", UNSET)

        interactive = d.pop("interactive", UNSET)

        _available_until = d.pop("available_until", UNSET)
        available_until: datetime.datetime | Unset
        if isinstance(_available_until, Unset):
            available_until = UNSET
        else:
            available_until = datetime.datetime.fromisoformat(_available_until)

        approved_disk_mb = d.pop("approved_disk_mb", UNSET)

        approved_gpu_sku = d.pop("approved_gpu_sku", UNSET)

        approved_gpu_count = d.pop("approved_gpu_count", UNSET)

        approved_gpu_vram_gb = d.pop("approved_gpu_vram_gb", UNSET)

        approved_tags = cast(list[str], d.pop("approved_tags", UNSET))

        byoc_pairing_approve_request = cls(
            user_code=user_code,
            key_fingerprint=key_fingerprint,
            approved_os=approved_os,
            approved_arch=approved_arch,
            approved_cpu=approved_cpu,
            approved_memory_mb=approved_memory_mb,
            approved_name=approved_name,
            interactive=interactive,
            available_until=available_until,
            approved_disk_mb=approved_disk_mb,
            approved_gpu_sku=approved_gpu_sku,
            approved_gpu_count=approved_gpu_count,
            approved_gpu_vram_gb=approved_gpu_vram_gb,
            approved_tags=approved_tags,
        )

        byoc_pairing_approve_request.additional_properties = d
        return byoc_pairing_approve_request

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
