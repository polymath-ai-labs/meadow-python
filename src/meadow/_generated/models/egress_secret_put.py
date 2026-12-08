from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EgressSecretPut")


@_attrs_define
class EgressSecretPut:
    """Unknown fields return 400.

    Attributes:
        value (str): The whole header value, such as `Bearer <token>`, or the JSON string the body field gets. Never
            returned.
        hosts (list[str]): Exact host names, lowercase, with no wildcard, port, path or IP address.
        header (str | Unset): The HTTP header the provider sets, such as `Authorization` or `x-api-key`. Send exactly
            one of `header` and `json_field`.
        json_field (str | Unset): A top-level JSON body field that Blaxel's proxy sets to the value on POST, PUT and
            PATCH requests with a JSON body to `hosts`. Send exactly one of `header` and `json_field`. Behind the `blaxel-
            egress-json` feature flag; a create that names such a secret runs on Blaxel only.
        keys_may_use (bool | Unset): Let an API key with the `egress_secrets` scope name the secret in a create. Default
            false.
    """

    value: str = _attrs_field(repr=False)
    hosts: list[str]
    header: str | Unset = UNSET
    json_field: str | Unset = UNSET
    keys_may_use: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        hosts = self.hosts

        header = self.header

        json_field = self.json_field

        keys_may_use = self.keys_may_use

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "hosts": hosts,
            }
        )
        if header is not UNSET:
            field_dict["header"] = header
        if json_field is not UNSET:
            field_dict["json_field"] = json_field
        if keys_may_use is not UNSET:
            field_dict["keys_may_use"] = keys_may_use

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        hosts = cast(list[str], d.pop("hosts"))

        header = d.pop("header", UNSET)

        json_field = d.pop("json_field", UNSET)

        keys_may_use = d.pop("keys_may_use", UNSET)

        egress_secret_put = cls(
            value=value,
            hosts=hosts,
            header=header,
            json_field=json_field,
            keys_may_use=keys_may_use,
        )

        return egress_secret_put
