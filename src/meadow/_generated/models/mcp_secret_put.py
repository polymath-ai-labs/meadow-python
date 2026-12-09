from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MCPSecretPut")


@_attrs_define
class MCPSecretPut:
    """Unknown fields return 400.

    Attributes:
        value (str): The MCP server's key. Never returned.
        provider_key (str): The name of a stored `e2b` provider key the project may use.
        server (str): The MCP server's name in E2B's gateway, such as `exa`.
        field (str): The configuration field, such as `apiKey`.
        keys_may_use (bool | Unset): Let an API key with the `egress_secrets` scope name the secret in a create. Default
            false.
    """

    value: str = _attrs_field(repr=False)
    provider_key: str
    server: str
    field: str
    keys_may_use: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        provider_key = self.provider_key

        server = self.server

        field = self.field

        keys_may_use = self.keys_may_use

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "provider_key": provider_key,
                "server": server,
                "field": field,
            }
        )
        if keys_may_use is not UNSET:
            field_dict["keys_may_use"] = keys_may_use

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        value = d.pop("value")

        provider_key = d.pop("provider_key")

        server = d.pop("server")

        field = d.pop("field")

        keys_may_use = d.pop("keys_may_use", UNSET)

        mcp_secret_put = cls(
            value=value,
            provider_key=provider_key,
            server=server,
            field=field,
            keys_may_use=keys_may_use,
        )

        return mcp_secret_put
