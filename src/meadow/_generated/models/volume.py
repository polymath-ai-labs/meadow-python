from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Volume")


@_attrs_define
class Volume:
    """Named storage that outlives a sandbox. It mounts on one provider and key, chosen by the first create that mounts it.

    Attributes:
        id (str): Pass as `volumes[].id` on `POST /v1/sandboxes`.
        name (str): The name given at create. Unique in the project among volumes that are not deleted.
        status (str): - `unbound`: no provider yet.
            - `bound`: a create chose its provider and key, and the provider volume is
              being made.
            - `ready`: the provider volume exists.
            - `deleting`: the provider copy is still being removed.
            - `deleted`: shown only with `vendor_copies_may_remain`.
        created_at (datetime.datetime): When the volume was created.
        project_id (str | Unset): The project the volume belongs to.
        provider (None | str | Unset): The provider that holds the volume. Null until the first create that mounts it.
        provider_key (None | str | Unset): The name of the stored provider key the volume lives under. Null until bound.
        bound_at (datetime.datetime | None | Unset): When a create chose its provider. Null until then.
        vendor_copies_may_remain (list[str] | Unset): Providers where a copy may still exist after a delete.
    """

    id: str
    name: str
    status: str
    created_at: datetime.datetime
    project_id: str | Unset = UNSET
    provider: None | str | Unset = UNSET
    provider_key: None | str | Unset = UNSET
    bound_at: datetime.datetime | None | Unset = UNSET
    vendor_copies_may_remain: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        status = self.status

        created_at = self.created_at.isoformat()

        project_id = self.project_id

        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        else:
            provider = self.provider

        provider_key: None | str | Unset
        if isinstance(self.provider_key, Unset):
            provider_key = UNSET
        else:
            provider_key = self.provider_key

        bound_at: None | str | Unset
        if isinstance(self.bound_at, Unset):
            bound_at = UNSET
        elif isinstance(self.bound_at, datetime.datetime):
            bound_at = self.bound_at.isoformat()
        else:
            bound_at = self.bound_at

        vendor_copies_may_remain: list[str] | Unset = UNSET
        if not isinstance(self.vendor_copies_may_remain, Unset):
            vendor_copies_may_remain = self.vendor_copies_may_remain

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "status": status,
                "created_at": created_at,
            }
        )
        if project_id is not UNSET:
            field_dict["project_id"] = project_id
        if provider is not UNSET:
            field_dict["provider"] = provider
        if provider_key is not UNSET:
            field_dict["provider_key"] = provider_key
        if bound_at is not UNSET:
            field_dict["bound_at"] = bound_at
        if vendor_copies_may_remain is not UNSET:
            field_dict["vendor_copies_may_remain"] = vendor_copies_may_remain

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        status = d.pop("status")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        project_id = d.pop("project_id", UNSET)

        def _parse_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider = _parse_provider(d.pop("provider", UNSET))

        def _parse_provider_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_key = _parse_provider_key(d.pop("provider_key", UNSET))

        def _parse_bound_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bound_at_type_0 = datetime.datetime.fromisoformat(data)

                return bound_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        bound_at = _parse_bound_at(d.pop("bound_at", UNSET))

        vendor_copies_may_remain = cast(list[str], d.pop("vendor_copies_may_remain", UNSET))

        volume = cls(
            id=id,
            name=name,
            status=status,
            created_at=created_at,
            project_id=project_id,
            provider=provider,
            provider_key=provider_key,
            bound_at=bound_at,
            vendor_copies_may_remain=vendor_copies_may_remain,
        )

        volume.additional_properties = d
        return volume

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
