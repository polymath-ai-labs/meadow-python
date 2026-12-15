from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BYOCPairingPollRequest")


@_attrs_define
class BYOCPairingPollRequest:
    """
    Attributes:
        pairing_id (str):
        device_code (str):
        proof_signature (str): Base64 Ed25519 signature over `meadow-byoc-pair-v1:<pairing_id>`.
    """

    pairing_id: str
    device_code: str = _attrs_field(repr=False)
    proof_signature: str = _attrs_field(repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        pairing_id = self.pairing_id

        device_code = self.device_code

        proof_signature = self.proof_signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pairing_id": pairing_id,
                "device_code": device_code,
                "proof_signature": proof_signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pairing_id = d.pop("pairing_id")

        device_code = d.pop("device_code")

        proof_signature = d.pop("proof_signature")

        byoc_pairing_poll_request = cls(
            pairing_id=pairing_id,
            device_code=device_code,
            proof_signature=proof_signature,
        )

        byoc_pairing_poll_request.additional_properties = d
        return byoc_pairing_poll_request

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
