from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_agent_sign_in_rotation_agent import MachineAgentSignInRotationAgent
from ..models.machine_agent_sign_in_rotation_object import MachineAgentSignInRotationObject
from ..models.machine_agent_sign_in_rotation_outcome import MachineAgentSignInRotationOutcome
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineAgentSignInRotation")


@_attrs_define
class MachineAgentSignInRotation:
    """The committed state after a switch or report. Never holds a credential.

    Attributes:
        object_ (MachineAgentSignInRotationObject):
        machine_id (str):
        agent (MachineAgentSignInRotationAgent):
        outcome (MachineAgentSignInRotationOutcome): `switched` when the active sign-in changed, `reported` for a report
            that switched nothing.
        sign_in (None | str): The active sign-in's name. Null when the machine is signed out.
        generation (int):
        next_report_seq (int):
        review_hold (bool): True when the report put the sign-in on a review hold.
        restart_required (bool): True after a switch. A running `claude` keeps its old sign-in until it starts again.
        retry_at (datetime.datetime | None | Unset): For a report, when the reported sign-in is usable again. Null for a
            review hold.
    """

    object_: MachineAgentSignInRotationObject
    machine_id: str
    agent: MachineAgentSignInRotationAgent
    outcome: MachineAgentSignInRotationOutcome
    sign_in: None | str
    generation: int
    next_report_seq: int
    review_hold: bool
    restart_required: bool
    retry_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        machine_id = self.machine_id

        agent = self.agent.value

        outcome = self.outcome.value

        sign_in: None | str
        sign_in = self.sign_in

        generation = self.generation

        next_report_seq = self.next_report_seq

        review_hold = self.review_hold

        restart_required = self.restart_required

        retry_at: None | str | Unset
        if isinstance(self.retry_at, Unset):
            retry_at = UNSET
        elif isinstance(self.retry_at, datetime.datetime):
            retry_at = self.retry_at.isoformat()
        else:
            retry_at = self.retry_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "machine_id": machine_id,
                "agent": agent,
                "outcome": outcome,
                "sign_in": sign_in,
                "generation": generation,
                "next_report_seq": next_report_seq,
                "review_hold": review_hold,
                "restart_required": restart_required,
            }
        )
        if retry_at is not UNSET:
            field_dict["retry_at"] = retry_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MachineAgentSignInRotationObject(d.pop("object"))

        machine_id = d.pop("machine_id")

        agent = MachineAgentSignInRotationAgent(d.pop("agent"))

        outcome = MachineAgentSignInRotationOutcome(d.pop("outcome"))

        def _parse_sign_in(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sign_in = _parse_sign_in(d.pop("sign_in"))

        generation = d.pop("generation")

        next_report_seq = d.pop("next_report_seq")

        review_hold = d.pop("review_hold")

        restart_required = d.pop("restart_required")

        def _parse_retry_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                retry_at_type_0 = datetime.datetime.fromisoformat(data)

                return retry_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        retry_at = _parse_retry_at(d.pop("retry_at", UNSET))

        machine_agent_sign_in_rotation = cls(
            object_=object_,
            machine_id=machine_id,
            agent=agent,
            outcome=outcome,
            sign_in=sign_in,
            generation=generation,
            next_report_seq=next_report_seq,
            review_hold=review_hold,
            restart_required=restart_required,
            retry_at=retry_at,
        )

        machine_agent_sign_in_rotation.additional_properties = d
        return machine_agent_sign_in_rotation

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
