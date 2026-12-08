from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StarSlingDeviceTokenRequest")


@_attrs_define
class StarSlingDeviceTokenRequest:
    """
    Attributes:
        device_code (str): Device verification code returned by `requestStarSlingDeviceCode`.
        grant_type (str | Unset): Device-flow grant type. Defaults to `urn:ietf:params:oauth:grant-type:device_code`.
        client_id (str | Unset): OAuth device-flow client identifier. Defaults to `sling`.
    """

    device_code: str
    grant_type: str | Unset = UNSET
    client_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        device_code = self.device_code

        grant_type = self.grant_type

        client_id = self.client_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "device_code": device_code,
            }
        )
        if grant_type is not UNSET:
            field_dict["grant_type"] = grant_type
        if client_id is not UNSET:
            field_dict["client_id"] = client_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        device_code = d.pop("device_code")

        grant_type = d.pop("grant_type", UNSET)

        client_id = d.pop("client_id", UNSET)

        star_sling_device_token_request = cls(
            device_code=device_code,
            grant_type=grant_type,
            client_id=client_id,
        )

        star_sling_device_token_request.additional_properties = d
        return star_sling_device_token_request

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
