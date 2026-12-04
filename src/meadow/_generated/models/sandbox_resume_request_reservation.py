from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SandboxResumeRequestReservation")


@_attrs_define
class SandboxResumeRequestReservation:
    """Only for a persistent macOS sandbox (`persistent_storage` set). A start runs
    on a free slot of a Mac the project already paid for when one has room,
    and buys nothing. When none has room, the start buys a Mac for 24 hours
    only when this call sends `accept_minimum_charge: true`; the create's
    consent does not carry over. Without it the call returns 402
    `mac_purchase_required` with the live price in `details`.

        Attributes:
            accept_minimum_charge (bool | Unset): `true` lets this start buy one Mac for 24 hours at Daytona's live price,
                when that price is at most the price in Meadow's table. The key that
                sends the start pays for it.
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

        sandbox_resume_request_reservation = cls(
            accept_minimum_charge=accept_minimum_charge,
        )

        return sandbox_resume_request_reservation
