from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.audit_log_object import AuditLogObject

if TYPE_CHECKING:
    from ..models.audit_log_actor import AuditLogActor
    from ..models.audit_log_details import AuditLogDetails


T = TypeVar("T", bound="AuditLog")


@_attrs_define
class AuditLog:
    """One change to the account. The shape follows OpenAI's audit log object, with Stripe's link from a change to its
    request.

        Attributes:
            id (str): The entry id (`aud_...`).
            object_ (AuditLogObject): Always `audit_log`.
            type_ (str): What happened. A new type can be added at any time.

                | `type` | Change |
                | --- | --- |
                | `api_key.created` | A key was minted. |
                | `api_key.updated` | A key's name, limits, `limit_action` or `disabled` changed. |
                | `api_key.deleted` | A key was revoked, with every key minted from it. When a person's removal, lower role or
                lost project access revoked it, or its project was deleted, `details` holds `reason` (`member.removed`,
                `member.updated`, `access.revoked`, `project_member.removed`, `project.updated` or `project.deleted`) and the
                `user_id` of the person who minted it. |
                | `api_key.rotated` | A key's secret was replaced. `details` holds `grace_period_seconds` when the request sent
                it. Never a secret. |
                | `project.created` | A project was created. |
                | `project.updated` | A project's name, routing, webhook address or `restricted` changed, or its webhook secret
                was rotated. |
                | `project_member.added` | A person was added to a project. `resource_id` is their user id. |
                | `project_member.removed` | A person was removed from a project. `resource_id` is their user id. |
                | `project.deleted` | A project was deleted. |
                | `provider_key.updated` | A vendor credential was stored or replaced. |
                | `provider_key.deleted` | A vendor credential was deleted. |
                | `provider_key.verified` | A stored vendor credential was checked again and the vendor accepted it. |
                | `budget.updated` | A budget was set or replaced. |
                | `budget.deleted` | A budget was removed. |
                | `invite.created` | An owner invited an address. `details` holds `role`. |
                | `invite.revoked` | An owner revoked an open invite. |
                | `member.updated` | A person's role changed. `details` holds the new `role` and the `previous_role`. |
                | `member.removed` | A person was removed, or left. |
                | `access.approved` | Meadow's operators approved beta access for the account's first owner: the account was
                created, or its expired owner invite was renewed. `actor.type` is `system`. `details` holds `email`,
                `invite_id`, `invite_expires_at` and `renewed`. |
                | `access.revoked` | Meadow's operators revoked a person's beta access: their open invite to this account was
                revoked, their membership removed, or both. `actor.type` is `system`. `details` holds `email`, `invite_revoked`
                and `membership_removed`. |
                | `member.joined` | A person accepted an invite. The resource is the invite id, the actor is the person's
                session, and `details` holds `role`. |
                | `sandbox.stopped_at_limit` | Meadow deleted a running sandbox because a key with `limit_action`
                `stop_sandboxes` spent its `limit`. |
            effective_at (datetime.datetime): When the change was made.
            actor (AuditLogActor): Who made the change.
            project_id (None | str): The project the change is about. Null for a change to the account, such as a provider
                key or the account budget.
            resource_id (None | str): The id of what changed: a key id, a project id, a provider name, a budget id or a
                sandbox id.
            request_id (None | str): The `x-request-id` of the request that made the change. Null when `actor.type` is
                `system`.
            details (AuditLogDetails): What the request set. It never holds a secret or an address.
    """

    id: str
    object_: AuditLogObject
    type_: str
    effective_at: datetime.datetime
    actor: AuditLogActor
    project_id: None | str
    resource_id: None | str
    request_id: None | str
    details: AuditLogDetails
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        object_ = self.object_.value

        type_ = self.type_

        effective_at = self.effective_at.isoformat()

        actor = self.actor.to_dict()

        project_id: None | str
        project_id = self.project_id

        resource_id: None | str
        resource_id = self.resource_id

        request_id: None | str
        request_id = self.request_id

        details = self.details.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "object": object_,
                "type": type_,
                "effective_at": effective_at,
                "actor": actor,
                "project_id": project_id,
                "resource_id": resource_id,
                "request_id": request_id,
                "details": details,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audit_log_actor import AuditLogActor  # noqa: PLC0415
        from ..models.audit_log_details import AuditLogDetails  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        object_ = AuditLogObject(d.pop("object"))

        type_ = d.pop("type")

        effective_at = datetime.datetime.fromisoformat(d.pop("effective_at"))

        actor = AuditLogActor.from_dict(d.pop("actor"))

        def _parse_project_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        project_id = _parse_project_id(d.pop("project_id"))

        def _parse_resource_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        resource_id = _parse_resource_id(d.pop("resource_id"))

        def _parse_request_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        request_id = _parse_request_id(d.pop("request_id"))

        details = AuditLogDetails.from_dict(d.pop("details"))

        audit_log = cls(
            id=id,
            object_=object_,
            type_=type_,
            effective_at=effective_at,
            actor=actor,
            project_id=project_id,
            resource_id=resource_id,
            request_id=request_id,
            details=details,
        )

        audit_log.additional_properties = d
        return audit_log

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
