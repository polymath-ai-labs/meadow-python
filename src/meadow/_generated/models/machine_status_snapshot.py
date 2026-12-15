from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_status import MachineStatus
from ..models.machine_status_snapshot_object import MachineStatusSnapshotObject
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineStatusSnapshot")


@_attrs_define
class MachineStatusSnapshot:
    """Minimal stored lifecycle status snapshot returned by `GET /v1/machines/{machine_id}/status` and `GET
    /v1/machines/{machine_id}/events`.

        Attributes:
            object_ (MachineStatusSnapshotObject): Always `machine_status`.
            id (str): The machine id.
            status (MachineStatus): - `queued`: accepted into the opt-in capacity queue with zero compute cost and zero
                  spend hold until dispatch admission.
                - `creating`: accepted. Meadow is trying providers.
                - `running`: ready for exec, file, port, and SSH calls.
                - `paused`: stopped by `POST /v1/machines/{machine_id}/pause`, with its files
                  kept. `POST /v1/machines/{machine_id}/resume` starts it again. Exec, file,
                  port, SSH and desktop calls return 409 while it is paused. Treat a status you
                  do not know as a new value, not an error.
                - `terminating`: delete was asked for and the provider has not confirmed yet.
                - `terminated`: ended by delete, by `timeout_seconds`, by the idle timeout, or by
                  the provider at its own lifetime limit.
                - `failed`: no provider could create it, the queue deadline expired, admission was
                  refused, or the provider lost it while it ran. See `failure_reason`.
            provider (None | str): The provider hosting the machine. Null until one accepts it.
            created_at (datetime.datetime): When the create call was accepted.
            updated_at (datetime.datetime): When the stored machine record last changed.
            expires_at (datetime.datetime | None): When the machine lifetime or current always-on window ends. Null until
                running.
            stale_reconcile_notice (str): Notice that this snapshot reflects stored control-plane state without live
                provider reconciliation.
            terminated_at (datetime.datetime | None | Unset): When the machine became terminated. Null otherwise.
            failure_reason (None | str | Unset): Why the machine failed when `status` is `failed`. Null otherwise.
            status_reason (None | str | Unset): Why Meadow paused or ended the machine on its own. Null otherwise.
    """

    object_: MachineStatusSnapshotObject
    id: str
    status: MachineStatus
    provider: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime
    expires_at: datetime.datetime | None
    stale_reconcile_notice: str
    terminated_at: datetime.datetime | None | Unset = UNSET
    failure_reason: None | str | Unset = UNSET
    status_reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        status = self.status.value

        provider: None | str
        provider = self.provider

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        stale_reconcile_notice = self.stale_reconcile_notice

        terminated_at: None | str | Unset
        if isinstance(self.terminated_at, Unset):
            terminated_at = UNSET
        elif isinstance(self.terminated_at, datetime.datetime):
            terminated_at = self.terminated_at.isoformat()
        else:
            terminated_at = self.terminated_at

        failure_reason: None | str | Unset
        if isinstance(self.failure_reason, Unset):
            failure_reason = UNSET
        else:
            failure_reason = self.failure_reason

        status_reason: None | str | Unset
        if isinstance(self.status_reason, Unset):
            status_reason = UNSET
        else:
            status_reason = self.status_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "status": status,
                "provider": provider,
                "created_at": created_at,
                "updated_at": updated_at,
                "expires_at": expires_at,
                "stale_reconcile_notice": stale_reconcile_notice,
            }
        )
        if terminated_at is not UNSET:
            field_dict["terminated_at"] = terminated_at
        if failure_reason is not UNSET:
            field_dict["failure_reason"] = failure_reason
        if status_reason is not UNSET:
            field_dict["status_reason"] = status_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MachineStatusSnapshotObject(d.pop("object"))

        id = d.pop("id")

        status = MachineStatus(d.pop("status"))

        def _parse_provider(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider = _parse_provider(d.pop("provider"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        stale_reconcile_notice = d.pop("stale_reconcile_notice")

        def _parse_terminated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                terminated_at_type_0 = datetime.datetime.fromisoformat(data)

                return terminated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        terminated_at = _parse_terminated_at(d.pop("terminated_at", UNSET))

        def _parse_failure_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        failure_reason = _parse_failure_reason(d.pop("failure_reason", UNSET))

        def _parse_status_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_reason = _parse_status_reason(d.pop("status_reason", UNSET))

        machine_status_snapshot = cls(
            object_=object_,
            id=id,
            status=status,
            provider=provider,
            created_at=created_at,
            updated_at=updated_at,
            expires_at=expires_at,
            stale_reconcile_notice=stale_reconcile_notice,
            terminated_at=terminated_at,
            failure_reason=failure_reason,
            status_reason=status_reason,
        )

        machine_status_snapshot.additional_properties = d
        return machine_status_snapshot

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
