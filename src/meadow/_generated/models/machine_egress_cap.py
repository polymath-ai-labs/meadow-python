from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_egress_cap_action import MachineEgressCapAction

T = TypeVar("T", bound="MachineEgressCap")


@_attrs_define
class MachineEgressCap:
    """
    Attributes:
        limit_gb (float): The cap in force when the machine reached it.
        reached_at (datetime.datetime): When the reading that reached it was taken.
        action (MachineEgressCapAction | None): `network_blocked`: Meadow set the machine's network to `block_all`, and
            the network rules can no longer be changed. `machine_ended`: the provider could not block it, so Meadow deleted
            it. Null while Meadow has not yet done either; it tries again at the next reading.
    """

    limit_gb: float
    reached_at: datetime.datetime
    action: MachineEgressCapAction | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        limit_gb = self.limit_gb

        reached_at = self.reached_at.isoformat()

        action: None | str
        if isinstance(self.action, MachineEgressCapAction):
            action = self.action.value
        else:
            action = self.action

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "limit_gb": limit_gb,
                "reached_at": reached_at,
                "action": action,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        limit_gb = d.pop("limit_gb")

        reached_at = datetime.datetime.fromisoformat(d.pop("reached_at"))

        def _parse_action(data: object) -> MachineEgressCapAction | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                action_type_1 = MachineEgressCapAction(data)

                return action_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MachineEgressCapAction | None, data)

        action = _parse_action(d.pop("action"))

        machine_egress_cap = cls(
            limit_gb=limit_gb,
            reached_at=reached_at,
            action=action,
        )

        machine_egress_cap.additional_properties = d
        return machine_egress_cap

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
