from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_resume_request_reservation import MachineResumeRequestReservation
    from ..models.resources_change import ResourcesChange


T = TypeVar("T", bound="MachineResumeRequest")


@_attrs_define
class MachineResumeRequest:
    """Optional resume options.

    Attributes:
        reboot (bool | Unset): When true, discard the saved memory snapshot and boot the paused machine
            from disk instead (E2B). Memory, running processes and unflushed writes are
            lost, and open background commands are marked killed. Behind the
            `e2b-resume-reboot` feature flag.
             Default: False.
        resources (ResourcesChange | Unset): A new size for a machine. Send at least one field; a field left out keeps
            the
            machine's value. The units are those of `Resources`. A GPU cannot change.
        reservation (MachineResumeRequestReservation | Unset): Only for a persistent macOS machine (`persistent_storage`
            set). A start runs
            on a free slot of a Mac the project already paid for when one has room,
            and buys nothing. When none has room, the start buys a Mac for 24 hours
            only when this call sends `accept_minimum_charge: true`; the create's
            consent does not carry over. Without it the call returns 402
            `mac_purchase_required` with the live price in `details`.
        no_env (bool | Unset): When true, permanently mark this machine as isolated from owner env vars,
            secret files, GitHub access, agent sign-ins, and repo setup scripts on
            resume and across all future resumes and forks. Behind the
            `sandbox-machine-environments` feature flag.
        ttl_seconds (int | Unset): Optional override for the resumed machine's total lifetime in seconds.
            When omitted, the machine keeps its current TTL setting. Behind the
            `sandbox-machine-environments` feature flag.
    """

    reboot: bool | Unset = False
    resources: ResourcesChange | Unset = UNSET
    reservation: MachineResumeRequestReservation | Unset = UNSET
    no_env: bool | Unset = UNSET
    ttl_seconds: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        reboot = self.reboot

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        reservation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reservation, Unset):
            reservation = self.reservation.to_dict()

        no_env = self.no_env

        ttl_seconds = self.ttl_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if reboot is not UNSET:
            field_dict["reboot"] = reboot
        if resources is not UNSET:
            field_dict["resources"] = resources
        if reservation is not UNSET:
            field_dict["reservation"] = reservation
        if no_env is not UNSET:
            field_dict["no_env"] = no_env
        if ttl_seconds is not UNSET:
            field_dict["ttl_seconds"] = ttl_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_resume_request_reservation import MachineResumeRequestReservation  # noqa: PLC0415
        from ..models.resources_change import ResourcesChange  # noqa: PLC0415

        d = dict(src_dict)
        reboot = d.pop("reboot", UNSET)

        _resources = d.pop("resources", UNSET)
        resources: ResourcesChange | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = ResourcesChange.from_dict(_resources)

        _reservation = d.pop("reservation", UNSET)
        reservation: MachineResumeRequestReservation | Unset
        if isinstance(_reservation, Unset):
            reservation = UNSET
        else:
            reservation = MachineResumeRequestReservation.from_dict(_reservation)

        no_env = d.pop("no_env", UNSET)

        ttl_seconds = d.pop("ttl_seconds", UNSET)

        machine_resume_request = cls(
            reboot=reboot,
            resources=resources,
            reservation=reservation,
            no_env=no_env,
            ttl_seconds=ttl_seconds,
        )

        return machine_resume_request
