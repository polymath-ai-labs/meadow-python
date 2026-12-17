from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.rotate_machine_agent_sign_in_request_agent import RotateMachineAgentSignInRequestAgent
from ..models.rotate_machine_agent_sign_in_request_reason import RotateMachineAgentSignInRequestReason
from ..types import UNSET, Unset

T = TypeVar("T", bound="RotateMachineAgentSignInRequest")


@_attrs_define
class RotateMachineAgentSignInRequest:
    """Request body for `POST /v1/machines/{machine_id}/agent-sign-in/rotate`.

    Attributes:
        agent (RotateMachineAgentSignInRequestAgent):
        expected_generation (int): The machine's current sign-in `generation`.
        reason (RotateMachineAgentSignInRequestReason): `manual` switches with no penalty. `rate_limited` reports a
            confirmed limit of the active sign-in, then switches.
        sign_in (str | Unset): A member of the pool to switch to. Left out, Meadow picks one.
        report_seq (int | Unset): With `rate_limited`, the machine's `next_report_seq`.
        retry_after_seconds (int | Unset): With `rate_limited`, when the limit resets. Over 86400 puts the sign-in on a
            review hold.
        report_only (bool | Unset): With `rate_limited`, record the report and switch nothing. Default: False.
    """

    agent: RotateMachineAgentSignInRequestAgent
    expected_generation: int
    reason: RotateMachineAgentSignInRequestReason
    sign_in: str | Unset = UNSET
    report_seq: int | Unset = UNSET
    retry_after_seconds: int | Unset = UNSET
    report_only: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent.value

        expected_generation = self.expected_generation

        reason = self.reason.value

        sign_in = self.sign_in

        report_seq = self.report_seq

        retry_after_seconds = self.retry_after_seconds

        report_only = self.report_only

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent": agent,
                "expected_generation": expected_generation,
                "reason": reason,
            }
        )
        if sign_in is not UNSET:
            field_dict["sign_in"] = sign_in
        if report_seq is not UNSET:
            field_dict["report_seq"] = report_seq
        if retry_after_seconds is not UNSET:
            field_dict["retry_after_seconds"] = retry_after_seconds
        if report_only is not UNSET:
            field_dict["report_only"] = report_only

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent = RotateMachineAgentSignInRequestAgent(d.pop("agent"))

        expected_generation = d.pop("expected_generation")

        reason = RotateMachineAgentSignInRequestReason(d.pop("reason"))

        sign_in = d.pop("sign_in", UNSET)

        report_seq = d.pop("report_seq", UNSET)

        retry_after_seconds = d.pop("retry_after_seconds", UNSET)

        report_only = d.pop("report_only", UNSET)

        rotate_machine_agent_sign_in_request = cls(
            agent=agent,
            expected_generation=expected_generation,
            reason=reason,
            sign_in=sign_in,
            report_seq=report_seq,
            retry_after_seconds=retry_after_seconds,
            report_only=report_only,
        )

        return rotate_machine_agent_sign_in_request
