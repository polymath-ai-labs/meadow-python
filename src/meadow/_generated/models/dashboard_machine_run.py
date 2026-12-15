from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_create import MachineCreate


T = TypeVar("T", bound="DashboardMachineRun")


@_attrs_define
class DashboardMachineRun:
    """
    Attributes:
        command (list[str]): Command and arguments to run once the machine is running.
        machine (MachineCreate | Unset): Send at most one of `image`, `image_id` or `snapshot_id`. With none of them,
            each
            provider starts its default image: `daytonaio/sandbox:0.11.0` on Daytona and
            `python:3.12-slim` on Modal. Unknown fields and `null` values return 400.
        keep (bool | Unset): When false (default), the server deletes the machine after the command finishes or if the
            caller disconnects. Default: False.
        exec_timeout_seconds (int | Unset): Command timeout in seconds (default 60, max 300).
        wait_timeout_seconds (int | Unset): Seconds to wait for the machine to reach running (default 120, max 300).
        idempotency_key (str | Unset): Optional per-user idempotency key so retrying a lost response does not launch a
            second machine.
    """

    command: list[str]
    machine: MachineCreate | Unset = UNSET
    keep: bool | Unset = False
    exec_timeout_seconds: int | Unset = UNSET
    wait_timeout_seconds: int | Unset = UNSET
    idempotency_key: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        command = self.command

        machine: dict[str, Any] | Unset = UNSET
        if not isinstance(self.machine, Unset):
            machine = self.machine.to_dict()

        keep = self.keep

        exec_timeout_seconds = self.exec_timeout_seconds

        wait_timeout_seconds = self.wait_timeout_seconds

        idempotency_key = self.idempotency_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "command": command,
            }
        )
        if machine is not UNSET:
            field_dict["machine"] = machine
        if keep is not UNSET:
            field_dict["keep"] = keep
        if exec_timeout_seconds is not UNSET:
            field_dict["exec_timeout_seconds"] = exec_timeout_seconds
        if wait_timeout_seconds is not UNSET:
            field_dict["wait_timeout_seconds"] = wait_timeout_seconds
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_create import MachineCreate  # noqa: PLC0415

        d = dict(src_dict)
        command = cast(list[str], d.pop("command"))

        _machine = d.pop("machine", UNSET)
        machine: MachineCreate | Unset
        if isinstance(_machine, Unset):
            machine = UNSET
        else:
            machine = MachineCreate.from_dict(_machine)

        keep = d.pop("keep", UNSET)

        exec_timeout_seconds = d.pop("exec_timeout_seconds", UNSET)

        wait_timeout_seconds = d.pop("wait_timeout_seconds", UNSET)

        idempotency_key = d.pop("idempotency_key", UNSET)

        dashboard_machine_run = cls(
            command=command,
            machine=machine,
            keep=keep,
            exec_timeout_seconds=exec_timeout_seconds,
            wait_timeout_seconds=wait_timeout_seconds,
            idempotency_key=idempotency_key,
        )

        return dashboard_machine_run
