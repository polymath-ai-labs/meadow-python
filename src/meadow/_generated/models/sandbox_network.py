from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_network_mesh_scope import SandboxNetworkMeshScope
from ..models.sandbox_network_object import SandboxNetworkObject

if TYPE_CHECKING:
    from ..models.sandbox_network_member import SandboxNetworkMember


T = TypeVar("T", bound="SandboxNetwork")


@_attrs_define
class SandboxNetwork:
    """A private network between sandboxes of one project, one provider and one provider key.

    Attributes:
        object_ (SandboxNetworkObject): Always `sandbox_network`.
        id (str): Pass as `private_network_id` on `POST /v1/sandboxes`.
        project_id (str): The project every member belongs to.
        name (str): The name given at create.
        provider (str): The provider every member runs on.
        provider_key_id (str): The provider key every member uses.
        mesh_scope (SandboxNetworkMeshScope): - `network`: only the network's members reach each other through it.
            - `provider_workspace`: Modal I6PN. Every I6PN sandbox in the same Modal
              workspace and region can reach the members.
        members (list[SandboxNetworkMember]): The live members, oldest first. A sandbox that ended or failed is not
            listed.
        created_at (datetime.datetime): When the network was created.
    """

    object_: SandboxNetworkObject
    id: str
    project_id: str
    name: str
    provider: str
    provider_key_id: str
    mesh_scope: SandboxNetworkMeshScope
    members: list[SandboxNetworkMember]
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        project_id = self.project_id

        name = self.name

        provider = self.provider

        provider_key_id = self.provider_key_id

        mesh_scope = self.mesh_scope.value

        members = []
        for members_item_data in self.members:
            members_item = members_item_data.to_dict()
            members.append(members_item)

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "project_id": project_id,
                "name": name,
                "provider": provider,
                "provider_key_id": provider_key_id,
                "mesh_scope": mesh_scope,
                "members": members,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_network_member import SandboxNetworkMember  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SandboxNetworkObject(d.pop("object"))

        id = d.pop("id")

        project_id = d.pop("project_id")

        name = d.pop("name")

        provider = d.pop("provider")

        provider_key_id = d.pop("provider_key_id")

        mesh_scope = SandboxNetworkMeshScope(d.pop("mesh_scope"))

        members = []
        _members = d.pop("members")
        for members_item_data in _members:
            members_item = SandboxNetworkMember.from_dict(members_item_data)

            members.append(members_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        sandbox_network = cls(
            object_=object_,
            id=id,
            project_id=project_id,
            name=name,
            provider=provider,
            provider_key_id=provider_key_id,
            mesh_scope=mesh_scope,
            members=members,
            created_at=created_at,
        )

        sandbox_network.additional_properties = d
        return sandbox_network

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
