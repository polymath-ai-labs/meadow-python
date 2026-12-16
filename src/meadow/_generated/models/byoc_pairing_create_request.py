from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.byoc_pairing_create_request_proposed_arch import BYOCPairingCreateRequestProposedArch
from ..models.byoc_pairing_create_request_proposed_os import BYOCPairingCreateRequestProposedOs
from ..types import UNSET, Unset

T = TypeVar("T", bound="BYOCPairingCreateRequest")


@_attrs_define
class BYOCPairingCreateRequest:
    """
    Attributes:
        node_name (str): Human-readable node name.
        public_key_ed25519 (str): Standard base64-encoded 32-byte Ed25519 public key.
        proposed_os (BYOCPairingCreateRequestProposedOs):
        proposed_arch (BYOCPairingCreateRequestProposedArch):
        proposed_cpu (int):
        proposed_memory_mb (int):
        interactive (bool | Unset): Request interactive host attachment. Requires the byoc-attach flag.
        dashboard_review (bool | Unset): Offer this pending interactive host for review to its owner in the dashboard.
            Requires interactive set to true and the byoc-attach flag.
        proposed_available_until (datetime.datetime | Unset): Latest allowed cutoff set by the host.
        requester_hostname (str | Unset): Local hostname shown on the approval screen.
        loopback_callback_url (str | Unset): Optional loopback callback URL on 127.0.0.1 or localhost.
        proposed_disk_mb (int | Unset):
        proposed_gpu_sku (str | Unset):
        proposed_gpu_count (int | Unset):
        proposed_gpu_vram_gb (int | Unset):
        proposed_tags (list[str] | Unset):
    """

    node_name: str
    public_key_ed25519: str
    proposed_os: BYOCPairingCreateRequestProposedOs
    proposed_arch: BYOCPairingCreateRequestProposedArch
    proposed_cpu: int
    proposed_memory_mb: int
    interactive: bool | Unset = UNSET
    dashboard_review: bool | Unset = UNSET
    proposed_available_until: datetime.datetime | Unset = UNSET
    requester_hostname: str | Unset = UNSET
    loopback_callback_url: str | Unset = UNSET
    proposed_disk_mb: int | Unset = UNSET
    proposed_gpu_sku: str | Unset = UNSET
    proposed_gpu_count: int | Unset = UNSET
    proposed_gpu_vram_gb: int | Unset = UNSET
    proposed_tags: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        node_name = self.node_name

        public_key_ed25519 = self.public_key_ed25519

        proposed_os = self.proposed_os.value

        proposed_arch = self.proposed_arch.value

        proposed_cpu = self.proposed_cpu

        proposed_memory_mb = self.proposed_memory_mb

        interactive = self.interactive

        dashboard_review = self.dashboard_review

        proposed_available_until: str | Unset = UNSET
        if not isinstance(self.proposed_available_until, Unset):
            proposed_available_until = self.proposed_available_until.isoformat()

        requester_hostname = self.requester_hostname

        loopback_callback_url = self.loopback_callback_url

        proposed_disk_mb = self.proposed_disk_mb

        proposed_gpu_sku = self.proposed_gpu_sku

        proposed_gpu_count = self.proposed_gpu_count

        proposed_gpu_vram_gb = self.proposed_gpu_vram_gb

        proposed_tags: list[str] | Unset = UNSET
        if not isinstance(self.proposed_tags, Unset):
            proposed_tags = self.proposed_tags

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "node_name": node_name,
                "public_key_ed25519": public_key_ed25519,
                "proposed_os": proposed_os,
                "proposed_arch": proposed_arch,
                "proposed_cpu": proposed_cpu,
                "proposed_memory_mb": proposed_memory_mb,
            }
        )
        if interactive is not UNSET:
            field_dict["interactive"] = interactive
        if dashboard_review is not UNSET:
            field_dict["dashboard_review"] = dashboard_review
        if proposed_available_until is not UNSET:
            field_dict["proposed_available_until"] = proposed_available_until
        if requester_hostname is not UNSET:
            field_dict["requester_hostname"] = requester_hostname
        if loopback_callback_url is not UNSET:
            field_dict["loopback_callback_url"] = loopback_callback_url
        if proposed_disk_mb is not UNSET:
            field_dict["proposed_disk_mb"] = proposed_disk_mb
        if proposed_gpu_sku is not UNSET:
            field_dict["proposed_gpu_sku"] = proposed_gpu_sku
        if proposed_gpu_count is not UNSET:
            field_dict["proposed_gpu_count"] = proposed_gpu_count
        if proposed_gpu_vram_gb is not UNSET:
            field_dict["proposed_gpu_vram_gb"] = proposed_gpu_vram_gb
        if proposed_tags is not UNSET:
            field_dict["proposed_tags"] = proposed_tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        node_name = d.pop("node_name")

        public_key_ed25519 = d.pop("public_key_ed25519")

        proposed_os = BYOCPairingCreateRequestProposedOs(d.pop("proposed_os"))

        proposed_arch = BYOCPairingCreateRequestProposedArch(d.pop("proposed_arch"))

        proposed_cpu = d.pop("proposed_cpu")

        proposed_memory_mb = d.pop("proposed_memory_mb")

        interactive = d.pop("interactive", UNSET)

        dashboard_review = d.pop("dashboard_review", UNSET)

        _proposed_available_until = d.pop("proposed_available_until", UNSET)
        proposed_available_until: datetime.datetime | Unset
        if isinstance(_proposed_available_until, Unset):
            proposed_available_until = UNSET
        else:
            proposed_available_until = datetime.datetime.fromisoformat(_proposed_available_until)

        requester_hostname = d.pop("requester_hostname", UNSET)

        loopback_callback_url = d.pop("loopback_callback_url", UNSET)

        proposed_disk_mb = d.pop("proposed_disk_mb", UNSET)

        proposed_gpu_sku = d.pop("proposed_gpu_sku", UNSET)

        proposed_gpu_count = d.pop("proposed_gpu_count", UNSET)

        proposed_gpu_vram_gb = d.pop("proposed_gpu_vram_gb", UNSET)

        proposed_tags = cast(list[str], d.pop("proposed_tags", UNSET))

        byoc_pairing_create_request = cls(
            node_name=node_name,
            public_key_ed25519=public_key_ed25519,
            proposed_os=proposed_os,
            proposed_arch=proposed_arch,
            proposed_cpu=proposed_cpu,
            proposed_memory_mb=proposed_memory_mb,
            interactive=interactive,
            dashboard_review=dashboard_review,
            proposed_available_until=proposed_available_until,
            requester_hostname=requester_hostname,
            loopback_callback_url=loopback_callback_url,
            proposed_disk_mb=proposed_disk_mb,
            proposed_gpu_sku=proposed_gpu_sku,
            proposed_gpu_count=proposed_gpu_count,
            proposed_gpu_vram_gb=proposed_gpu_vram_gb,
            proposed_tags=proposed_tags,
        )

        byoc_pairing_create_request.additional_properties = d
        return byoc_pairing_create_request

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
