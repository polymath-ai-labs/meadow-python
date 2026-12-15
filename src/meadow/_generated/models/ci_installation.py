from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ci_installation_isolation_policy import CIInstallationIsolationPolicy
from ..models.ci_installation_object import CIInstallationObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ci_installation_conformance_status import CIInstallationConformanceStatus
    from ..models.ci_provider_policy import CIProviderPolicy


T = TypeVar("T", bound="CIInstallation")


@_attrs_define
class CIInstallation:
    """
    Attributes:
        object_ (CIInstallationObject):
        id (str):
        project_id (str):
        github_installation_id (int):
        github_repo_id (int):
        repo_full_name (str):
        enabled (bool):
        paused (bool):
        provider_policy (CIProviderPolicy):
        isolation_policy (CIInstallationIsolationPolicy):
        concurrency_cap (int):
        max_runtime_seconds (int):
        allow_fork_prs (bool):
        conformance_status (CIInstallationConformanceStatus):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        ci_api_key_id (None | str | Unset):
    """

    object_: CIInstallationObject
    id: str
    project_id: str
    github_installation_id: int
    github_repo_id: int
    repo_full_name: str
    enabled: bool
    paused: bool
    provider_policy: CIProviderPolicy
    isolation_policy: CIInstallationIsolationPolicy
    concurrency_cap: int
    max_runtime_seconds: int
    allow_fork_prs: bool
    conformance_status: CIInstallationConformanceStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    ci_api_key_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        project_id = self.project_id

        github_installation_id = self.github_installation_id

        github_repo_id = self.github_repo_id

        repo_full_name = self.repo_full_name

        enabled = self.enabled

        paused = self.paused

        provider_policy = self.provider_policy.to_dict()

        isolation_policy = self.isolation_policy.value

        concurrency_cap = self.concurrency_cap

        max_runtime_seconds = self.max_runtime_seconds

        allow_fork_prs = self.allow_fork_prs

        conformance_status = self.conformance_status.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        ci_api_key_id: None | str | Unset
        if isinstance(self.ci_api_key_id, Unset):
            ci_api_key_id = UNSET
        else:
            ci_api_key_id = self.ci_api_key_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "project_id": project_id,
                "github_installation_id": github_installation_id,
                "github_repo_id": github_repo_id,
                "repo_full_name": repo_full_name,
                "enabled": enabled,
                "paused": paused,
                "provider_policy": provider_policy,
                "isolation_policy": isolation_policy,
                "concurrency_cap": concurrency_cap,
                "max_runtime_seconds": max_runtime_seconds,
                "allow_fork_prs": allow_fork_prs,
                "conformance_status": conformance_status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if ci_api_key_id is not UNSET:
            field_dict["ci_api_key_id"] = ci_api_key_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ci_installation_conformance_status import CIInstallationConformanceStatus  # noqa: PLC0415
        from ..models.ci_provider_policy import CIProviderPolicy  # noqa: PLC0415

        d = dict(src_dict)
        object_ = CIInstallationObject(d.pop("object"))

        id = d.pop("id")

        project_id = d.pop("project_id")

        github_installation_id = d.pop("github_installation_id")

        github_repo_id = d.pop("github_repo_id")

        repo_full_name = d.pop("repo_full_name")

        enabled = d.pop("enabled")

        paused = d.pop("paused")

        provider_policy = CIProviderPolicy.from_dict(d.pop("provider_policy"))

        isolation_policy = CIInstallationIsolationPolicy(d.pop("isolation_policy"))

        concurrency_cap = d.pop("concurrency_cap")

        max_runtime_seconds = d.pop("max_runtime_seconds")

        allow_fork_prs = d.pop("allow_fork_prs")

        conformance_status = CIInstallationConformanceStatus.from_dict(d.pop("conformance_status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_ci_api_key_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ci_api_key_id = _parse_ci_api_key_id(d.pop("ci_api_key_id", UNSET))

        ci_installation = cls(
            object_=object_,
            id=id,
            project_id=project_id,
            github_installation_id=github_installation_id,
            github_repo_id=github_repo_id,
            repo_full_name=repo_full_name,
            enabled=enabled,
            paused=paused,
            provider_policy=provider_policy,
            isolation_policy=isolation_policy,
            concurrency_cap=concurrency_cap,
            max_runtime_seconds=max_runtime_seconds,
            allow_fork_prs=allow_fork_prs,
            conformance_status=conformance_status,
            created_at=created_at,
            updated_at=updated_at,
            ci_api_key_id=ci_api_key_id,
        )

        ci_installation.additional_properties = d
        return ci_installation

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
