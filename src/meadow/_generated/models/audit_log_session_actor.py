from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.audit_log_session_actor_user import AuditLogSessionActorUser


T = TypeVar("T", bound="AuditLogSessionActor")


@_attrs_define
class AuditLogSessionActor:
    """The signed-in person who made the change. Present only when `type` is `session`.

    Attributes:
        user (AuditLogSessionActorUser):
    """

    user: AuditLogSessionActorUser
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        user = self.user.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user": user,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_log_session_actor_user import AuditLogSessionActorUser  # noqa: PLC0415

        d = dict(src_dict)
        user = AuditLogSessionActorUser.from_dict(d.pop("user"))

        audit_log_session_actor = cls(
            user=user,
        )

        audit_log_session_actor.additional_properties = d
        return audit_log_session_actor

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
