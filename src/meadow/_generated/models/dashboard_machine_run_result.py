from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dashboard_machine_run_result_cleanup_status import DashboardMachineRunResultCleanupStatus
from ..models.dashboard_machine_run_result_object import DashboardMachineRunResultObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.exec_result import ExecResult
    from ..models.machine import Machine


T = TypeVar("T", bound="DashboardMachineRunResult")


@_attrs_define
class DashboardMachineRunResult:
    """
    Attributes:
        object_ (DashboardMachineRunResultObject):
        machine (Machine):
        kept (bool): True when the caller chose to keep the machine running.
        cleanup_status (DashboardMachineRunResultCleanupStatus): Confirmed cleanup status for the machine.
        exec_ (ExecResult | None | Unset): Foreground command output and exit code, or null if the machine did not reach
            running.
        exec_error (None | str | Unset): Error message when the command could not run after the machine was created.
        replayed (bool | Unset): True when this response matched an earlier run with the same idempotency_key.
    """

    object_: DashboardMachineRunResultObject
    machine: Machine
    kept: bool
    cleanup_status: DashboardMachineRunResultCleanupStatus
    exec_: ExecResult | None | Unset = UNSET
    exec_error: None | str | Unset = UNSET
    replayed: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.exec_result import ExecResult  # noqa: PLC0415

        object_ = self.object_.value

        machine = self.machine.to_dict()

        kept = self.kept

        cleanup_status = self.cleanup_status.value

        exec_: dict[str, Any] | None | Unset
        if isinstance(self.exec_, Unset):
            exec_ = UNSET
        elif isinstance(self.exec_, ExecResult):
            exec_ = self.exec_.to_dict()
        else:
            exec_ = self.exec_

        exec_error: None | str | Unset
        if isinstance(self.exec_error, Unset):
            exec_error = UNSET
        else:
            exec_error = self.exec_error

        replayed = self.replayed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "machine": machine,
                "kept": kept,
                "cleanup_status": cleanup_status,
            }
        )
        if exec_ is not UNSET:
            field_dict["exec"] = exec_
        if exec_error is not UNSET:
            field_dict["exec_error"] = exec_error
        if replayed is not UNSET:
            field_dict["replayed"] = replayed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.exec_result import ExecResult  # noqa: PLC0415
        from ..models.machine import Machine  # noqa: PLC0415

        d = dict(src_dict)
        object_ = DashboardMachineRunResultObject(d.pop("object"))

        machine = Machine.from_dict(d.pop("machine"))

        kept = d.pop("kept")

        cleanup_status = DashboardMachineRunResultCleanupStatus(d.pop("cleanup_status"))

        def _parse_exec_(data: object) -> ExecResult | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                exec_type_0 = ExecResult.from_dict(data)

                return exec_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecResult | None | Unset, data)

        exec_ = _parse_exec_(d.pop("exec", UNSET))

        def _parse_exec_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        exec_error = _parse_exec_error(d.pop("exec_error", UNSET))

        replayed = d.pop("replayed", UNSET)

        dashboard_machine_run_result = cls(
            object_=object_,
            machine=machine,
            kept=kept,
            cleanup_status=cleanup_status,
            exec_=exec_,
            exec_error=exec_error,
            replayed=replayed,
        )

        dashboard_machine_run_result.additional_properties = d
        return dashboard_machine_run_result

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
