from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.desktop_recording_object import DesktopRecordingObject
from ..models.desktop_recording_status import DesktopRecordingStatus

T = TypeVar("T", bound="DesktopRecording")


@_attrs_define
class DesktopRecording:
    """One screen recording the provider keeps inside the machine. Meadow stores none of it.

    Attributes:
        object_ (DesktopRecordingObject):
        id (str): The provider's id of the recording.
        machine_id (str):
        status (DesktopRecordingStatus): `recording` while it runs. `failed` also covers a state Meadow does not know.
        started_at (datetime.datetime):
        ended_at (datetime.datetime | None): Null while it runs.
        duration_seconds (float | None): Null while it runs.
        size_bytes (int | None): The file's size. Null while it runs.
    """

    object_: DesktopRecordingObject
    id: str
    machine_id: str
    status: DesktopRecordingStatus
    started_at: datetime.datetime
    ended_at: datetime.datetime | None
    duration_seconds: float | None
    size_bytes: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        machine_id = self.machine_id

        status = self.status.value

        started_at = self.started_at.isoformat()

        ended_at: None | str
        if isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        duration_seconds: float | None
        duration_seconds = self.duration_seconds

        size_bytes: int | None
        size_bytes = self.size_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "machine_id": machine_id,
                "status": status,
                "started_at": started_at,
                "ended_at": ended_at,
                "duration_seconds": duration_seconds,
                "size_bytes": size_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = DesktopRecordingObject(d.pop("object"))

        id = d.pop("id")

        machine_id = d.pop("machine_id")

        status = DesktopRecordingStatus(d.pop("status"))

        started_at = datetime.datetime.fromisoformat(d.pop("started_at"))

        def _parse_ended_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)

                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        ended_at = _parse_ended_at(d.pop("ended_at"))

        def _parse_duration_seconds(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration_seconds = _parse_duration_seconds(d.pop("duration_seconds"))

        def _parse_size_bytes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        size_bytes = _parse_size_bytes(d.pop("size_bytes"))

        desktop_recording = cls(
            object_=object_,
            id=id,
            machine_id=machine_id,
            status=status,
            started_at=started_at,
            ended_at=ended_at,
            duration_seconds=duration_seconds,
            size_bytes=size_bytes,
        )

        desktop_recording.additional_properties = d
        return desktop_recording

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
