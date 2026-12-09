from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_secret_kind import MachineSecretKind
from ..models.machine_secret_object import MachineSecretObject

T = TypeVar("T", bound="MachineSecret")


@_attrs_define
class MachineSecret:
    """One of a project's machine secrets, without its value.

    Attributes:
        object_ (MachineSecretObject): Always `machine_secret`.
        name (str): The secret's name, as a create names it in `machine_secrets`.
        project_id (str): The project the secret belongs to.
        kind (MachineSecretKind): `env` sets an environment variable; `file` writes a mode 0600 file under `$HOME`.
        target (str): The variable name, or the file path relative to `$HOME`.
        keys_may_use (bool): Whether an API key with the `machines` and `machine_secrets` scopes may name the secret.
        version (int): 1 at the first store, and 1 more at every replace.
        created_at (datetime.datetime): When a secret with this name was first stored in the project.
        updated_at (datetime.datetime): When the secret was last stored or replaced.
    """

    object_: MachineSecretObject
    name: str
    project_id: str
    kind: MachineSecretKind
    target: str
    keys_may_use: bool
    version: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        name = self.name

        project_id = self.project_id

        kind = self.kind.value

        target = self.target

        keys_may_use = self.keys_may_use

        version = self.version

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "name": name,
                "project_id": project_id,
                "kind": kind,
                "target": target,
                "keys_may_use": keys_may_use,
                "version": version,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MachineSecretObject(d.pop("object"))

        name = d.pop("name")

        project_id = d.pop("project_id")

        kind = MachineSecretKind(d.pop("kind"))

        target = d.pop("target")

        keys_may_use = d.pop("keys_may_use")

        version = d.pop("version")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        machine_secret = cls(
            object_=object_,
            name=name,
            project_id=project_id,
            kind=kind,
            target=target,
            keys_may_use=keys_may_use,
            version=version,
            created_at=created_at,
            updated_at=updated_at,
        )

        machine_secret.additional_properties = d
        return machine_secret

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
