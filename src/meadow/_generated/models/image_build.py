from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.image_build_provider import ImageBuildProvider
from ..models.image_build_status import ImageBuildStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ImageBuild")


@_attrs_define
class ImageBuild:
    """The build of one image on one provider.

    Attributes:
        provider (ImageBuildProvider): The provider this build is for.
        status (ImageBuildStatus): `building` until the provider finishes. `ready` means sandboxes can start from it on
            this provider. `failed` carries the reason in `error`.
        provider_image_ref (None | str | Unset): The provider's own id for the built image (a Daytona snapshot or a
            Modal image). Null until the provider assigns one.
        error (None | str | Unset): Why the build failed. Null otherwise.
        started_at (datetime.datetime | Unset): When the build started.
        finished_at (datetime.datetime | None | Unset): When the build became `ready` or `failed`. Null while building.
        registered (bool | Unset): True when this build names an image registered with `builds`, which Meadow did not
            make and never deletes at the provider.
    """

    provider: ImageBuildProvider
    status: ImageBuildStatus
    provider_image_ref: None | str | Unset = UNSET
    error: None | str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    finished_at: datetime.datetime | None | Unset = UNSET
    registered: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        status = self.status.value

        provider_image_ref: None | str | Unset
        if isinstance(self.provider_image_ref, Unset):
            provider_image_ref = UNSET
        else:
            provider_image_ref = self.provider_image_ref

        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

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

        registered = self.registered

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "status": status,
            }
        )
        if provider_image_ref is not UNSET:
            field_dict["provider_image_ref"] = provider_image_ref
        if error is not UNSET:
            field_dict["error"] = error
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if registered is not UNSET:
            field_dict["registered"] = registered

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = ImageBuildProvider(d.pop("provider"))

        status = ImageBuildStatus(d.pop("status"))

        def _parse_provider_image_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_image_ref = _parse_provider_image_ref(d.pop("provider_image_ref", UNSET))

        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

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

        registered = d.pop("registered", UNSET)

        image_build = cls(
            provider=provider,
            status=status,
            provider_image_ref=provider_image_ref,
            error=error,
            started_at=started_at,
            finished_at=finished_at,
            registered=registered,
        )

        image_build.additional_properties = d
        return image_build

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
