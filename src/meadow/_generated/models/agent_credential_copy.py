from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.agent_credential_copy_sign_ins_item import AgentCredentialCopySignInsItem


T = TypeVar("T", bound="AgentCredentialCopy")


@_attrs_define
class AgentCredentialCopy:
    """
    Attributes:
        sign_ins (list[AgentCredentialCopySignInsItem]): Your eligible sign-ins with free destination slots.
        skipped (int): Occupied names or slots.
        capacity_exceeded (bool): The project cannot fit the whole set.
        revision (str): The reviewed revision.
        copied (int): Sign-ins written by this request.
    """

    sign_ins: list[AgentCredentialCopySignInsItem]
    skipped: int
    capacity_exceeded: bool
    revision: str
    copied: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        sign_ins = []
        for sign_ins_item_data in self.sign_ins:
            sign_ins_item = sign_ins_item_data.to_dict()
            sign_ins.append(sign_ins_item)

        skipped = self.skipped

        capacity_exceeded = self.capacity_exceeded

        revision = self.revision

        copied = self.copied

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sign_ins": sign_ins,
                "skipped": skipped,
                "capacity_exceeded": capacity_exceeded,
                "revision": revision,
                "copied": copied,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_credential_copy_sign_ins_item import AgentCredentialCopySignInsItem  # noqa: PLC0415

        d = dict(src_dict)
        sign_ins = []
        _sign_ins = d.pop("sign_ins")
        for sign_ins_item_data in _sign_ins:
            sign_ins_item = AgentCredentialCopySignInsItem.from_dict(sign_ins_item_data)

            sign_ins.append(sign_ins_item)

        skipped = d.pop("skipped")

        capacity_exceeded = d.pop("capacity_exceeded")

        revision = d.pop("revision")

        copied = d.pop("copied")

        agent_credential_copy = cls(
            sign_ins=sign_ins,
            skipped=skipped,
            capacity_exceeded=capacity_exceeded,
            revision=revision,
            copied=copied,
        )

        agent_credential_copy.additional_properties = d
        return agent_credential_copy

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
