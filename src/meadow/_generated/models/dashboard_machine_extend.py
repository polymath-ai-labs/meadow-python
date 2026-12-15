from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="DashboardMachineExtend")


@_attrs_define
class DashboardMachineExtend:
    """
    Attributes:
        timeout_seconds (int): New total lifetime in seconds counted from started_at (never shorter than current).
    """

    timeout_seconds: int

    def to_dict(self) -> dict[str, Any]:
        timeout_seconds = self.timeout_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "timeout_seconds": timeout_seconds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        timeout_seconds = d.pop("timeout_seconds")

        dashboard_machine_extend = cls(
            timeout_seconds=timeout_seconds,
        )

        return dashboard_machine_extend
