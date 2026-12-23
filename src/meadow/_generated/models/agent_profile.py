from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_profile_harnesses import AgentProfileHarnesses


T = TypeVar("T", bound="AgentProfile")


@_attrs_define
class AgentProfile:
    """One of your personal multi-harness agent profiles.

    Attributes:
        id (str): Immutable agent profile id (`apf_...`).
        name (str): Profile name (1 to 64 of a-z, 0-9, `_` and `-`).
        is_default (bool): True for your starred default profile (at most one per account).
        harnesses (AgentProfileHarnesses): Map of harness slug (`claude-code`, `codex`, `antigravity`, `opencode`) to
            its configuration.
        created_by_user_id (str): The person who owns this profile.
        created_at (datetime.datetime): When this profile was created.
        updated_at (datetime.datetime): When this profile was last updated.
    """

    id: str
    name: str
    is_default: bool
    harnesses: AgentProfileHarnesses
    created_by_user_id: str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        is_default = self.is_default

        harnesses = self.harnesses.to_dict()

        created_by_user_id = self.created_by_user_id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "is_default": is_default,
                "harnesses": harnesses,
                "created_by_user_id": created_by_user_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_profile_harnesses import AgentProfileHarnesses  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        is_default = d.pop("is_default")

        harnesses = AgentProfileHarnesses.from_dict(d.pop("harnesses"))

        created_by_user_id = d.pop("created_by_user_id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        agent_profile = cls(
            id=id,
            name=name,
            is_default=is_default,
            harnesses=harnesses,
            created_by_user_id=created_by_user_id,
            created_at=created_at,
            updated_at=updated_at,
        )

        agent_profile.additional_properties = d
        return agent_profile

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
