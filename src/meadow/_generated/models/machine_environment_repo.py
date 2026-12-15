from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_environment_repo_object import MachineEnvironmentRepoObject
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineEnvironmentRepo")


@_attrs_define
class MachineEnvironmentRepo:
    """A GitHub repository linked to a machine environment preset.

    Attributes:
        object_ (MachineEnvironmentRepoObject): Always `machine_environment_repo`.
        id (str): The repository link id.
        environment_id (str): The environment id this repository belongs to.
        repo_full_name (str): GitHub repository in `owner/repo` format.
        base_branch (str): Branch cloned on machine start. Defaults to `main`.
        created_at (datetime.datetime): When the repository was linked.
        setup_script (None | str | Unset): Optional shell script run after cloning when allowed by `effective`.
        warning (str | Unset): Set when the environment is `safe_for_third_parties` and this repo will not reach
            machines.
    """

    object_: MachineEnvironmentRepoObject
    id: str
    environment_id: str
    repo_full_name: str
    base_branch: str
    created_at: datetime.datetime
    setup_script: None | str | Unset = UNSET
    warning: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        environment_id = self.environment_id

        repo_full_name = self.repo_full_name

        base_branch = self.base_branch

        created_at = self.created_at.isoformat()

        setup_script: None | str | Unset
        if isinstance(self.setup_script, Unset):
            setup_script = UNSET
        else:
            setup_script = self.setup_script

        warning = self.warning

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "environment_id": environment_id,
                "repo_full_name": repo_full_name,
                "base_branch": base_branch,
                "created_at": created_at,
            }
        )
        if setup_script is not UNSET:
            field_dict["setup_script"] = setup_script
        if warning is not UNSET:
            field_dict["warning"] = warning

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MachineEnvironmentRepoObject(d.pop("object"))

        id = d.pop("id")

        environment_id = d.pop("environment_id")

        repo_full_name = d.pop("repo_full_name")

        base_branch = d.pop("base_branch")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_setup_script(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        setup_script = _parse_setup_script(d.pop("setup_script", UNSET))

        warning = d.pop("warning", UNSET)

        machine_environment_repo = cls(
            object_=object_,
            id=id,
            environment_id=environment_id,
            repo_full_name=repo_full_name,
            base_branch=base_branch,
            created_at=created_at,
            setup_script=setup_script,
            warning=warning,
        )

        machine_environment_repo.additional_properties = d
        return machine_environment_repo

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
