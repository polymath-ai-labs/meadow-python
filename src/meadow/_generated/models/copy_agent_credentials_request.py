from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CopyAgentCredentialsRequest")


@_attrs_define
class CopyAgentCredentialsRequest:
    """
    Attributes:
        source_project_id (str): Another accessible project in this account.
        preview (bool): Set true to review the set without writing.
        agent (str | Unset): Limit the copy to one agent.
        revision (str | Unset): Opaque preview revision required on commit.
    """

    source_project_id: str
    preview: bool
    agent: str | Unset = UNSET
    revision: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        source_project_id = self.source_project_id

        preview = self.preview

        agent = self.agent

        revision = self.revision

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "source_project_id": source_project_id,
                "preview": preview,
            }
        )
        if agent is not UNSET:
            field_dict["agent"] = agent
        if revision is not UNSET:
            field_dict["revision"] = revision

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source_project_id = d.pop("source_project_id")

        preview = d.pop("preview")

        agent = d.pop("agent", UNSET)

        revision = d.pop("revision", UNSET)

        copy_agent_credentials_request = cls(
            source_project_id=source_project_id,
            preview=preview,
            agent=agent,
            revision=revision,
        )

        return copy_agent_credentials_request
