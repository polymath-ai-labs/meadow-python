from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.byoc_node_approved_arch import BYOCNodeApprovedArch
from ..models.byoc_node_approved_os import BYOCNodeApprovedOs
from ..models.byoc_node_isolation_tier import BYOCNodeIsolationTier
from ..models.byoc_node_object import BYOCNodeObject
from ..models.byoc_node_status import BYOCNodeStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.byoc_hardware import BYOCHardware
    from ..models.byoc_node_lease import BYOCNodeLease


T = TypeVar("T", bound="BYOCNode")


@_attrs_define
class BYOCNode:
    """
    Attributes:
        object_ (BYOCNodeObject):
        id (str):
        project_id (str):
        owner_user_id (str):
        name (str):
        key_fingerprint (str):
        status (BYOCNodeStatus):
        isolation_tier (BYOCNodeIsolationTier):
        approved_os (BYOCNodeApprovedOs):
        approved_arch (BYOCNodeApprovedArch):
        approved_cpu (int):
        approved_memory_mb (int):
        approved_gpu_sku (str):
        approved_gpu_count (int):
        approved_gpu_vram_gb (int):
        approved_tags (list[str]):
        max_slots (int):
        epoch (int):
        created_at (datetime.datetime):
        detected (BYOCHardware | Unset): Hardware reported at attachment before the owner's routing limits.
        interactive (bool | Unset): Allow foreground operations in a private host workspace until the claim ends.
        available_until (datetime.datetime | Unset): Hard cutoff for this host. Omit for a permanent attachment.
        approved_disk_mb (int | Unset):
        revoked_at (datetime.datetime | None | Unset):
        lease (BYOCNodeLease | Unset):
    """

    object_: BYOCNodeObject
    id: str
    project_id: str
    owner_user_id: str
    name: str
    key_fingerprint: str
    status: BYOCNodeStatus
    isolation_tier: BYOCNodeIsolationTier
    approved_os: BYOCNodeApprovedOs
    approved_arch: BYOCNodeApprovedArch
    approved_cpu: int
    approved_memory_mb: int
    approved_gpu_sku: str
    approved_gpu_count: int
    approved_gpu_vram_gb: int
    approved_tags: list[str]
    max_slots: int
    epoch: int
    created_at: datetime.datetime
    detected: BYOCHardware | Unset = UNSET
    interactive: bool | Unset = UNSET
    available_until: datetime.datetime | Unset = UNSET
    approved_disk_mb: int | Unset = UNSET
    revoked_at: datetime.datetime | None | Unset = UNSET
    lease: BYOCNodeLease | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        project_id = self.project_id

        owner_user_id = self.owner_user_id

        name = self.name

        key_fingerprint = self.key_fingerprint

        status = self.status.value

        isolation_tier = self.isolation_tier.value

        approved_os = self.approved_os.value

        approved_arch = self.approved_arch.value

        approved_cpu = self.approved_cpu

        approved_memory_mb = self.approved_memory_mb

        approved_gpu_sku = self.approved_gpu_sku

        approved_gpu_count = self.approved_gpu_count

        approved_gpu_vram_gb = self.approved_gpu_vram_gb

        approved_tags = self.approved_tags

        max_slots = self.max_slots

        epoch = self.epoch

        created_at = self.created_at.isoformat()

        detected: dict[str, Any] | Unset = UNSET
        if not isinstance(self.detected, Unset):
            detected = self.detected.to_dict()

        interactive = self.interactive

        available_until: str | Unset = UNSET
        if not isinstance(self.available_until, Unset):
            available_until = self.available_until.isoformat()

        approved_disk_mb = self.approved_disk_mb

        revoked_at: None | str | Unset
        if isinstance(self.revoked_at, Unset):
            revoked_at = UNSET
        elif isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        lease: dict[str, Any] | Unset = UNSET
        if not isinstance(self.lease, Unset):
            lease = self.lease.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "project_id": project_id,
                "owner_user_id": owner_user_id,
                "name": name,
                "key_fingerprint": key_fingerprint,
                "status": status,
                "isolation_tier": isolation_tier,
                "approved_os": approved_os,
                "approved_arch": approved_arch,
                "approved_cpu": approved_cpu,
                "approved_memory_mb": approved_memory_mb,
                "approved_gpu_sku": approved_gpu_sku,
                "approved_gpu_count": approved_gpu_count,
                "approved_gpu_vram_gb": approved_gpu_vram_gb,
                "approved_tags": approved_tags,
                "max_slots": max_slots,
                "epoch": epoch,
                "created_at": created_at,
            }
        )
        if detected is not UNSET:
            field_dict["detected"] = detected
        if interactive is not UNSET:
            field_dict["interactive"] = interactive
        if available_until is not UNSET:
            field_dict["available_until"] = available_until
        if approved_disk_mb is not UNSET:
            field_dict["approved_disk_mb"] = approved_disk_mb
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if lease is not UNSET:
            field_dict["lease"] = lease

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.byoc_hardware import BYOCHardware  # noqa: PLC0415
        from ..models.byoc_node_lease import BYOCNodeLease  # noqa: PLC0415

        d = dict(src_dict)
        object_ = BYOCNodeObject(d.pop("object"))

        id = d.pop("id")

        project_id = d.pop("project_id")

        owner_user_id = d.pop("owner_user_id")

        name = d.pop("name")

        key_fingerprint = d.pop("key_fingerprint")

        status = BYOCNodeStatus(d.pop("status"))

        isolation_tier = BYOCNodeIsolationTier(d.pop("isolation_tier"))

        approved_os = BYOCNodeApprovedOs(d.pop("approved_os"))

        approved_arch = BYOCNodeApprovedArch(d.pop("approved_arch"))

        approved_cpu = d.pop("approved_cpu")

        approved_memory_mb = d.pop("approved_memory_mb")

        approved_gpu_sku = d.pop("approved_gpu_sku")

        approved_gpu_count = d.pop("approved_gpu_count")

        approved_gpu_vram_gb = d.pop("approved_gpu_vram_gb")

        approved_tags = cast(list[str], d.pop("approved_tags"))

        max_slots = d.pop("max_slots")

        epoch = d.pop("epoch")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _detected = d.pop("detected", UNSET)
        detected: BYOCHardware | Unset
        if isinstance(_detected, Unset):
            detected = UNSET
        else:
            detected = BYOCHardware.from_dict(_detected)

        interactive = d.pop("interactive", UNSET)

        _available_until = d.pop("available_until", UNSET)
        available_until: datetime.datetime | Unset
        if isinstance(_available_until, Unset):
            available_until = UNSET
        else:
            available_until = datetime.datetime.fromisoformat(_available_until)

        approved_disk_mb = d.pop("approved_disk_mb", UNSET)

        def _parse_revoked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at", UNSET))

        _lease = d.pop("lease", UNSET)
        lease: BYOCNodeLease | Unset
        if isinstance(_lease, Unset):
            lease = UNSET
        else:
            lease = BYOCNodeLease.from_dict(_lease)

        byoc_node = cls(
            object_=object_,
            id=id,
            project_id=project_id,
            owner_user_id=owner_user_id,
            name=name,
            key_fingerprint=key_fingerprint,
            status=status,
            isolation_tier=isolation_tier,
            approved_os=approved_os,
            approved_arch=approved_arch,
            approved_cpu=approved_cpu,
            approved_memory_mb=approved_memory_mb,
            approved_gpu_sku=approved_gpu_sku,
            approved_gpu_count=approved_gpu_count,
            approved_gpu_vram_gb=approved_gpu_vram_gb,
            approved_tags=approved_tags,
            max_slots=max_slots,
            epoch=epoch,
            created_at=created_at,
            detected=detected,
            interactive=interactive,
            available_until=available_until,
            approved_disk_mb=approved_disk_mb,
            revoked_at=revoked_at,
            lease=lease,
        )

        byoc_node.additional_properties = d
        return byoc_node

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
