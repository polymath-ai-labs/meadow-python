from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProviderTemplateSummary")


@_attrs_define
class ProviderTemplateSummary:
    """
    Attributes:
        template_id (str):
        build_status (str):
        cpu_count (int):
        memory_mb (int):
        public (bool):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        names (list[str] | Unset):
        aliases (list[str] | Unset):
        build_id (str | Unset):
        disk_size_mb (int | Unset):
        last_spawned_at (datetime.datetime | None | Unset):
        spawn_count (int | Unset):
        build_count (int | Unset):
    """

    template_id: str
    build_status: str
    cpu_count: int
    memory_mb: int
    public: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    names: list[str] | Unset = UNSET
    aliases: list[str] | Unset = UNSET
    build_id: str | Unset = UNSET
    disk_size_mb: int | Unset = UNSET
    last_spawned_at: datetime.datetime | None | Unset = UNSET
    spawn_count: int | Unset = UNSET
    build_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        template_id = self.template_id

        build_status = self.build_status

        cpu_count = self.cpu_count

        memory_mb = self.memory_mb

        public = self.public

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        names: list[str] | Unset = UNSET
        if not isinstance(self.names, Unset):
            names = self.names

        aliases: list[str] | Unset = UNSET
        if not isinstance(self.aliases, Unset):
            aliases = self.aliases

        build_id = self.build_id

        disk_size_mb = self.disk_size_mb

        last_spawned_at: None | str | Unset
        if isinstance(self.last_spawned_at, Unset):
            last_spawned_at = UNSET
        elif isinstance(self.last_spawned_at, datetime.datetime):
            last_spawned_at = self.last_spawned_at.isoformat()
        else:
            last_spawned_at = self.last_spawned_at

        spawn_count = self.spawn_count

        build_count = self.build_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "template_id": template_id,
                "build_status": build_status,
                "cpu_count": cpu_count,
                "memory_mb": memory_mb,
                "public": public,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if names is not UNSET:
            field_dict["names"] = names
        if aliases is not UNSET:
            field_dict["aliases"] = aliases
        if build_id is not UNSET:
            field_dict["build_id"] = build_id
        if disk_size_mb is not UNSET:
            field_dict["disk_size_mb"] = disk_size_mb
        if last_spawned_at is not UNSET:
            field_dict["last_spawned_at"] = last_spawned_at
        if spawn_count is not UNSET:
            field_dict["spawn_count"] = spawn_count
        if build_count is not UNSET:
            field_dict["build_count"] = build_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        template_id = d.pop("template_id")

        build_status = d.pop("build_status")

        cpu_count = d.pop("cpu_count")

        memory_mb = d.pop("memory_mb")

        public = d.pop("public")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        names = cast(list[str], d.pop("names", UNSET))

        aliases = cast(list[str], d.pop("aliases", UNSET))

        build_id = d.pop("build_id", UNSET)

        disk_size_mb = d.pop("disk_size_mb", UNSET)

        def _parse_last_spawned_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_spawned_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_spawned_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_spawned_at = _parse_last_spawned_at(d.pop("last_spawned_at", UNSET))

        spawn_count = d.pop("spawn_count", UNSET)

        build_count = d.pop("build_count", UNSET)

        provider_template_summary = cls(
            template_id=template_id,
            build_status=build_status,
            cpu_count=cpu_count,
            memory_mb=memory_mb,
            public=public,
            created_at=created_at,
            updated_at=updated_at,
            names=names,
            aliases=aliases,
            build_id=build_id,
            disk_size_mb=disk_size_mb,
            last_spawned_at=last_spawned_at,
            spawn_count=spawn_count,
            build_count=build_count,
        )

        provider_template_summary.additional_properties = d
        return provider_template_summary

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
