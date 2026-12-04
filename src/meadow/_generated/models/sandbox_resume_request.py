from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resources_change import ResourcesChange
    from ..models.sandbox_resume_request_reservation import SandboxResumeRequestReservation


T = TypeVar("T", bound="SandboxResumeRequest")


@_attrs_define
class SandboxResumeRequest:
    """Optional resume options.

    Attributes:
        reboot (bool | Unset): When true, discard the saved memory snapshot and boot the paused sandbox
            from disk instead (E2B). Memory, running processes and unflushed writes are
            lost, and open background commands are marked killed. Behind the
            `e2b-resume-reboot` feature flag.
             Default: False.
        resources (ResourcesChange | Unset): A new size for a sandbox. Send at least one field; a field left out keeps
            the
            sandbox's value. The units are those of `Resources`. A GPU cannot change.
        reservation (SandboxResumeRequestReservation | Unset): Only for a persistent macOS sandbox (`persistent_storage`
            set). A start runs
            on a free slot of a Mac the project already paid for when one has room,
            and buys nothing. When none has room, the start buys a Mac for 24 hours
            only when this call sends `accept_minimum_charge: true`; the create's
            consent does not carry over. Without it the call returns 402
            `mac_purchase_required` with the live price in `details`.
    """

    reboot: bool | Unset = False
    resources: ResourcesChange | Unset = UNSET
    reservation: SandboxResumeRequestReservation | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        reboot = self.reboot

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        reservation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reservation, Unset):
            reservation = self.reservation.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if reboot is not UNSET:
            field_dict["reboot"] = reboot
        if resources is not UNSET:
            field_dict["resources"] = resources
        if reservation is not UNSET:
            field_dict["reservation"] = reservation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resources_change import ResourcesChange  # noqa: PLC0415
        from ..models.sandbox_resume_request_reservation import SandboxResumeRequestReservation  # noqa: PLC0415

        d = dict(src_dict)
        reboot = d.pop("reboot", UNSET)

        _resources = d.pop("resources", UNSET)
        resources: ResourcesChange | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = ResourcesChange.from_dict(_resources)

        _reservation = d.pop("reservation", UNSET)
        reservation: SandboxResumeRequestReservation | Unset
        if isinstance(_reservation, Unset):
            reservation = UNSET
        else:
            reservation = SandboxResumeRequestReservation.from_dict(_reservation)

        sandbox_resume_request = cls(
            reboot=reboot,
            resources=resources,
            reservation=reservation,
        )

        return sandbox_resume_request
