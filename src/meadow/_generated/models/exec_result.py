from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExecResult")


@_attrs_define
class ExecResult:
    """The result of a foreground command.

    Attributes:
        exit_code (int): The exit code. Not reliable after a timeout.
        stdout (str): Everything the command wrote to stdout, up to 4 MiB.
        stderr (str): Everything the command wrote to stderr, up to 4 MiB.
        timed_out (bool | Unset): True when the command was killed at `timeout_seconds`.
        stdout_truncated (bool | Unset): True when `stdout` passed 4 MiB and only the first 4 MiB is returned. Absent
            otherwise.
        stderr_truncated (bool | Unset): True when `stderr` passed 4 MiB and only the first 4 MiB is returned. Absent
            otherwise.
    """

    exit_code: int
    stdout: str = _attrs_field(repr=False)
    stderr: str = _attrs_field(repr=False)
    timed_out: bool | Unset = UNSET
    stdout_truncated: bool | Unset = UNSET
    stderr_truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        exit_code = self.exit_code

        stdout = self.stdout

        stderr = self.stderr

        timed_out = self.timed_out

        stdout_truncated = self.stdout_truncated

        stderr_truncated = self.stderr_truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "exit_code": exit_code,
                "stdout": stdout,
                "stderr": stderr,
            }
        )
        if timed_out is not UNSET:
            field_dict["timed_out"] = timed_out
        if stdout_truncated is not UNSET:
            field_dict["stdout_truncated"] = stdout_truncated
        if stderr_truncated is not UNSET:
            field_dict["stderr_truncated"] = stderr_truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exit_code = d.pop("exit_code")

        stdout = d.pop("stdout")

        stderr = d.pop("stderr")

        timed_out = d.pop("timed_out", UNSET)

        stdout_truncated = d.pop("stdout_truncated", UNSET)

        stderr_truncated = d.pop("stderr_truncated", UNSET)

        exec_result = cls(
            exit_code=exit_code,
            stdout=stdout,
            stderr=stderr,
            timed_out=timed_out,
            stdout_truncated=stdout_truncated,
            stderr_truncated=stderr_truncated,
        )

        exec_result.additional_properties = d
        return exec_result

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
