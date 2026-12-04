from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mcp_gateway_token_object import MCPGatewayTokenObject

T = TypeVar("T", bound="MCPGatewayToken")


@_attrs_define
class MCPGatewayToken:
    """How to reach a sandbox's MCP gateway. A credential.

    Attributes:
        object_ (MCPGatewayTokenObject): Always `mcp_gateway_token`.
        sandbox_id (str): The sandbox.
        url (str): The gateway's MCP endpoint (streamable HTTP).
        token (str): The bearer token the gateway checks: send `Authorization: Bearer <token>`. Read from the sandbox on
            each call and never stored by Meadow.
        mcp_servers (list[str]): The names of the MCP servers the gateway serves.
    """

    object_: MCPGatewayTokenObject
    sandbox_id: str
    url: str = _attrs_field(repr=False)
    token: str = _attrs_field(repr=False)
    mcp_servers: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        sandbox_id = self.sandbox_id

        url = self.url

        token = self.token

        mcp_servers = self.mcp_servers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "sandbox_id": sandbox_id,
                "url": url,
                "token": token,
                "mcp_servers": mcp_servers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MCPGatewayTokenObject(d.pop("object"))

        sandbox_id = d.pop("sandbox_id")

        url = d.pop("url")

        token = d.pop("token")

        mcp_servers = cast(list[str], d.pop("mcp_servers"))

        mcp_gateway_token = cls(
            object_=object_,
            sandbox_id=sandbox_id,
            url=url,
            token=token,
            mcp_servers=mcp_servers,
        )

        mcp_gateway_token.additional_properties = d
        return mcp_gateway_token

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
