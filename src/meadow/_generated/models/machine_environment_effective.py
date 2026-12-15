from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MachineEnvironmentEffective")


@_attrs_define
class MachineEnvironmentEffective:
    """What machines in this environment actually receive. When
    `safe_for_third_parties` is true, every field is false regardless of
    individual toggles.

        Attributes:
            owner_env_vars (bool): Whether owner environment variables are passed into machines.
            secret_files (bool): Whether owner secret files are written into machines.
            github_access (bool): Whether owner GitHub credentials are granted to machines.
            github_repos (bool): Whether linked GitHub repositories are cloned into machines.
            agent_sign_ins (bool): Whether owner coding agent sign-ins may be attached to machines.
            repo_setup_scripts (bool): Whether linked repository setup scripts run on machine start.
    """

    owner_env_vars: bool
    secret_files: bool
    github_access: bool
    github_repos: bool
    agent_sign_ins: bool
    repo_setup_scripts: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        owner_env_vars = self.owner_env_vars

        secret_files = self.secret_files

        github_access = self.github_access

        github_repos = self.github_repos

        agent_sign_ins = self.agent_sign_ins

        repo_setup_scripts = self.repo_setup_scripts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "owner_env_vars": owner_env_vars,
                "secret_files": secret_files,
                "github_access": github_access,
                "github_repos": github_repos,
                "agent_sign_ins": agent_sign_ins,
                "repo_setup_scripts": repo_setup_scripts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        owner_env_vars = d.pop("owner_env_vars")

        secret_files = d.pop("secret_files")

        github_access = d.pop("github_access")

        github_repos = d.pop("github_repos")

        agent_sign_ins = d.pop("agent_sign_ins")

        repo_setup_scripts = d.pop("repo_setup_scripts")

        machine_environment_effective = cls(
            owner_env_vars=owner_env_vars,
            secret_files=secret_files,
            github_access=github_access,
            github_repos=github_repos,
            agent_sign_ins=agent_sign_ins,
            repo_setup_scripts=repo_setup_scripts,
        )

        machine_environment_effective.additional_properties = d
        return machine_environment_effective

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
