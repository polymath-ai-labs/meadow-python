from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.star_sling_resolve_input_kind import StarSlingResolveInputKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="StarSlingResolveInput")


@_attrs_define
class StarSlingResolveInput:
    """
    Attributes:
        kind (StarSlingResolveInputKind): Polymorphic identifier kind.
        github_run_id (str | Unset):
        github_job_id (str | Unset):
        github_id (str | Unset):
        github_runner_id (str | Unset):
        attempt (int | Unset):
    """

    kind: StarSlingResolveInputKind
    github_run_id: str | Unset = UNSET
    github_job_id: str | Unset = UNSET
    github_id: str | Unset = UNSET
    github_runner_id: str | Unset = UNSET
    attempt: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        github_run_id = self.github_run_id

        github_job_id = self.github_job_id

        github_id = self.github_id

        github_runner_id = self.github_runner_id

        attempt = self.attempt

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
            }
        )
        if github_run_id is not UNSET:
            field_dict["github_run_id"] = github_run_id
        if github_job_id is not UNSET:
            field_dict["github_job_id"] = github_job_id
        if github_id is not UNSET:
            field_dict["github_id"] = github_id
        if github_runner_id is not UNSET:
            field_dict["github_runner_id"] = github_runner_id
        if attempt is not UNSET:
            field_dict["attempt"] = attempt

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = StarSlingResolveInputKind(d.pop("kind"))

        github_run_id = d.pop("github_run_id", UNSET)

        github_job_id = d.pop("github_job_id", UNSET)

        github_id = d.pop("github_id", UNSET)

        github_runner_id = d.pop("github_runner_id", UNSET)

        attempt = d.pop("attempt", UNSET)

        star_sling_resolve_input = cls(
            kind=kind,
            github_run_id=github_run_id,
            github_job_id=github_job_id,
            github_id=github_id,
            github_runner_id=github_runner_id,
            attempt=attempt,
        )

        star_sling_resolve_input.additional_properties = d
        return star_sling_resolve_input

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
