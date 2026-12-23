from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_profile_patch_harnesses import AgentProfilePatchHarnesses


T = TypeVar("T", bound="AgentProfilePatch")


@_attrs_define
class AgentProfilePatch:
    """Update a personal agent harness profile. Unknown fields return 400.

    Attributes:
        name (str | Unset): New profile name (1 to 64 of a-z, 0-9, `_` and `-`).
        is_default (bool | Unset): Set or clear whether this profile is your starred default.
        harnesses (AgentProfilePatchHarnesses | Unset): Replacement map of harness slug to configuration.
        expected_updated_at (datetime.datetime | Unset): When set, update only if `updated_at` matches this timestamp.
            Returns 409 `conflict` otherwise.
    """

    name: str | Unset = UNSET
    is_default: bool | Unset = UNSET
    harnesses: AgentProfilePatchHarnesses | Unset = UNSET
    expected_updated_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        is_default = self.is_default

        harnesses: dict[str, Any] | Unset = UNSET
        if not isinstance(self.harnesses, Unset):
            harnesses = self.harnesses.to_dict()

        expected_updated_at: str | Unset = UNSET
        if not isinstance(self.expected_updated_at, Unset):
            expected_updated_at = self.expected_updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if is_default is not UNSET:
            field_dict["is_default"] = is_default
        if harnesses is not UNSET:
            field_dict["harnesses"] = harnesses
        if expected_updated_at is not UNSET:
            field_dict["expected_updated_at"] = expected_updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_profile_patch_harnesses import AgentProfilePatchHarnesses  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        is_default = d.pop("is_default", UNSET)

        _harnesses = d.pop("harnesses", UNSET)
        harnesses: AgentProfilePatchHarnesses | Unset
        if isinstance(_harnesses, Unset):
            harnesses = UNSET
        else:
            harnesses = AgentProfilePatchHarnesses.from_dict(_harnesses)

        _expected_updated_at = d.pop("expected_updated_at", UNSET)
        expected_updated_at: datetime.datetime | Unset
        if isinstance(_expected_updated_at, Unset):
            expected_updated_at = UNSET
        else:
            expected_updated_at = datetime.datetime.fromisoformat(_expected_updated_at)

        agent_profile_patch = cls(
            name=name,
            is_default=is_default,
            harnesses=harnesses,
            expected_updated_at=expected_updated_at,
        )

        return agent_profile_patch
