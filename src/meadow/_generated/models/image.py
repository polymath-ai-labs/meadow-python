from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.image_status import ImageStatus
from ..models.image_vendor_copies_may_remain_item import ImageVendorCopiesMayRemainItem
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.image_build import ImageBuild


T = TypeVar("T", bound="Image")


@_attrs_define
class Image:
    """
    Attributes:
        id (str): Pass as `image_id`, or as `image`, on `POST /v1/machines`. It is `img_` followed by 24 lowercase hex
            digits.
        builds (list[ImageBuild]): One entry per provider the image has been built on, or is building on.
        created_at (datetime.datetime): When the image was first created.
        project_id (str | Unset): The project the image belongs to.
        status (ImageStatus | Unset): - `active`: the image can be used.
            - `deleting`: `DELETE /v1/images/{image_id}` was called and a provider image is
              still being removed. A `deleting` image cannot start a machine. Posting the
              same Dockerfile again builds a new image with a new `id`.
            - `deleted`: shown only on an image with `vendor_copies_may_remain`, which
              stays readable. Any other deleted image returns 404.
        vendor_copies_may_remain (list[ImageVendorCopiesMayRemainItem] | Unset): Providers where Meadow stopped trying
            to delete its copy of this image, so a
            copy may still exist there. Absent when there are none. See
            `DELETE /v1/images/{image_id}`. An `active` image can carry it too: a rebuild
            removes the previous build's provider image under the same rule. Deleting such
            an image later returns 200, not 204, and it stays readable as `deleted`.
        name (None | str | Unset): The label given at create. Null when none was given.
        has_desktop (bool | Unset): True when this image is tagged or detected as supporting a graphical desktop
            (VNC/computer-use).
        sha256 (str | Unset): Hash of the Dockerfile text and build context, or of the registered references. Two images
            with the same hash in one project are the same image.
    """

    id: str
    builds: list[ImageBuild]
    created_at: datetime.datetime
    project_id: str | Unset = UNSET
    status: ImageStatus | Unset = UNSET
    vendor_copies_may_remain: list[ImageVendorCopiesMayRemainItem] | Unset = UNSET
    name: None | str | Unset = UNSET
    has_desktop: bool | Unset = UNSET
    sha256: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        builds = []
        for builds_item_data in self.builds:
            builds_item = builds_item_data.to_dict()
            builds.append(builds_item)

        created_at = self.created_at.isoformat()

        project_id = self.project_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        vendor_copies_may_remain: list[str] | Unset = UNSET
        if not isinstance(self.vendor_copies_may_remain, Unset):
            vendor_copies_may_remain = []
            for vendor_copies_may_remain_item_data in self.vendor_copies_may_remain:
                vendor_copies_may_remain_item = vendor_copies_may_remain_item_data.value
                vendor_copies_may_remain.append(vendor_copies_may_remain_item)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        has_desktop = self.has_desktop

        sha256 = self.sha256

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "builds": builds,
                "created_at": created_at,
            }
        )
        if project_id is not UNSET:
            field_dict["project_id"] = project_id
        if status is not UNSET:
            field_dict["status"] = status
        if vendor_copies_may_remain is not UNSET:
            field_dict["vendor_copies_may_remain"] = vendor_copies_may_remain
        if name is not UNSET:
            field_dict["name"] = name
        if has_desktop is not UNSET:
            field_dict["has_desktop"] = has_desktop
        if sha256 is not UNSET:
            field_dict["sha256"] = sha256

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.image_build import ImageBuild  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        builds = []
        _builds = d.pop("builds")
        for builds_item_data in _builds:
            builds_item = ImageBuild.from_dict(builds_item_data)

            builds.append(builds_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        project_id = d.pop("project_id", UNSET)

        _status = d.pop("status", UNSET)
        status: ImageStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ImageStatus(_status)

        _vendor_copies_may_remain = d.pop("vendor_copies_may_remain", UNSET)
        vendor_copies_may_remain: list[ImageVendorCopiesMayRemainItem] | Unset = UNSET
        if _vendor_copies_may_remain is not UNSET:
            vendor_copies_may_remain = []
            for vendor_copies_may_remain_item_data in _vendor_copies_may_remain:
                vendor_copies_may_remain_item = ImageVendorCopiesMayRemainItem(vendor_copies_may_remain_item_data)

                vendor_copies_may_remain.append(vendor_copies_may_remain_item)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        has_desktop = d.pop("has_desktop", UNSET)

        sha256 = d.pop("sha256", UNSET)

        image = cls(
            id=id,
            builds=builds,
            created_at=created_at,
            project_id=project_id,
            status=status,
            vendor_copies_may_remain=vendor_copies_may_remain,
            name=name,
            has_desktop=has_desktop,
            sha256=sha256,
        )

        image.additional_properties = d
        return image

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
