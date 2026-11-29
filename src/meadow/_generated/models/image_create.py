from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.image_create_build_on_item import ImageCreateBuildOnItem
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.image_create_registry_auth import ImageCreateRegistryAuth


T = TypeVar("T", bound="ImageCreate")


@_attrs_define
class ImageCreate:
    """
    Attributes:
        dockerfile (str): The Dockerfile text, at most 512 KiB. Not a path.
        name (str | Unset): A label for people. Not part of the image identity. Must not be empty when sent.
        build_context_id (str | Unset): Local files for the build, from `POST /v1/build-contexts`. Without it, `COPY` of
            local files fails.
        registry_auth (ImageCreateRegistryAuth | Unset): Login for a private base image. Both fields are required when
            it is sent. Not supported on Daytona.
        rebuild (bool | Unset): Build again even when an image with these inputs exists. The `id` stays the same.
            The previous build's vendor image is removed, unless a sandbox created with this
            `image_id` is still live.
             Default: False.
        build_on (list[ImageCreateBuildOnItem] | Unset): Providers to build on now. Default is every provider in the
            project's sandbox
            order that the account has a key for. Returns 403 on a locked project.
    """

    dockerfile: str
    name: str | Unset = UNSET
    build_context_id: str | Unset = UNSET
    registry_auth: ImageCreateRegistryAuth | Unset = UNSET
    rebuild: bool | Unset = False
    build_on: list[ImageCreateBuildOnItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        dockerfile = self.dockerfile

        name = self.name

        build_context_id = self.build_context_id

        registry_auth: dict[str, Any] | Unset = UNSET
        if not isinstance(self.registry_auth, Unset):
            registry_auth = self.registry_auth.to_dict()

        rebuild = self.rebuild

        build_on: list[str] | Unset = UNSET
        if not isinstance(self.build_on, Unset):
            build_on = []
            for build_on_item_data in self.build_on:
                build_on_item = build_on_item_data.value
                build_on.append(build_on_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "dockerfile": dockerfile,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if build_context_id is not UNSET:
            field_dict["build_context_id"] = build_context_id
        if registry_auth is not UNSET:
            field_dict["registry_auth"] = registry_auth
        if rebuild is not UNSET:
            field_dict["rebuild"] = rebuild
        if build_on is not UNSET:
            field_dict["build_on"] = build_on

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.image_create_registry_auth import ImageCreateRegistryAuth  # noqa: PLC0415

        d = dict(src_dict)
        dockerfile = d.pop("dockerfile")

        name = d.pop("name", UNSET)

        build_context_id = d.pop("build_context_id", UNSET)

        _registry_auth = d.pop("registry_auth", UNSET)
        registry_auth: ImageCreateRegistryAuth | Unset
        if isinstance(_registry_auth, Unset):
            registry_auth = UNSET
        else:
            registry_auth = ImageCreateRegistryAuth.from_dict(_registry_auth)

        rebuild = d.pop("rebuild", UNSET)

        _build_on = d.pop("build_on", UNSET)
        build_on: list[ImageCreateBuildOnItem] | Unset = UNSET
        if _build_on is not UNSET:
            build_on = []
            for build_on_item_data in _build_on:
                build_on_item = ImageCreateBuildOnItem(build_on_item_data)

                build_on.append(build_on_item)

        image_create = cls(
            dockerfile=dockerfile,
            name=name,
            build_context_id=build_context_id,
            registry_auth=registry_auth,
            rebuild=rebuild,
            build_on=build_on,
        )

        image_create.additional_properties = d
        return image_create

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
