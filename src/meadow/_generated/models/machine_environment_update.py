from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineEnvironmentUpdate")


@_attrs_define
class MachineEnvironmentUpdate:
    """Request body for updating a project machine environment preset.

    Attributes:
        safe_for_third_parties (bool | Unset): Toggle third-party isolation on or off.
        github_repos_enabled (bool | Unset): Toggle linked GitHub repositories and setup scripts.
        default_ttl_seconds (int | None | Unset): Default finite TTL in seconds, or null to clear.
        auto_extend_on_prompt (bool | Unset): Toggle active-prompt TTL auto-extension.
        max_auto_extend_seconds (int | None | Unset): Upper cap in seconds for active-prompt auto-extension, or null to
            clear.
    """

    safe_for_third_parties: bool | Unset = UNSET
    github_repos_enabled: bool | Unset = UNSET
    default_ttl_seconds: int | None | Unset = UNSET
    auto_extend_on_prompt: bool | Unset = UNSET
    max_auto_extend_seconds: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        safe_for_third_parties = self.safe_for_third_parties

        github_repos_enabled = self.github_repos_enabled

        default_ttl_seconds: int | None | Unset
        if isinstance(self.default_ttl_seconds, Unset):
            default_ttl_seconds = UNSET
        else:
            default_ttl_seconds = self.default_ttl_seconds

        auto_extend_on_prompt = self.auto_extend_on_prompt

        max_auto_extend_seconds: int | None | Unset
        if isinstance(self.max_auto_extend_seconds, Unset):
            max_auto_extend_seconds = UNSET
        else:
            max_auto_extend_seconds = self.max_auto_extend_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update({})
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
        safe_for_third_parties = d.pop("safe_for_third_parties", UNSET)

        github_repos_enabled = d.pop("github_repos_enabled", UNSET)

        def _parse_default_ttl_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_ttl_seconds = _parse_default_ttl_seconds(d.pop("default_ttl_seconds", UNSET))

        auto_extend_on_prompt = d.pop("auto_extend_on_prompt", UNSET)

        def _parse_max_auto_extend_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_auto_extend_seconds = _parse_max_auto_extend_seconds(d.pop("max_auto_extend_seconds", UNSET))

        machine_environment_update = cls(
            safe_for_third_parties=safe_for_third_parties,
            github_repos_enabled=github_repos_enabled,
            default_ttl_seconds=default_ttl_seconds,
            auto_extend_on_prompt=auto_extend_on_prompt,
            max_auto_extend_seconds=max_auto_extend_seconds,
        )

        return machine_environment_update
