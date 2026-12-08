from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mcp_secret_object import MCPSecretObject

T = TypeVar("T", bound="MCPSecret")


@_attrs_define
class MCPSecret:
    """One of a project's MCP secrets, without its value.

    Attributes:
        object_ (MCPSecretObject): Always `mcp_secret`.
        name (str): The secret's name, as a create names it in `{"secret": "<name>"}`.
        project_id (str): The project the secret belongs to.
        provider_key (str): The name of the `e2b` provider key the value may be sent with. Empty when that key was
            renamed away or deleted.
        server (str): The MCP server the value is for.
        field (str): The configuration field of that server the value fills.
        keys_may_use (bool): Whether an API key with the `egress_secrets` scope may name the secret in a create.
        created_at (datetime.datetime): When a secret with this name was first stored in the project.
        updated_at (datetime.datetime): When the secret was last stored or replaced.
    """

    object_: MCPSecretObject
    name: str
    project_id: str
    provider_key: str
    server: str
    field: str
    keys_may_use: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        name = self.name

        project_id = self.project_id

        provider_key = self.provider_key

        server = self.server

        field = self.field

        keys_may_use = self.keys_may_use

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "name": name,
                "project_id": project_id,
                "provider_key": provider_key,
                "server": server,
                "field": field,
                "keys_may_use": keys_may_use,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MCPSecretObject(d.pop("object"))

        name = d.pop("name")

        project_id = d.pop("project_id")

        provider_key = d.pop("provider_key")

        server = d.pop("server")

        field = d.pop("field")

        keys_may_use = d.pop("keys_may_use")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        mcp_secret = cls(
            object_=object_,
            name=name,
            project_id=project_id,
            provider_key=provider_key,
            server=server,
            field=field,
            keys_may_use=keys_may_use,
            created_at=created_at,
            updated_at=updated_at,
        )

        mcp_secret.additional_properties = d
        return mcp_secret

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
