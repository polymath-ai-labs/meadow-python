from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineEnvironmentRepoCreate")


@_attrs_define
class MachineEnvironmentRepoCreate:
    """Request body for linking a GitHub repository to a machine environment.

    Attributes:
        repo_full_name (str): GitHub repository in `owner/repo` format.
        base_branch (str | Unset): Branch to clone. Defaults to `main`. Default: 'main'.
        setup_script (str | Unset): Optional shell script run after cloning when allowed by `effective`.
    """

    repo_full_name: str
    base_branch: str | Unset = "main"
    setup_script: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        repo_full_name = self.repo_full_name

        base_branch = self.base_branch

        setup_script = self.setup_script

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "repo_full_name": repo_full_name,
            }
        )
        if base_branch is not UNSET:
            field_dict["base_branch"] = base_branch
        if setup_script is not UNSET:
            field_dict["setup_script"] = setup_script

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        repo_full_name = d.pop("repo_full_name")

        base_branch = d.pop("base_branch", UNSET)

        setup_script = d.pop("setup_script", UNSET)

        machine_environment_repo_create = cls(
            repo_full_name=repo_full_name,
            base_branch=base_branch,
            setup_script=setup_script,
        )

        return machine_environment_repo_create
