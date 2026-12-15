from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_fork_create_labels import MachineForkCreateLabels
    from ..models.resources_change import ResourcesChange
    from ..models.volume_mount import VolumeMount


T = TypeVar("T", bound="MachineForkCreate")


@_attrs_define
class MachineForkCreate:
    """The body of `POST /v1/machines/{machine_id}/fork`. Every field is optional. Unknown fields return 400.

    Attributes:
        count (int | Unset): How many forks to make. Default: 1.
        name (str | Unset): The name of every fork. Forks have no name when it is left out.
        labels (MachineForkCreateLabels | Unset): Labels added to the source's on every fork. A key here wins over the
            source's. `forked_from` is always the source's id. At most 50 labels. A key is 1 to 63 letters, digits,
            underscores, dots and hyphens, starting with a letter or digit. A value is at most 256 bytes of UTF-8 with no
            control characters. A provider may take fewer. The limits apply to the fork's labels after they are added.
        volumes (list[VolumeMount] | Unset): Volumes to mount on every fork, as on `POST /v1/machines`. The source's
            volumes
            are not mounted unless you name them here. A volume the provider cannot mount on
            two machines at once makes the forks fail.
        resources (ResourcesChange | Unset): A new size for a machine. Send at least one field; a field left out keeps
            the
            machine's value. The units are those of `Resources`. A GPU cannot change.
        no_env (bool | Unset): When true, permanently isolate every fork from owner env vars, secret
            files, GitHub access, agent sign-ins, and repo setup scripts. Once true,
            this persists forever across later resumes and forks. Behind the
            `sandbox-machine-environments` feature flag.
        ttl_seconds (int | Unset): Explicit lifetime in seconds for every fork. When `sandbox-machine-environments`
            is enabled and `ttl_seconds` is omitted, forks default to 3600 seconds
            (1 hour) and never copy `always_on` from the source. Behind the
            `sandbox-machine-environments` feature flag.
        no_auto_stop (bool | Unset): When true, request an always-on fork where allowed by spend and project
            policy. Mutually exclusive with `ttl_seconds`. Behind the
            `sandbox-machine-environments` feature flag.
    """

    count: int | Unset = 1
    name: str | Unset = UNSET
    labels: MachineForkCreateLabels | Unset = UNSET
    volumes: list[VolumeMount] | Unset = UNSET
    resources: ResourcesChange | Unset = UNSET
    no_env: bool | Unset = UNSET
    ttl_seconds: int | Unset = UNSET
    no_auto_stop: bool | Unset = UNSET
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

        no_env = self.no_env

        ttl_seconds = self.ttl_seconds

        no_auto_stop = self.no_auto_stop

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
        if no_env is not UNSET:
            field_dict["no_env"] = no_env
        if ttl_seconds is not UNSET:
            field_dict["ttl_seconds"] = ttl_seconds
        if no_auto_stop is not UNSET:
            field_dict["no_auto_stop"] = no_auto_stop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_fork_create_labels import MachineForkCreateLabels  # noqa: PLC0415
        from ..models.resources_change import ResourcesChange  # noqa: PLC0415
        from ..models.volume_mount import VolumeMount  # noqa: PLC0415

        d = dict(src_dict)
        count = d.pop("count", UNSET)

        name = d.pop("name", UNSET)

        _labels = d.pop("labels", UNSET)
        labels: MachineForkCreateLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = MachineForkCreateLabels.from_dict(_labels)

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

        no_env = d.pop("no_env", UNSET)

        ttl_seconds = d.pop("ttl_seconds", UNSET)

        no_auto_stop = d.pop("no_auto_stop", UNSET)

        machine_fork_create = cls(
            count=count,
            name=name,
            labels=labels,
            volumes=volumes,
            resources=resources,
            no_env=no_env,
            ttl_seconds=ttl_seconds,
            no_auto_stop=no_auto_stop,
        )

        machine_fork_create.additional_properties = d
        return machine_fork_create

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
