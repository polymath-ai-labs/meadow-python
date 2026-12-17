from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.role import Role
from ..models.self_serve_workspace_object import SelfServeWorkspaceObject

T = TypeVar("T", bound="SelfServeWorkspace")


@_attrs_define
class SelfServeWorkspace:
    """
    Attributes:
        object_ (SelfServeWorkspaceObject):
        created (bool): True when this request created the workspace; false when an existing membership was returned
            idempotently.
        account_id (str): The account id (`acc_...`).
        account_name (str): The account display name.
        project_id (str): The first visible project ID. Empty if none is visible.
        project_name (str): The first visible project name. Empty if none is visible.
        role (Role): A person's role in the account. `owner`: everything, and people. `admin`:
            everything except people. `member`: changing keys without the `admin` scope that
            they minted, stopping machines, deleting images, and every read, every key
            included. `viewer` (shown as
            Read-only): every read. The dashboard labels `viewer` "Read-only".
    """

    object_: SelfServeWorkspaceObject
    created: bool
    account_id: str
    account_name: str
    project_id: str
    project_name: str
    role: Role
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        created = self.created

        account_id = self.account_id

        account_name = self.account_name

        project_id = self.project_id

        project_name = self.project_name

        role = self.role.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "created": created,
                "account_id": account_id,
                "account_name": account_name,
                "project_id": project_id,
                "project_name": project_name,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = SelfServeWorkspaceObject(d.pop("object"))

        created = d.pop("created")

        account_id = d.pop("account_id")

        account_name = d.pop("account_name")

        project_id = d.pop("project_id")

        project_name = d.pop("project_name")

        role = Role(d.pop("role"))

        self_serve_workspace = cls(
            object_=object_,
            created=created,
            account_id=account_id,
            account_name=account_name,
            project_id=project_id,
            project_name=project_name,
            role=role,
        )

        self_serve_workspace.additional_properties = d
        return self_serve_workspace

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
