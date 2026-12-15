from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.byoc_pairing_created_object import BYOCPairingCreatedObject
from ..models.byoc_pairing_created_status import BYOCPairingCreatedStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BYOCPairingCreated")


@_attrs_define
class BYOCPairingCreated:
    """
    Attributes:
        object_ (BYOCPairingCreatedObject):
        id (str):
        project_id (str):
        node_name (str):
        device_code (str): Single-use pairing secret returned once. Meadow stores only its SHA-256 hash.
        user_code (str): Short RFC 8628 verification code to compare during approval.
        key_fingerprint (str): SHA-256 hex fingerprint of the node Ed25519 public key.
        status (BYOCPairingCreatedStatus):
        expires_at (datetime.datetime):
        created_at (datetime.datetime):
        requester_hostname (str | Unset):
        requester_addr (str | Unset):
        loopback_callback_url (str | Unset):
    """

    object_: BYOCPairingCreatedObject
    id: str
    project_id: str
    node_name: str
    device_code: str = _attrs_field(repr=False)
    user_code: str = _attrs_field(repr=False)
    key_fingerprint: str
    status: BYOCPairingCreatedStatus
    expires_at: datetime.datetime
    created_at: datetime.datetime
    requester_hostname: str | Unset = UNSET
    requester_addr: str | Unset = UNSET
    loopback_callback_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        project_id = self.project_id

        node_name = self.node_name

        device_code = self.device_code

        user_code = self.user_code

        key_fingerprint = self.key_fingerprint

        status = self.status.value

        expires_at = self.expires_at.isoformat()

        created_at = self.created_at.isoformat()

        requester_hostname = self.requester_hostname

        requester_addr = self.requester_addr

        loopback_callback_url = self.loopback_callback_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "project_id": project_id,
                "node_name": node_name,
                "device_code": device_code,
                "user_code": user_code,
                "key_fingerprint": key_fingerprint,
                "status": status,
                "expires_at": expires_at,
                "created_at": created_at,
            }
        )
        if requester_hostname is not UNSET:
            field_dict["requester_hostname"] = requester_hostname
        if requester_addr is not UNSET:
            field_dict["requester_addr"] = requester_addr
        if loopback_callback_url is not UNSET:
            field_dict["loopback_callback_url"] = loopback_callback_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = BYOCPairingCreatedObject(d.pop("object"))

        id = d.pop("id")

        project_id = d.pop("project_id")

        node_name = d.pop("node_name")

        device_code = d.pop("device_code")

        user_code = d.pop("user_code")

        key_fingerprint = d.pop("key_fingerprint")

        status = BYOCPairingCreatedStatus(d.pop("status"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        requester_hostname = d.pop("requester_hostname", UNSET)

        requester_addr = d.pop("requester_addr", UNSET)

        loopback_callback_url = d.pop("loopback_callback_url", UNSET)

        byoc_pairing_created = cls(
            object_=object_,
            id=id,
            project_id=project_id,
            node_name=node_name,
            device_code=device_code,
            user_code=user_code,
            key_fingerprint=key_fingerprint,
            status=status,
            expires_at=expires_at,
            created_at=created_at,
            requester_hostname=requester_hostname,
            requester_addr=requester_addr,
            loopback_callback_url=loopback_callback_url,
        )

        byoc_pairing_created.additional_properties = d
        return byoc_pairing_created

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
