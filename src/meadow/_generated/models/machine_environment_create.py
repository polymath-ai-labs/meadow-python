from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineEnvironmentCreate")


@_attrs_define
class MachineEnvironmentCreate:
    """Request body for creating a project machine environment preset.

    Attributes:
        name (str): Environment name, unique within the project.
        safe_for_third_parties (bool | Unset): Withhold all owner credentials, env vars, repos, and scripts from
            machines in this environment. Default: False.
        github_repos_enabled (bool | Unset): Enable linked GitHub repos and setup scripts when `safe_for_third_parties`
            is false. Default: True.
        default_ttl_seconds (int | Unset): Default finite TTL in seconds for machines created with this environment.
        auto_extend_on_prompt (bool | Unset): Automatically extend finite TTL while a prompt turn is active. Default:
            True.
        max_auto_extend_seconds (int | Unset): Upper cap in seconds for active-prompt TTL auto-extension.
    """

    name: str
    safe_for_third_parties: bool | Unset = False
    github_repos_enabled: bool | Unset = True
    default_ttl_seconds: int | Unset = UNSET
    auto_extend_on_prompt: bool | Unset = True
    max_auto_extend_seconds: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        safe_for_third_parties = self.safe_for_third_parties

        github_repos_enabled = self.github_repos_enabled

        default_ttl_seconds = self.default_ttl_seconds

        auto_extend_on_prompt = self.auto_extend_on_prompt

        max_auto_extend_seconds = self.max_auto_extend_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if safe_for_third_parties is not UNSET:
            field_dict["safe_for_third_parties"] = safe_for_third_parties
        if github_repos_enabled is not UNSET:
            field_dict["github_repos_enabled"] = github_repos_enabled
        if default_ttl_seconds is not UNSET:
            field_dict["default_ttl_seconds"] = default_ttl_seconds
        if auto_extend_on_prompt is not UNSET:
            field_dict["auto_extend_on_prompt"] = auto_extend_on_prompt
        if max_auto_extend_seconds is not UNSET:
            field_dict["max_auto_extend_seconds"] = max_auto_extend_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        safe_for_third_parties = d.pop("safe_for_third_parties", UNSET)

        github_repos_enabled = d.pop("github_repos_enabled", UNSET)

        default_ttl_seconds = d.pop("default_ttl_seconds", UNSET)

        auto_extend_on_prompt = d.pop("auto_extend_on_prompt", UNSET)

        max_auto_extend_seconds = d.pop("max_auto_extend_seconds", UNSET)

        machine_environment_create = cls(
            name=name,
            safe_for_third_parties=safe_for_third_parties,
            github_repos_enabled=github_repos_enabled,
            default_ttl_seconds=default_ttl_seconds,
            auto_extend_on_prompt=auto_extend_on_prompt,
            max_auto_extend_seconds=max_auto_extend_seconds,
        )

        return machine_environment_create
