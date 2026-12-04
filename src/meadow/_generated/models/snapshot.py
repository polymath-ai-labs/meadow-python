from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resources import Resources


T = TypeVar("T", bound="Snapshot")


@_attrs_define
class Snapshot:
    """A saved copy of a sandbox's files, and its memory when `memory` is true. It stays
    on its provider and key: a sandbox started from it runs there.

        Attributes:
            id (str): Pass as `snapshot_id` on `POST /v1/sandboxes`.
            sandbox_id (str): The sandbox it was taken of.
            provider (str): The provider that holds the snapshot, `daytona` or `modal`.
            memory (bool): True when the snapshot holds memory and processes. False for files only.
            status (str): - `creating`: the provider is saving it.
                - `ready`: sandboxes can start from it.
                - `failed`: the provider could not save it. See `error`.
                - `deleting`: `DELETE /v1/snapshots/{snapshot_id}` was called and the provider
                  copy is still being removed.
                - `deleted`: shown only with `vendor_copies_may_remain`.
                - `expired`: past `expires_at`.
            created_at (datetime.datetime): When the snapshot was asked for.
            project_id (str | Unset): The project the snapshot belongs to.
            name (None | str | Unset): The label given at create. Null when none was given.
            provider_key (None | str | Unset): The name of the stored provider key the snapshot lives under.
            path (None | str | Unset): The folder a directory snapshot saved. Null for a snapshot of the whole sandbox.
            resources (Resources | Unset): The size of the sandbox. Unknown fields return 400.
            image (None | str | Unset): The `image` or `image_id` of the source sandbox.
            error (None | str | Unset): A message for people when `status` is `failed`. Null otherwise.
            sandbox_ended (bool | Unset): True when taking the snapshot ended the source sandbox (a memory snapshot on
                Modal).
            vendor_copies_may_remain (list[str] | Unset): Providers where a copy may still exist after a delete. See `DELETE
                /v1/snapshots/{snapshot_id}`.
            expires_at (datetime.datetime | None | Unset): When Meadow deletes the snapshot. Null when it does not expire.
    """

    id: str
    sandbox_id: str
    provider: str
    memory: bool
    status: str
    created_at: datetime.datetime
    project_id: str | Unset = UNSET
    name: None | str | Unset = UNSET
    provider_key: None | str | Unset = UNSET
    path: None | str | Unset = UNSET
    resources: Resources | Unset = UNSET
    image: None | str | Unset = UNSET
    error: None | str | Unset = UNSET
    sandbox_ended: bool | Unset = UNSET
    vendor_copies_may_remain: list[str] | Unset = UNSET
    expires_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sandbox_id = self.sandbox_id

        provider = self.provider

        memory = self.memory

        status = self.status

        created_at = self.created_at.isoformat()

        project_id = self.project_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        provider_key: None | str | Unset
        if isinstance(self.provider_key, Unset):
            provider_key = UNSET
        else:
            provider_key = self.provider_key

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        image: None | str | Unset
        if isinstance(self.image, Unset):
            image = UNSET
        else:
            image = self.image

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        sandbox_ended = self.sandbox_ended

        vendor_copies_may_remain: list[str] | Unset = UNSET
        if not isinstance(self.vendor_copies_may_remain, Unset):
            vendor_copies_may_remain = self.vendor_copies_may_remain

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "sandbox_id": sandbox_id,
                "provider": provider,
                "memory": memory,
                "status": status,
                "created_at": created_at,
            }
        )
        if project_id is not UNSET:
            field_dict["project_id"] = project_id
        if name is not UNSET:
            field_dict["name"] = name
        if provider_key is not UNSET:
            field_dict["provider_key"] = provider_key
        if path is not UNSET:
            field_dict["path"] = path
        if resources is not UNSET:
            field_dict["resources"] = resources
        if image is not UNSET:
            field_dict["image"] = image
        if error is not UNSET:
            field_dict["error"] = error
        if sandbox_ended is not UNSET:
            field_dict["sandbox_ended"] = sandbox_ended
        if vendor_copies_may_remain is not UNSET:
            field_dict["vendor_copies_may_remain"] = vendor_copies_may_remain
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resources import Resources  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        sandbox_id = d.pop("sandbox_id")

        provider = d.pop("provider")

        memory = d.pop("memory")

        status = d.pop("status")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        project_id = d.pop("project_id", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_provider_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_key = _parse_provider_key(d.pop("provider_key", UNSET))

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))

        _resources = d.pop("resources", UNSET)
        resources: Resources | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = Resources.from_dict(_resources)

        def _parse_image(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image = _parse_image(d.pop("image", UNSET))

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        sandbox_ended = d.pop("sandbox_ended", UNSET)

        vendor_copies_may_remain = cast(list[str], d.pop("vendor_copies_may_remain", UNSET))

        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)

                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        snapshot = cls(
            id=id,
            sandbox_id=sandbox_id,
            provider=provider,
            memory=memory,
            status=status,
            created_at=created_at,
            project_id=project_id,
            name=name,
            provider_key=provider_key,
            path=path,
            resources=resources,
            image=image,
            error=error,
            sandbox_ended=sandbox_ended,
            vendor_copies_may_remain=vendor_copies_may_remain,
            expires_at=expires_at,
        )

        snapshot.additional_properties = d
        return snapshot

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
