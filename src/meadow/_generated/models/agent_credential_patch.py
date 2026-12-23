from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentCredentialPatch")


@_attrs_define
class AgentCredentialPatch:
    """Rename a stored user-level coding agent sign-in in place. Unknown fields return 400.

    Attributes:
        name (str): The new sign-in name (1 to 64 of a-z, 0-9, `_` and `-`).
        expected_updated_at (datetime.datetime | Unset): When set, rename the sign-in only if its `updated_at` timestamp
            matches
            this value. Returns 409 `conflict` if the sign-in changed concurrently.
    """

    name: str
    expected_updated_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        expected_updated_at: str | Unset = UNSET
        if not isinstance(self.expected_updated_at, Unset):
            expected_updated_at = self.expected_updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if expected_updated_at is not UNSET:
            field_dict["expected_updated_at"] = expected_updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        _expected_updated_at = d.pop("expected_updated_at", UNSET)
        expected_updated_at: datetime.datetime | Unset
        if isinstance(_expected_updated_at, Unset):
            expected_updated_at = UNSET
        else:
            expected_updated_at = datetime.datetime.fromisoformat(_expected_updated_at)

        agent_credential_patch = cls(
            name=name,
            expected_updated_at=expected_updated_at,
        )

        return agent_credential_patch
