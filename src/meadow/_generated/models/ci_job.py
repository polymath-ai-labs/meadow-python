from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ci_job_cleanup_state import CIJobCleanupState
from ..models.ci_job_object import CIJobObject
from ..models.ci_job_size import CIJobSize
from ..models.ci_job_status import CIJobStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="CIJob")


@_attrs_define
class CIJob:
    """
    Attributes:
        object_ (CIJobObject):
        id (str):
        installation_id (str):
        project_id (str):
        github_installation_id (int):
        github_repo_id (int):
        repo_full_name (str):
        github_job_id (int):
        github_run_id (int):
        run_attempt (int):
        job_name (str):
        head_branch (str):
        head_sha (str):
        label (str):
        size (CIJobSize):
        status (CIJobStatus):
        conclusion (str):
        provider (str):
        runner_name (str):
        queue_started_at (datetime.datetime):
        cleanup_state (CIJobCleanupState):
        fallback_detail (str):
        cache_hit (str):
        error_detail (str):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        machine_id (None | str | Unset):
        runner_id (int | None | Unset):
        claimed_at (datetime.datetime | None | Unset):
        completed_at (datetime.datetime | None | Unset):
        cost_usd (None | str | Unset):
    """

    object_: CIJobObject
    id: str
    installation_id: str
    project_id: str
    github_installation_id: int
    github_repo_id: int
    repo_full_name: str
    github_job_id: int
    github_run_id: int
    run_attempt: int
    job_name: str
    head_branch: str
    head_sha: str
    label: str
    size: CIJobSize
    status: CIJobStatus
    conclusion: str
    provider: str
    runner_name: str
    queue_started_at: datetime.datetime
    cleanup_state: CIJobCleanupState
    fallback_detail: str
    cache_hit: str
    error_detail: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    machine_id: None | str | Unset = UNSET
    runner_id: int | None | Unset = UNSET
    claimed_at: datetime.datetime | None | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    cost_usd: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        installation_id = self.installation_id

        project_id = self.project_id

        github_installation_id = self.github_installation_id

        github_repo_id = self.github_repo_id

        repo_full_name = self.repo_full_name

        github_job_id = self.github_job_id

        github_run_id = self.github_run_id

        run_attempt = self.run_attempt

        job_name = self.job_name

        head_branch = self.head_branch

        head_sha = self.head_sha

        label = self.label

        size = self.size.value

        status = self.status.value

        conclusion = self.conclusion

        provider = self.provider

        runner_name = self.runner_name

        queue_started_at = self.queue_started_at.isoformat()

        cleanup_state = self.cleanup_state.value

        fallback_detail = self.fallback_detail

        cache_hit = self.cache_hit

        error_detail = self.error_detail

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        machine_id: None | str | Unset
        if isinstance(self.machine_id, Unset):
            machine_id = UNSET
        else:
            machine_id = self.machine_id

        runner_id: int | None | Unset
        if isinstance(self.runner_id, Unset):
            runner_id = UNSET
        else:
            runner_id = self.runner_id

        claimed_at: None | str | Unset
        if isinstance(self.claimed_at, Unset):
            claimed_at = UNSET
        elif isinstance(self.claimed_at, datetime.datetime):
            claimed_at = self.claimed_at.isoformat()
        else:
            claimed_at = self.claimed_at

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        cost_usd: None | str | Unset
        if isinstance(self.cost_usd, Unset):
            cost_usd = UNSET
        else:
            cost_usd = self.cost_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "installation_id": installation_id,
                "project_id": project_id,
                "github_installation_id": github_installation_id,
                "github_repo_id": github_repo_id,
                "repo_full_name": repo_full_name,
                "github_job_id": github_job_id,
                "github_run_id": github_run_id,
                "run_attempt": run_attempt,
                "job_name": job_name,
                "head_branch": head_branch,
                "head_sha": head_sha,
                "label": label,
                "size": size,
                "status": status,
                "conclusion": conclusion,
                "provider": provider,
                "runner_name": runner_name,
                "queue_started_at": queue_started_at,
                "cleanup_state": cleanup_state,
                "fallback_detail": fallback_detail,
                "cache_hit": cache_hit,
                "error_detail": error_detail,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if machine_id is not UNSET:
            field_dict["machine_id"] = machine_id
        if runner_id is not UNSET:
            field_dict["runner_id"] = runner_id
        if claimed_at is not UNSET:
            field_dict["claimed_at"] = claimed_at
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if cost_usd is not UNSET:
            field_dict["cost_usd"] = cost_usd

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = CIJobObject(d.pop("object"))

        id = d.pop("id")

        installation_id = d.pop("installation_id")

        project_id = d.pop("project_id")

        github_installation_id = d.pop("github_installation_id")

        github_repo_id = d.pop("github_repo_id")

        repo_full_name = d.pop("repo_full_name")

        github_job_id = d.pop("github_job_id")

        github_run_id = d.pop("github_run_id")

        run_attempt = d.pop("run_attempt")

        job_name = d.pop("job_name")

        head_branch = d.pop("head_branch")

        head_sha = d.pop("head_sha")

        label = d.pop("label")

        size = CIJobSize(d.pop("size"))

        status = CIJobStatus(d.pop("status"))

        conclusion = d.pop("conclusion")

        provider = d.pop("provider")

        runner_name = d.pop("runner_name")

        queue_started_at = datetime.datetime.fromisoformat(d.pop("queue_started_at"))

        cleanup_state = CIJobCleanupState(d.pop("cleanup_state"))

        fallback_detail = d.pop("fallback_detail")

        cache_hit = d.pop("cache_hit")

        error_detail = d.pop("error_detail")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_machine_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        machine_id = _parse_machine_id(d.pop("machine_id", UNSET))

        def _parse_runner_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        runner_id = _parse_runner_id(d.pop("runner_id", UNSET))

        def _parse_claimed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                claimed_at_type_0 = datetime.datetime.fromisoformat(data)

                return claimed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        claimed_at = _parse_claimed_at(d.pop("claimed_at", UNSET))

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        def _parse_cost_usd(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_usd = _parse_cost_usd(d.pop("cost_usd", UNSET))

        ci_job = cls(
            object_=object_,
            id=id,
            installation_id=installation_id,
            project_id=project_id,
            github_installation_id=github_installation_id,
            github_repo_id=github_repo_id,
            repo_full_name=repo_full_name,
            github_job_id=github_job_id,
            github_run_id=github_run_id,
            run_attempt=run_attempt,
            job_name=job_name,
            head_branch=head_branch,
            head_sha=head_sha,
            label=label,
            size=size,
            status=status,
            conclusion=conclusion,
            provider=provider,
            runner_name=runner_name,
            queue_started_at=queue_started_at,
            cleanup_state=cleanup_state,
            fallback_detail=fallback_detail,
            cache_hit=cache_hit,
            error_detail=error_detail,
            created_at=created_at,
            updated_at=updated_at,
            machine_id=machine_id,
            runner_id=runner_id,
            claimed_at=claimed_at,
            completed_at=completed_at,
            cost_usd=cost_usd,
        )

        ci_job.additional_properties = d
        return ci_job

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
