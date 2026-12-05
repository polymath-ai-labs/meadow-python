from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ImageBuildLogEntry")


@_attrs_define
class ImageBuildLogEntry:
    """One line of a provider's image build log.

    Attributes:
        timestamp (datetime.datetime | None): When the provider recorded the line, or null when the provider stamps no
            time on each line (such as Daytona).
        message (str): The line as the provider gives it.
        stream (None | str): `stdout`, `stderr` or `system` where the provider says. Null otherwise.
        level (None | str): The provider's severity, such as `info` or `error`, where it gives one. Null otherwise.
        step (None | str): The build step name where the provider gives one (such as E2B). Null otherwise.
        truncated (bool): True when Meadow cut the line to 16 KiB.
    """

    timestamp: datetime.datetime | None
    message: str = _attrs_field(repr=False)
    stream: None | str
    level: None | str
    step: None | str
    truncated: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        timestamp: None | str
        if isinstance(self.timestamp, datetime.datetime):
            timestamp = self.timestamp.isoformat()
        else:
            timestamp = self.timestamp

        message = self.message

        stream: None | str
        stream = self.stream

        level: None | str
        level = self.level

        step: None | str
        step = self.step

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "timestamp": timestamp,
                "message": message,
                "stream": stream,
                "level": level,
                "step": step,
                "truncated": truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_timestamp(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                timestamp_type_0 = datetime.datetime.fromisoformat(data)

                return timestamp_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        timestamp = _parse_timestamp(d.pop("timestamp"))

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

        def _parse_step(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        step = _parse_step(d.pop("step"))

        truncated = d.pop("truncated")

        image_build_log_entry = cls(
            timestamp=timestamp,
            message=message,
            stream=stream,
            level=level,
            step=step,
            truncated=truncated,
        )

        image_build_log_entry.additional_properties = d
        return image_build_log_entry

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
