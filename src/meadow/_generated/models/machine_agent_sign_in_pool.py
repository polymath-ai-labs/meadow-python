from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_agent_sign_in_pool_agent import MachineAgentSignInPoolAgent

if TYPE_CHECKING:
    from ..models.machine_agent_sign_in_pool_member import MachineAgentSignInPoolMember


T = TypeVar("T", bound="MachineAgentSignInPool")


@_attrs_define
class MachineAgentSignInPool:
    """The owner's view of a machine's owner-only sign-in assignment. Shown only to the machine's owner.

    Attributes:
        agent (MachineAgentSignInPoolAgent):
        pooled (bool): False for a single sign-in, which can report but not switch.
        sign_ins (list[MachineAgentSignInPoolMember]):
        active (None | str):
        generation (int):
        next_report_seq (int):
        pending (bool): True while a switch is unfinished. The next switch finishes or undoes it.
    """

    agent: MachineAgentSignInPoolAgent
    pooled: bool
    sign_ins: list[MachineAgentSignInPoolMember]
    active: None | str
    generation: int
    next_report_seq: int
    pending: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        agent = self.agent.value

        pooled = self.pooled

        sign_ins = []
        for sign_ins_item_data in self.sign_ins:
            sign_ins_item = sign_ins_item_data.to_dict()
            sign_ins.append(sign_ins_item)

        active: None | str
        active = self.active

        generation = self.generation

        next_report_seq = self.next_report_seq

        pending = self.pending

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent": agent,
                "pooled": pooled,
                "sign_ins": sign_ins,
                "active": active,
                "generation": generation,
                "next_report_seq": next_report_seq,
                "pending": pending,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_agent_sign_in_pool_member import MachineAgentSignInPoolMember  # noqa: PLC0415

        d = dict(src_dict)
        agent = MachineAgentSignInPoolAgent(d.pop("agent"))

        pooled = d.pop("pooled")

        sign_ins = []
        _sign_ins = d.pop("sign_ins")
        for sign_ins_item_data in _sign_ins:
            sign_ins_item = MachineAgentSignInPoolMember.from_dict(sign_ins_item_data)

            sign_ins.append(sign_ins_item)

        def _parse_active(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        active = _parse_active(d.pop("active"))

        generation = d.pop("generation")

        next_report_seq = d.pop("next_report_seq")

        pending = d.pop("pending")

        machine_agent_sign_in_pool = cls(
            agent=agent,
            pooled=pooled,
            sign_ins=sign_ins,
            active=active,
            generation=generation,
            next_report_seq=next_report_seq,
            pending=pending,
        )

        machine_agent_sign_in_pool.additional_properties = d
        return machine_agent_sign_in_pool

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
