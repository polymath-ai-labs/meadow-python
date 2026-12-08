from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_log_entry_fields import MachineLogEntryFields


T = TypeVar("T", bound="MachineLogEntry")


@_attrs_define
class MachineLogEntry:
    """
    Attributes:
        timestamp (datetime.datetime): When the provider recorded the line.
        message (str): The line as the provider gives it. It can hold anything the machine printed.
        stream (None | str): `stdout`, `stderr` or `system` where the provider says. Null otherwise.
        level (None | str): The provider's severity, such as `info` or `error`, where it gives one. Null otherwise.
        truncated (bool): True when Meadow cut the line to 16 KiB.
        fields (MachineLogEntryFields | Unset): Structured key-value metadata attached by the provider (E2B, behind
            `sandbox-logs-extended`). Omitted when none.
    """

    timestamp: datetime.datetime
    message: str = _attrs_field(repr=False)
    stream: None | str
    level: None | str
    truncated: bool
    fields: MachineLogEntryFields | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        timestamp = self.timestamp.isoformat()

        message = self.message

        stream: None | str
        stream = self.stream

        level: None | str
        level = self.level

        truncated = self.truncated

        fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = self.fields.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "timestamp": timestamp,
                "message": message,
                "stream": stream,
                "level": level,
                "truncated": truncated,
            }
        )
        if fields is not UNSET:
            field_dict["fields"] = fields

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_log_entry_fields import MachineLogEntryFields  # noqa: PLC0415

        d = dict(src_dict)
        timestamp = datetime.datetime.fromisoformat(d.pop("timestamp"))

        message = d.pop("message")

        def _parse_stream(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        stream = _parse_stream(d.pop("stream"))

        def _parse_level(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        level = _parse_level(d.pop("level"))

        truncated = d.pop("truncated")

        _fields = d.pop("fields", UNSET)
        fields: MachineLogEntryFields | Unset
        if isinstance(_fields, Unset):
            fields = UNSET
        else:
            fields = MachineLogEntryFields.from_dict(_fields)

        machine_log_entry = cls(
            timestamp=timestamp,
            message=message,
            stream=stream,
            level=level,
            truncated=truncated,
            fields=fields,
        )

        machine_log_entry.additional_properties = d
        return machine_log_entry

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
