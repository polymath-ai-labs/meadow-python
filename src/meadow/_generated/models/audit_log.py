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
                | `api_key.tool_hold_changed` | A key's `tool_hold` changed, between `strict` and `estimated`, or a key was
                minted with `estimated`. On an update it is written beside `api_key.updated`, in the same transaction, and
                `details.values` holds `tool_hold` and `previous_tool_hold`. On a mint it is written beside `api_key.created`,
                in the same transaction, and `details.values` holds `tool_hold` (`estimated`) and `inherited`: true when the
                request left `tool_hold` out and the key took its parent's value. A mint has no `previous_tool_hold`. A key
                minted `strict` writes none. The resource is the key. `estimated` makes the key's dollar `limit` advisory for
                server tools. |
                | `api_key.deleted` | A key was revoked, with every key minted from it. When a person's removal, lower role or
                lost project access revoked it, or its project or the project of a key above it was deleted, `details` holds
                `reason` (`member.removed`, `member.updated`, `access.revoked`, `project_member.removed`, `project.updated` or
                `project.deleted`) and the `user_id` of the person who minted it. `reason` `key.parent_revoked` marks a key that
                an earlier project delete had left live under a revoked key, revoked by Meadow on 2026-12-01. |
                | `api_key.rotated` | A key's secret was replaced. `details` holds `grace_period_seconds` when the request sent
                it. Never a secret. |
                | `project.created` | A project was created. |
                | `project.updated` | A project's name, routing, webhook address or `restricted` changed, or its webhook secret
                was rotated. |
                | `project_member.added` | A person was added to a project. `resource_id` is their user id. |
                | `project_member.removed` | A person was removed from a project. `resource_id` is their user id. |
                | `project.deleted` | A project was deleted. |
                | `provider_key.created` | A provider key was stored. `resource_id` is `provider:name` and `project_id` its
                project, as for every `provider_key` type. |
                | `provider_key.replaced` | A provider key's credential was replaced. |
                | `provider_key.renamed` | A provider key was renamed. `resource_id` has the new name. |
                | `provider_key.enabled`, `provider_key.disabled` | A provider key was turned on or off. |
                | `provider_key.models_changed` | A provider key's `allowed_models` was set or removed. `details.values` has the
                new list, or null. |
                | `provider_key.reordered` | The order of a provider's keys changed. `resource_id` is the provider for `PUT
                /v1/provider-keys/{provider}/order`, and `provider:name` for a `PATCH` of `position`. |
                | `provider_key.verified` | A stored provider credential was checked again and the provider accepted it. |
                | `provider_key.copied` | A provider key was copied into the project in `project_id`. Written until 2026-12-01,
                when copying keys between projects was removed; older entries keep it. |
                | `provider_key.deleted` | A provider key was deleted. |
                | `provider_key.zdr_attested` | A provider key's zero data retention attestation was made or replaced.
                `details.values` holds `zdr_attestation` and `previous_zdr_attestation`: `basis`, `covers`, `terms_version`,
                `state` and any `program`. |
                | `provider_key.zdr_attestation_removed` | A provider key's attestation was removed, by an owner or, with
                `details.values.reason` `credential_replaced`, by replacing the key's credential. |
                | `provider_key.zdr_contradicted` | A Meadow check read a provider setting that contradicts the key's
                attestation. `actor.type` is `system`, and `details.values.checks` holds each setting and its result. |
                | `provider_key.updated` | A `PATCH` of a provider key that changed nothing, or only its projects. Before
                2026-12-01, every provider key change but a check and a delete, with a null `project_id`. |
                | `provider_template.cleaned_up` | A key with the `admin` scope, or an owner or admin, cleaned up Meadow-named
                templates at a machine provider (`POST /v1/providers/{provider}/templates/cleanup`). `resource_id` is the
                provider, and `details.values` holds the `deleted` template ids, `skipped_count` and the `failed` template ids.
                |
                | `starsling_disk.deleted` | A key with the `admin` scope, or an owner or admin, deleted a StarSling Disk
                (`DELETE /v1/providers/starsling/disks`). `resource_id` is the disk name, and `details.values` holds `org`,
                `repository`, `repository_id` and `platforms`. |
                | `provider_template.tags_assigned` | A key with the `admin` scope, or an owner or admin, assigned tags to a
                provider template build. `resource_id` is the `name:tag` or `name:build_id` Meadow sent to the provider, and
                `details.values` holds `provider`, `build_id` and `tags`. |
                | `provider_template.tags_deleted` | A key with the `admin` scope, or an owner or admin, removed tags from a
                provider template. `resource_id` is the template name Meadow sent to the provider, and `details.values` holds
                `provider` and `tags`. |
                | `agent_credential.created` | A user-level coding agent sign-in was stored. `resource_id` is `agent:name`, such
                as `claude-code:experts`. Never the sign-in. |
                | `agent_credential.replaced` | A user-level coding agent sign-in was replaced. |
                | `agent_credential.renamed` | A user-level coding agent sign-in was renamed with `PATCH /v1/agent-
                credentials/{agent}/{name}`. `details.values` holds `id`, `previous_name` and `name`, never the sign-in. |
                | `agent_credential.deleted` | A user-level coding agent sign-in was deleted. |
                | `agent_credential.verified` | A stored agent sign-in was verified with `POST /v1/agent-
                credentials/{id}/verify`. `details.values` holds `status` and `id`, never the sign-in. |
                | `user_api_key.created` | A personal model provider API key was stored with `PUT /v1/user-api-keys/{provider}`
                or `PUT /v1/user-api-keys/{provider}/{name}`. `resource_id` is `provider:name`, never the secret. |
                | `user_api_key.replaced` | A personal model provider API key was replaced. Never the secret. |
                | `user_api_key.deleted` | A personal model provider API key was deleted (directly or on member removal or
                viewer demotion). |
                | `agent_profile.created` | A personal agent harness profile was created with `POST /v1/agent-profiles`.
                `resource_id` is the profile name. |
                | `agent_profile.updated` | A personal agent harness profile was updated with `PATCH /v1/agent-
                profiles/{profile}`. |
                | `agent_profile.deleted` | A personal agent harness profile was deleted (directly or on member removal or
                viewer demotion). |
                | `budget.updated` | A budget was set or replaced. |
                | `budget.deleted` | A budget was removed. |
                | `invite.created` | An owner invited an address. `details` holds `role`. Invite events use the same SHA-256
                digest as the resource ID. |
                | `invite.revoked` | An owner revoked an open invite. |
                | `invite.resent` | An owner asked Meadow to email an open invite again. |
                | `member.updated` | A person's role changed. `details` holds the new `role` and the `previous_role`. |
                | `member.removed` | A person was removed, or left. |
                | `access.approved` | Meadow's operators approved account access for the account's first owner: the account was
                created, or its expired owner invite was renewed. `actor.type` is `system`. `details` holds `email`, `invite_id`
                (the invite digest), `invite_expires_at` and `renewed`. |
                | `access.revoked` | Meadow's operators revoked a person's access: their open invite to this account was
                revoked, their membership removed, or both. `actor.type` is `system`. `details` holds `email`, `invite_revoked`
                and `membership_removed`. |
                | `member.joined` | A person accepted an invite. The resource is the invite digest, the actor is the person's
                session, and `details` holds `role`. |
                | `machine.stopped_at_limit` | Meadow deleted a running machine because a key with `limit_action`
                `stop_machines` (or `pause_machines` falling back to stop) spent its `limit`. |
                | `machine.paused_at_limit` | Meadow paused a running machine with a bounded auto-delete deadline
                (`paused_delete_at`) because a key with `limit_action` `pause_machines` spent its `limit`. |
                | `model_call.hold_exceeded` | A model call under a dollar `limit` or a budget with `hard_limit` cost more than
                Meadow held for it. The whole cost was charged, so the key or budget may now refuse calls. `actor.type` is
                `system`, the resource is the key, and `details.values` holds `provider`, `model`, `route`, `server_tools`,
                `tool_hold`, `held_usd`, `cost_usd` and `excess_usd`. With `tool_hold` `estimated` the hold was an estimate the
                key's owner chose. |
                | `machine.desktop_session` | A live desktop session Meadow carried (`meadow_proxy`) ended. `details.values`
                holds the session id, provider, `view_only`, start and end, the bytes carried each way and the close reason. The
                actor is the key or person that asked for the link. |
                | `machine.desktop.recording_started` | A key or person started a screen recording of a machine. The resource is
                the machine, and `details.values` holds `recording_id` and `provider`. Never a frame. |
                | `machine.desktop.recording_stopped` | A key or person stopped a screen recording. The resource is the machine,
                and `details.values` holds `recording_id`, `provider` and `duration_seconds`. |
                | `machine.file_link_created` | A signed file link was made with `POST /v1/machines/{machine_id}/files/sign`.
                `details.values` holds the ticket id, path, operation, `max_bytes`, mode and expiry, never the ticket or a
                provider URL. Under zero data retention the path is left out. |
                | `machine.file_transfer` | A signed file link was used and its transfer ended. `details.values` holds the
                ticket id, path, operation, the bytes carried and the outcome. The actor is the key that asked for the link.
                Under zero data retention the path is left out. |
                | `machine.file_links_revoked` | Every Meadow file link of a machine was revoked. `details.values.revoked` is
                how many. |
                | `machine.exec.attached` | A socket attached to a `tty` exec. The resource is the machine, and `details.values`
                holds the session id, `exec_id`, provider and `mode`. The actor is the key that asked for the ticket. |
                | `machine.exec.detached` | A socket attached to a `tty` exec closed. `details.values` holds the session id,
                `exec_id`, provider, `mode`, start and end, the bytes carried each way and the close reason. Never what was
                typed or printed. |
                | `machine.stopped_at_egress_cap` | Meadow deleted a running machine that reached its `max_egress_gb`, because
                its provider refused to block its network. |
                | `machine.port.published` | A machine port was made public. The resource is the machine, and `details.values`
                holds `port`, `provider`, `ttl_seconds`, `expires_at` and `cors_origin_count`. No URL or token. |
                | `machine.port.unpublished` | A machine port's public access was ended. The resource is the machine, and
                `details.values` holds `port` and `provider`, and `reason` `public_ports_off` when Meadow closed it after public
                ports were turned off. |
                | `machine.ssh.issued` | SSH access to a machine was issued with `POST /v1/machines/{machine_id}/ssh`. The
                resource is the machine, and `details.values` holds `ttl_seconds` (0 when none was set) and `expires_at`. Never
                a key, token or password. |
                | `machine.ssh.revoked` | Every SSH credential of a machine was revoked with `DELETE
                /v1/machines/{machine_id}/ssh`. The resource is the machine. |
                | `conversation.created` | A key made an OpenAI conversation with `POST /v1/conversations` (behind `model-
                conversations`). The resource is the conversation id, and `details.values` holds `provider`. Never an item or
                the metadata. |
                | `conversation.deleted` | A key deleted a conversation with `DELETE /v1/conversations/{conversation_id}` and
                the provider confirmed it. The resource is the conversation id. |
                | `machine.forked` | A key forked a running machine. The resource is the source machine, and `details.values`
                holds `fork_ids`, `count` and `provider`. |
                | `machine.resized` | A key resized a machine, in place or on resume (behind `sandbox-resize`). `details.values`
                holds `old_resources`, `new_resources` and `on_next_start`. |
                | `machine.sidecar_created` | A sidecar was declared at create (`details.values.at_create` is true) or started
                again. The resource is the machine, and `details.values` holds the `sidecar` name, `image`, `hold`, `network`
                and `provider_secrets` names, never its command. |
                | `machine.sidecar_exec` | A command ran in a sidecar. `details.values` holds the `sidecar` name and the
                `exit_code`, never the command or its output. |
                | `machine.sidecar_terminated` | A sidecar was terminated. `details.values` holds the `sidecar` name and whether
                it was the `relay`. |
                | `machine.agent_sign_in_attached` | A stored coding agent sign-in was attached to a running machine with `POST
                /v1/machines/{machine_id}/agent-sign-ins`. The resource is the machine, and `details.values` holds `agent`,
                `sign_in` and `replaced`. Never the sign-in. |
                | `machine.agent_sign_in_detached` | A coding agent sign-in was detached from a running machine with `DELETE
                /v1/machines/{machine_id}/agent-sign-ins/{agent}`. The resource is the machine, and `details.values` holds
                `agent` and `sign_in`. Never the sign-in. |
                | `machine.agent_sign_in_switched` | The active `claude-code` sign-in of a private machine changed, or the
                machine was signed out, with `POST /v1/machines/{machine_id}/agent-sign-in/rotate` or a pool attach. The
                resource is the machine, and `details.values` holds `agent`, `sign_in` (or `signed_out`), `generation`, `pooled`
                and `members`. Never the sign-in. |
                | `machine.agent_sign_in_reported` | The owner reported a confirmed rate limit of a private machine's active
                sign-in. The resource is the machine, and `details.values` holds `agent`, `sign_in`, `generation`, `report_seq`,
                `review_hold` and `retry_at`. |
            effective_at (datetime.datetime): When the change was made.
            actor (AuditLogActor): Who made the change.
            project_id (None | str): The project the change is about. A provider key change carries the key's project. Null
                for a change to the account, such as the account budget or a person's role.
            resource_id (None | str): The id of what changed: a key id, a project id, a provider name, a budget id or a
                machine id.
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
