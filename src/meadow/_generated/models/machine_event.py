from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_event_type import MachineEventType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attempt import Attempt
    from ..models.machine import Machine


T = TypeVar("T", bound="MachineEvent")


@_attrs_define
class MachineEvent:
    """The body of a webhook delivery.

    Attributes:
        id (str): The event id. The same on every retry of one event.
        type_ (MachineEventType): What happened. See the `machineEvent` webhook.
        created_at (datetime.datetime): When the event happened.
        machine (Machine):
        transient (bool | Unset): True on a `machine.provider_failed` event while fallback providers remain
            during `creating`. False on terminal `machine.failed` events and on a
            `machine.provider_failed` event when no fallback providers remain. Left out
            on other events.
        attempts (list[Attempt] | Unset): Per-provider attempt outcomes for `machine.failed` and
            `machine.provider_failed` events, mirroring `machine.attempts`. Omitted on other events.
        failure_reason (str | Unset): Why the machine failed on `machine.failed` events, mirroring
            `machine.failure_reason`. Omitted on other events.
        failure_summary (str | Unset): Human-readable per-provider failure summary on `machine.failed` events, mirroring
            `machine.failure_summary`. Omitted on other events.
    """

    id: str
    type_: MachineEventType
    created_at: datetime.datetime
    machine: Machine
    transient: bool | Unset = UNSET
    attempts: list[Attempt] | Unset = UNSET
    failure_reason: str | Unset = UNSET
    failure_summary: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        created_at = self.created_at.isoformat()

        machine = self.machine.to_dict()

        transient = self.transient

        attempts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attempts, Unset):
            attempts = []
            for attempts_item_data in self.attempts:
                attempts_item = attempts_item_data.to_dict()
                attempts.append(attempts_item)

        failure_reason = self.failure_reason

        failure_summary = self.failure_summary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "created_at": created_at,
                "machine": machine,
            }
        )
        if transient is not UNSET:
            field_dict["transient"] = transient
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if failure_reason is not UNSET:
            field_dict["failure_reason"] = failure_reason
        if failure_summary is not UNSET:
            field_dict["failure_summary"] = failure_summary

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attempt import Attempt  # noqa: PLC0415
        from ..models.machine import Machine  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        type_ = MachineEventType(d.pop("type"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        machine = Machine.from_dict(d.pop("machine"))

        transient = d.pop("transient", UNSET)

        _attempts = d.pop("attempts", UNSET)
        attempts: list[Attempt] | Unset = UNSET
        if _attempts is not UNSET:
            attempts = []
            for attempts_item_data in _attempts:
                attempts_item = Attempt.from_dict(attempts_item_data)

                attempts.append(attempts_item)

        failure_reason = d.pop("failure_reason", UNSET)

        failure_summary = d.pop("failure_summary", UNSET)

        machine_event = cls(
            id=id,
            type_=type_,
            created_at=created_at,
            machine=machine,
            transient=transient,
            attempts=attempts,
            failure_reason=failure_reason,
            failure_summary=failure_summary,
        )

        machine_event.additional_properties = d
        return machine_event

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
