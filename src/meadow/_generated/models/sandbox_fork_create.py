from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resources_change import ResourcesChange
    from ..models.sandbox_fork_create_labels import SandboxForkCreateLabels
    from ..models.volume_mount import VolumeMount


T = TypeVar("T", bound="SandboxForkCreate")


@_attrs_define
class SandboxForkCreate:
    """The body of `POST /v1/sandboxes/{sandbox_id}/fork`. Every field is optional. Unknown fields return 400.

    Attributes:
        count (int | Unset): How many forks to make. Default: 1.
        name (str | Unset): The name of every fork. Forks have no name when it is left out.
        labels (SandboxForkCreateLabels | Unset): Labels added to the source's on every fork. A key here wins over the
            source's. `forked_from` is always the source's id. At most 50 labels. A key is 1 to 63 letters, digits,
            underscores, dots and hyphens, starting with a letter or digit. A value is at most 256 bytes of UTF-8 with no
            control characters. A provider may take fewer. The limits apply to the fork's labels after they are added.
        volumes (list[VolumeMount] | Unset): Volumes to mount on every fork, as on `POST /v1/sandboxes`. The source's
            volumes
            are not mounted unless you name them here. A volume the provider cannot mount on
            two sandboxes at once makes the forks fail.
        resources (ResourcesChange | Unset): A new size for a sandbox. Send at least one field; a field left out keeps
            the
            sandbox's value. The units are those of `Resources`. A GPU cannot change.
    """

    count: int | Unset = 1
    name: str | Unset = UNSET
    labels: SandboxForkCreateLabels | Unset = UNSET
    volumes: list[VolumeMount] | Unset = UNSET
    resources: ResourcesChange | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        count = self.count

        name = self.name

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        volumes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.volumes, Unset):
            volumes = []
            for volumes_item_data in self.volumes:
                volumes_item = volumes_item_data.to_dict()
                volumes.append(volumes_item)

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if count is not UNSET:
            field_dict["count"] = count
        if name is not UNSET:
            field_dict["name"] = name
        if labels is not UNSET:
            field_dict["labels"] = labels
        if volumes is not UNSET:
            field_dict["volumes"] = volumes
        if resources is not UNSET:
            field_dict["resources"] = resources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resources_change import ResourcesChange  # noqa: PLC0415
        from ..models.sandbox_fork_create_labels import SandboxForkCreateLabels  # noqa: PLC0415
        from ..models.volume_mount import VolumeMount  # noqa: PLC0415

        d = dict(src_dict)
        count = d.pop("count", UNSET)

        name = d.pop("name", UNSET)

        _labels = d.pop("labels", UNSET)
        labels: SandboxForkCreateLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = SandboxForkCreateLabels.from_dict(_labels)

        _volumes = d.pop("volumes", UNSET)
        volumes: list[VolumeMount] | Unset = UNSET
        if _volumes is not UNSET:
            volumes = []
            for volumes_item_data in _volumes:
                volumes_item = VolumeMount.from_dict(volumes_item_data)

                volumes.append(volumes_item)

        _resources = d.pop("resources", UNSET)
        resources: ResourcesChange | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = ResourcesChange.from_dict(_resources)

        sandbox_fork_create = cls(
            count=count,
            name=name,
            labels=labels,
            volumes=volumes,
            resources=resources,
        )

        sandbox_fork_create.additional_properties = d
        return sandbox_fork_create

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
