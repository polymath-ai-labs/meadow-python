from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.image_create_build_on_item import ImageCreateBuildOnItem
from ..models.image_create_preset import ImageCreatePreset
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.image_registration import ImageRegistration
    from ..models.registry_auth import RegistryAuth


T = TypeVar("T", bound="ImageCreate")


@_attrs_define
class ImageCreate:
    """Exactly one of `dockerfile` (build), `preset` (worker recipe), and `builds` (register) is required.

    Attributes:
        name (str | Unset): A label for people. Not part of the image identity. Must not be empty when sent.
        dockerfile (str | Unset): The Dockerfile text, at most 512 KiB. Not a path. Cannot be combined with `preset` or
            `builds`.
        preset (ImageCreatePreset | Unset): Both names select the same Ubuntu 24.04 build recipe for Linux on amd64.
            Omit `dockerfile`, `build_context_id`, and `builds`.
        with_agents (list[str] | Unset): Agent installation is unavailable. Omit this field with `builds`.
        with_docker (bool | Unset): Install Docker without starting the daemon. Use a worker preset or one
            `FROM ubuntu:24.04` stage with a literal user. Omit this field with `builds`.
        build_context_id (str | Unset): Local files for the build, from `POST /v1/build-contexts`. Without it, `COPY` of
            local files fails.
        registry_auth (RegistryAuth | Unset): Login for a private registry image. On `POST /v1/machines` it needs
            `image`, and
            cannot be combined with `image_id` or a Meadow image id in `image`. On
            `POST /v1/images` it is the login for the Dockerfile's base image.

            Meadow passes the login to the provider for this create or build only and never
            stores it after that. While the create or build is queued, it is kept encrypted
            and erased when it ends, whether it succeeded or failed. It is never returned,
            logged or kept with an `Idempotency-Key`.

            `type` picks the form:

            - `basic` (the default): `username` and `password`. E2B and Modal.
            - `aws_ecr`: `aws_access_key_id`, `aws_secret_access_key` and `aws_region`, for
              a private Amazon ECR image. E2B and Modal.
            - `gcp_artifact`: `gcp_service_account_json`, for a Google Artifact Registry or
              Container Registry image. E2B and Modal.

            `aws_ecr` and `gcp_artifact` answer 403 `feature_disabled` while the
            `sandbox-registry-auth` feature is off for the account. A provider that does
            not take the form is skipped. Daytona takes no `registry_auth` and is skipped:
            it pulls private images only through registries added to the Daytona
            organization, which every create in the organization can use. Add the
            registry there and send no `registry_auth`.
        rebuild (bool | Unset): Build again even when an image with these inputs exists. The `id` stays the same.
            The previous build's provider image is removed, unless a machine created with this
            `image_id` is still live.
             Default: False.
        build_on (list[ImageCreateBuildOnItem] | Unset): Providers to build on now. Default is every provider in the
            project's machine
            order that the account has a key for. Returns 403 on a locked project.
        builds (list[ImageRegistration] | Unset): Register images that already exist at the providers, in place of
            `dockerfile`. One entry per provider. Each provider must have a usable key in
            the project and be allowed for the API key. Returns 403 on a locked project,
            as `build_on` does.
        has_desktop (bool | Unset): Whether this image includes a graphical desktop (VNC/computer-use). Not part of
            the image identity. When omitted, Meadow sets `has_desktop` to `true` if the
            Dockerfile `FROM` line or a registered `provider_image_ref` uses a known desktop
            base image (`daytonaio/sandbox`, `blaxel/xfce-vnc`, `blaxel/cua-xfce`,
            `e2b/desktop`), and `false` otherwise. Send `true` or `false` explicitly to
            override detection.
    """

    name: str | Unset = UNSET
    dockerfile: str | Unset = UNSET
    preset: ImageCreatePreset | Unset = UNSET
    with_agents: list[str] | Unset = UNSET
    with_docker: bool | Unset = UNSET
    build_context_id: str | Unset = UNSET
    registry_auth: RegistryAuth | Unset = UNSET
    rebuild: bool | Unset = False
    build_on: list[ImageCreateBuildOnItem] | Unset = UNSET
    builds: list[ImageRegistration] | Unset = UNSET
    has_desktop: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        dockerfile = self.dockerfile

        preset: str | Unset = UNSET
        if not isinstance(self.preset, Unset):
            preset = self.preset.value

        with_agents: list[str] | Unset = UNSET
        if not isinstance(self.with_agents, Unset):
            with_agents = self.with_agents

        with_docker = self.with_docker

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

        builds: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.builds, Unset):
            builds = []
            for builds_item_data in self.builds:
                builds_item = builds_item_data.to_dict()
                builds.append(builds_item)

        has_desktop = self.has_desktop

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if dockerfile is not UNSET:
            field_dict["dockerfile"] = dockerfile
        if preset is not UNSET:
            field_dict["preset"] = preset
        if with_agents is not UNSET:
            field_dict["with_agents"] = with_agents
        if with_docker is not UNSET:
            field_dict["with_docker"] = with_docker
        if build_context_id is not UNSET:
            field_dict["build_context_id"] = build_context_id
        if registry_auth is not UNSET:
            field_dict["registry_auth"] = registry_auth
        if rebuild is not UNSET:
            field_dict["rebuild"] = rebuild
        if build_on is not UNSET:
            field_dict["build_on"] = build_on
        if builds is not UNSET:
            field_dict["builds"] = builds
        if has_desktop is not UNSET:
            field_dict["has_desktop"] = has_desktop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.image_registration import ImageRegistration  # noqa: PLC0415
        from ..models.registry_auth import RegistryAuth  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        dockerfile = d.pop("dockerfile", UNSET)

        _preset = d.pop("preset", UNSET)
        preset: ImageCreatePreset | Unset
        if isinstance(_preset, Unset):
            preset = UNSET
        else:
            preset = ImageCreatePreset(_preset)

        with_agents = cast(list[str], d.pop("with_agents", UNSET))

        with_docker = d.pop("with_docker", UNSET)

        build_context_id = d.pop("build_context_id", UNSET)

        _registry_auth = d.pop("registry_auth", UNSET)
        registry_auth: RegistryAuth | Unset
        if isinstance(_registry_auth, Unset):
            registry_auth = UNSET
        else:
            registry_auth = RegistryAuth.from_dict(_registry_auth)

        rebuild = d.pop("rebuild", UNSET)

        _build_on = d.pop("build_on", UNSET)
        build_on: list[ImageCreateBuildOnItem] | Unset = UNSET
        if _build_on is not UNSET:
            build_on = []
            for build_on_item_data in _build_on:
                build_on_item = ImageCreateBuildOnItem(build_on_item_data)

                build_on.append(build_on_item)

        _builds = d.pop("builds", UNSET)
        builds: list[ImageRegistration] | Unset = UNSET
        if _builds is not UNSET:
            builds = []
            for builds_item_data in _builds:
                builds_item = ImageRegistration.from_dict(builds_item_data)

                builds.append(builds_item)

        has_desktop = d.pop("has_desktop", UNSET)

        image_create = cls(
            name=name,
            dockerfile=dockerfile,
            preset=preset,
            with_agents=with_agents,
            with_docker=with_docker,
            build_context_id=build_context_id,
            registry_auth=registry_auth,
            rebuild=rebuild,
            build_on=build_on,
            builds=builds,
            has_desktop=has_desktop,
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
