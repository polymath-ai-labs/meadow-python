from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.exec_failure_reason import ExecFailureReason
from ..models.exec_status import ExecStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="Exec")


@_attrs_define
class Exec:
    """The state of a background command, with output from the requested offsets onward.

    Attributes:
        id (str): The command id.
        status (ExecStatus): - `running`: still going.
            - `exited`: ended on its own. Read `exit_code`.
            - `killed`: ended by the kill call. `killed` with a null `exit_code` means
              the sandbox was deleted or timed out before the command ended.
            - `timed_out`: killed at `timeout_seconds`.
            - `failed`: Meadow could not learn how the command ended. `failure_reason`
              says why. This value is new (2026-11-24): a client with a fixed list of
              statuses must add it, and should treat any status other than `running` as
              final.
        failure_reason (ExecFailureReason | None | Unset): Set when `status` is `failed`.

            - `state_lost`: the command's state inside the sandbox (its files under
              `/tmp/.meadow-exec`, or the process that supervises it) was gone for more
              than 2 minutes, so the exit code is unknown and `exit_code` is null. The
              command itself may have finished.
            - `sandbox_lost`: the provider lost the sandbox while the command was running.
              The sandbox reads `failed` with `failure_reason` `provider_lost`. This
              value is new (2026-11-24). These commands read `killed` with a null
              `exit_code` before.
            - `provider_unreachable`: for 10 minutes the provider answered "not found" or
              "not running" on every call about this command while it reported the
              sandbox as running. Meadow stopped tracking this one command. Other
              commands and the sandbox are not changed. The command itself may still
              be running. New on 2026-11-24.

            More values can be added. Treat one you do not know as an unknown outcome.
        exit_code (int | None | Unset): The exit code. Null while running, and when the outcome is unknown.
        stdout (str | Unset): Output from `stdout_offset` onward. Empty in the start and kill responses.
        stderr (str | Unset): Error output from `stderr_offset` onward. Empty in the start and kill responses.
        stdout_offset (int | Unset): The byte offset after the returned `stdout`. Pass this on the next read.
        stderr_offset (int | Unset): The byte offset after the returned `stderr`. Pass this on the next read.
        pid (int | Unset): Process ID reported by a provider-managed process (Blaxel process options).
        restart_on_failure (bool | Unset): Whether the provider restarts this process on non-zero exit.
        restart_count (int | Unset): Number of times the provider has restarted this process.
        stdout_truncated (bool | Unset): True when the command wrote more than 16 MiB to `stdout` and only the first 16
            MiB is kept, or when this read is served from the part Meadow keeps after the sandbox ended and it starts later
            than the offset you asked for. Absent otherwise.
        stderr_truncated (bool | Unset): True when the command wrote more than 16 MiB to `stderr` and only the first 16
            MiB is kept, or when this read is served from the part Meadow keeps after the sandbox ended and it starts later
            than the offset you asked for. Absent otherwise.
        started_at (datetime.datetime | Unset): When the command started.
        finished_at (datetime.datetime | None | Unset): When the command ended. Null while running.
        output_retained (bool | Unset): False when the command runs under zero data retention: the project, the
            key that created the sandbox or the key that started the command has `zdr`
            on. Meadow then keeps none of its output, only `status` and `exit_code`, so
            once the sandbox has ended a read returns no `stdout` or `stderr`. To keep
            output, redirect it to a file in the sandbox and read the file before the
            sandbox ends. True otherwise: Meadow keeps the last 256 KiB of each stream
            for 24 hours after the sandbox ends. New on 2026-12-04.
    """

    id: str
    status: ExecStatus
    failure_reason: ExecFailureReason | None | Unset = UNSET
    exit_code: int | None | Unset = UNSET
    stdout: str | Unset = _attrs_field(default=UNSET, repr=False)
    stderr: str | Unset = _attrs_field(default=UNSET, repr=False)
    stdout_offset: int | Unset = UNSET
    stderr_offset: int | Unset = UNSET
    pid: int | Unset = UNSET
    restart_on_failure: bool | Unset = UNSET
    restart_count: int | Unset = UNSET
    stdout_truncated: bool | Unset = UNSET
    stderr_truncated: bool | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    finished_at: datetime.datetime | None | Unset = UNSET
    output_retained: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        failure_reason: None | str | Unset
        if isinstance(self.failure_reason, Unset):
            failure_reason = UNSET
        elif isinstance(self.failure_reason, ExecFailureReason):
            failure_reason = self.failure_reason.value
        else:
            failure_reason = self.failure_reason

        exit_code: int | None | Unset
        if isinstance(self.exit_code, Unset):
            exit_code = UNSET
        else:
            exit_code = self.exit_code

        stdout = self.stdout

        stderr = self.stderr

        stdout_offset = self.stdout_offset

        stderr_offset = self.stderr_offset

        pid = self.pid

        restart_on_failure = self.restart_on_failure

        restart_count = self.restart_count

        stdout_truncated = self.stdout_truncated

        stderr_truncated = self.stderr_truncated

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        finished_at: None | str | Unset
        if isinstance(self.finished_at, Unset):
            finished_at = UNSET
        elif isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        output_retained = self.output_retained

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
            }
        )
        if failure_reason is not UNSET:
            field_dict["failure_reason"] = failure_reason
        if exit_code is not UNSET:
            field_dict["exit_code"] = exit_code
        if stdout is not UNSET:
            field_dict["stdout"] = stdout
        if stderr is not UNSET:
            field_dict["stderr"] = stderr
        if stdout_offset is not UNSET:
            field_dict["stdout_offset"] = stdout_offset
        if stderr_offset is not UNSET:
            field_dict["stderr_offset"] = stderr_offset
        if pid is not UNSET:
            field_dict["pid"] = pid
        if restart_on_failure is not UNSET:
            field_dict["restart_on_failure"] = restart_on_failure
        if restart_count is not UNSET:
            field_dict["restart_count"] = restart_count
        if stdout_truncated is not UNSET:
            field_dict["stdout_truncated"] = stdout_truncated
        if stderr_truncated is not UNSET:
            field_dict["stderr_truncated"] = stderr_truncated
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if output_retained is not UNSET:
            field_dict["output_retained"] = output_retained

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        status = ExecStatus(d.pop("status"))

        def _parse_failure_reason(data: object) -> ExecFailureReason | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                failure_reason_type_1 = ExecFailureReason(data)

                return failure_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExecFailureReason | None | Unset, data)

        failure_reason = _parse_failure_reason(d.pop("failure_reason", UNSET))

        def _parse_exit_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        exit_code = _parse_exit_code(d.pop("exit_code", UNSET))

        stdout = d.pop("stdout", UNSET)

        stderr = d.pop("stderr", UNSET)

        stdout_offset = d.pop("stdout_offset", UNSET)

        stderr_offset = d.pop("stderr_offset", UNSET)

        pid = d.pop("pid", UNSET)

        restart_on_failure = d.pop("restart_on_failure", UNSET)

        restart_count = d.pop("restart_count", UNSET)

        stdout_truncated = d.pop("stdout_truncated", UNSET)

        stderr_truncated = d.pop("stderr_truncated", UNSET)

        _started_at = d.pop("started_at", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)

        def _parse_finished_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)

                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        finished_at = _parse_finished_at(d.pop("finished_at", UNSET))

        output_retained = d.pop("output_retained", UNSET)

        exec_ = cls(
            id=id,
            status=status,
            failure_reason=failure_reason,
            exit_code=exit_code,
            stdout=stdout,
            stderr=stderr,
            stdout_offset=stdout_offset,
            stderr_offset=stderr_offset,
            pid=pid,
            restart_on_failure=restart_on_failure,
            restart_count=restart_count,
            stdout_truncated=stdout_truncated,
            stderr_truncated=stderr_truncated,
            started_at=started_at,
            finished_at=finished_at,
            output_retained=output_retained,
        )

        exec_.additional_properties = d
        return exec_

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
