from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.consume_cio_auth_nonce_request_purpose import ConsumeCIOAuthNonceRequestPurpose

T = TypeVar("T", bound="ConsumeCIOAuthNonceRequest")


@_attrs_define
class ConsumeCIOAuthNonceRequest:
    """
    Attributes:
        nonce (str): Single-use GitHub OAuth nonce or sealed code identifier. Hashed with SHA-256 on the server and
            never stored or logged in plaintext.
        purpose (ConsumeCIOAuthNonceRequestPurpose): Which OAuth step is consuming the nonce (`callback` for the state
            cookie or `handoff` for the sealed code cookie).
        expires_at (datetime.datetime): RFC3339 timestamp after which the spent nonce row is eligible for pruning.
    """

    nonce: str
    purpose: ConsumeCIOAuthNonceRequestPurpose
    expires_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        nonce = self.nonce

        purpose = self.purpose.value

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "nonce": nonce,
                "purpose": purpose,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        nonce = d.pop("nonce")

        purpose = ConsumeCIOAuthNonceRequestPurpose(d.pop("purpose"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        consume_cio_auth_nonce_request = cls(
            nonce=nonce,
            purpose=purpose,
            expires_at=expires_at,
        )

        consume_cio_auth_nonce_request.additional_properties = d
        return consume_cio_auth_nonce_request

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
