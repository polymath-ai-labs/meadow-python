from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentCredentialPut")


@_attrs_define
class AgentCredentialPut:
    """Unknown fields return 400.

    Attributes:
        credential (str): The sign-in, as text. For `codex`, the whole content of the `auth.json` file
            that `codex login` wrote after Sign in with ChatGPT. For `claude-code`, the
            token `claude setup-token` printed (`sk-ant-oat...`). For `antigravity`, the
            whole content of the `antigravity-oauth-token` file `agy` wrote under
            `AGY_CLI_FORCE_FILE_TOKEN_STORAGE=1`. Never returned.
        create_only (bool | Unset): When true, return 409 `conflict` if a sign-in already exists for this agent
            and name instead of replacing it. Cannot be combined with `expected_updated_at`.
        expected_updated_at (datetime.datetime | Unset): When set, replace the existing sign-in only if its `updated_at`
            timestamp
            matches this value. Returns 409 `conflict` if the sign-in is missing or
            changed concurrently. Cannot be combined with `create_only`.
    """

    credential: str = _attrs_field(repr=False)
    create_only: bool | Unset = UNSET
    expected_updated_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        credential = self.credential

        create_only = self.create_only

        expected_updated_at: str | Unset = UNSET
        if not isinstance(self.expected_updated_at, Unset):
            expected_updated_at = self.expected_updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "credential": credential,
            }
        )
        if create_only is not UNSET:
            field_dict["create_only"] = create_only
        if expected_updated_at is not UNSET:
            field_dict["expected_updated_at"] = expected_updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        credential = d.pop("credential")

        create_only = d.pop("create_only", UNSET)

        _expected_updated_at = d.pop("expected_updated_at", UNSET)
        expected_updated_at: datetime.datetime | Unset
        if isinstance(_expected_updated_at, Unset):
            expected_updated_at = UNSET
        else:
            expected_updated_at = datetime.datetime.fromisoformat(_expected_updated_at)

        agent_credential_put = cls(
            credential=credential,
            create_only=create_only,
            expected_updated_at=expected_updated_at,
        )

        return agent_credential_put
