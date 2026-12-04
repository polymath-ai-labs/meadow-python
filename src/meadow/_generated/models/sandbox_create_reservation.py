from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SandboxCreateReservation")


@_attrs_define
class SandboxCreateReservation:
    """Only with `os: "macos"`; with any other `os` the call returns 400
    `parameter_invalid`. A macOS create buys one Mac for one period of at least 24
    hours, Apple's minimum lease. The provider charges the whole period when it
    sells the Mac, even when the sandbox ends early, never starts, or is deleted
    within the hour. Meadow buys the Mac with automatic renewal off, so the
    reservation ends with its period and nothing renews. The create holds the whole
    period's price against the key's limit and hard budgets, so a key with less
    room left is refused with 402 before anything is bought. A macOS create takes
    `count` 1 only.

        Attributes:
            accept_minimum_charge (bool | Unset): `true` accepts the whole-period charge. Without it a macOS create leaves
                Daytona out with reason `reservation` and returns 400
                `no_eligible_provider`.
    """

    accept_minimum_charge: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        accept_minimum_charge = self.accept_minimum_charge

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if accept_minimum_charge is not UNSET:
            field_dict["accept_minimum_charge"] = accept_minimum_charge

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        accept_minimum_charge = d.pop("accept_minimum_charge", UNSET)

        sandbox_create_reservation = cls(
            accept_minimum_charge=accept_minimum_charge,
        )

        return sandbox_create_reservation
