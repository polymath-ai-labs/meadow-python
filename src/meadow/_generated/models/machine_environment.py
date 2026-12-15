from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_environment_object import MachineEnvironmentObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_environment_effective import MachineEnvironmentEffective
    from ..models.machine_environment_repo import MachineEnvironmentRepo


T = TypeVar("T", bound="MachineEnvironment")


@_attrs_define
class MachineEnvironment:
    """A reusable project machine environment preset.

    Attributes:
        object_ (MachineEnvironmentObject): Always `machine_environment`.
        id (str): The environment id.
        project_id (str): The project the environment belongs to.
        name (str): The unique environment name within the project.
        safe_for_third_parties (bool): When true, withholds all owner env vars, secret files, GitHub access, agent sign-
            ins, and repo setup scripts regardless of other toggles.
        github_repos_enabled (bool): Whether linked GitHub repositories and setup scripts are enabled when
            `safe_for_third_parties` is false.
        auto_extend_on_prompt (bool): Whether active prompt turns automatically extend finite machine TTL within spend
            and TTL caps.
        effective (MachineEnvironmentEffective): What machines in this environment actually receive. When
            `safe_for_third_parties` is true, every field is false regardless of
            individual toggles.
        repos (list[MachineEnvironmentRepo]): GitHub repositories linked to this environment.
        created_at (datetime.datetime): When the environment was created.
        updated_at (datetime.datetime): When the environment was last updated.
        default_ttl_seconds (int | None | Unset): Default machine lifetime in seconds for machines created with this
            environment.
        max_auto_extend_seconds (int | None | Unset): Maximum total lifetime in seconds that automatic prompt-turn
            extension may reach.
        warning (str | Unset): Present when `safe_for_third_parties` is true and configured toggles or repos are
            withheld from machines.
    """

    object_: MachineEnvironmentObject
    id: str
    project_id: str
    name: str
    safe_for_third_parties: bool
    github_repos_enabled: bool
    auto_extend_on_prompt: bool
    effective: MachineEnvironmentEffective
    repos: list[MachineEnvironmentRepo]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    default_ttl_seconds: int | None | Unset = UNSET
    max_auto_extend_seconds: int | None | Unset = UNSET
    warning: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        project_id = self.project_id

        name = self.name

        safe_for_third_parties = self.safe_for_third_parties

        github_repos_enabled = self.github_repos_enabled

        auto_extend_on_prompt = self.auto_extend_on_prompt

        effective = self.effective.to_dict()

        repos = []
        for repos_item_data in self.repos:
            repos_item = repos_item_data.to_dict()
            repos.append(repos_item)

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        default_ttl_seconds: int | None | Unset
        if isinstance(self.default_ttl_seconds, Unset):
            default_ttl_seconds = UNSET
        else:
            default_ttl_seconds = self.default_ttl_seconds

        max_auto_extend_seconds: int | None | Unset
        if isinstance(self.max_auto_extend_seconds, Unset):
            max_auto_extend_seconds = UNSET
        else:
            max_auto_extend_seconds = self.max_auto_extend_seconds

        warning = self.warning

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "project_id": project_id,
                "name": name,
                "safe_for_third_parties": safe_for_third_parties,
                "github_repos_enabled": github_repos_enabled,
                "auto_extend_on_prompt": auto_extend_on_prompt,
                "effective": effective,
                "repos": repos,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if default_ttl_seconds is not UNSET:
            field_dict["default_ttl_seconds"] = default_ttl_seconds
        if max_auto_extend_seconds is not UNSET:
            field_dict["max_auto_extend_seconds"] = max_auto_extend_seconds
        if warning is not UNSET:
            field_dict["warning"] = warning

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_environment_effective import MachineEnvironmentEffective  # noqa: PLC0415
        from ..models.machine_environment_repo import MachineEnvironmentRepo  # noqa: PLC0415

        d = dict(src_dict)
        object_ = MachineEnvironmentObject(d.pop("object"))

        id = d.pop("id")

        project_id = d.pop("project_id")

        name = d.pop("name")

        safe_for_third_parties = d.pop("safe_for_third_parties")

        github_repos_enabled = d.pop("github_repos_enabled")

        auto_extend_on_prompt = d.pop("auto_extend_on_prompt")

        effective = MachineEnvironmentEffective.from_dict(d.pop("effective"))

        repos = []
        _repos = d.pop("repos")
        for repos_item_data in _repos:
            repos_item = MachineEnvironmentRepo.from_dict(repos_item_data)

            repos.append(repos_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_default_ttl_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_ttl_seconds = _parse_default_ttl_seconds(d.pop("default_ttl_seconds", UNSET))

        def _parse_max_auto_extend_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_auto_extend_seconds = _parse_max_auto_extend_seconds(d.pop("max_auto_extend_seconds", UNSET))

        warning = d.pop("warning", UNSET)

        machine_environment = cls(
            object_=object_,
            id=id,
            project_id=project_id,
            name=name,
            safe_for_third_parties=safe_for_third_parties,
            github_repos_enabled=github_repos_enabled,
            auto_extend_on_prompt=auto_extend_on_prompt,
            effective=effective,
            repos=repos,
            created_at=created_at,
            updated_at=updated_at,
            default_ttl_seconds=default_ttl_seconds,
            max_auto_extend_seconds=max_auto_extend_seconds,
            warning=warning,
        )

        machine_environment.additional_properties = d
        return machine_environment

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
