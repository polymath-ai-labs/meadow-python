from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sandbox_sidecar_hold import SandboxSidecarHold
    from ..models.sandbox_sidecar_network import SandboxSidecarNetwork


T = TypeVar("T", bound="SandboxSidecarCreate")


@_attrs_define
class SandboxSidecarCreate:
    """
    Attributes:
        name (str): The sidecar's name within the sandbox, unique, and not `main`.
        image (str): A registry reference. A Meadow image id is not supported for sidecars yet.
        command (list[str] | Unset): The command the sidecar runs. Left out runs the image's own. Meadow keeps it only
            until the sidecar starts.
        hold (SandboxSidecarHold | Unset): The size Meadow holds spend for, for one sidecar, at Modal's list rate on top
            of
            the main container, for the sandbox's whole lifetime, until a Modal bill shows
            how Modal charges sidecars. Modal takes no CPU or memory request for a sidecar,
            so this is no limit, except on the `vm` runtime, where `memory_mb` is what the
            sidecar takes from the sandbox's own `memory_mb`.
        network (SandboxSidecarNetwork | Unset): A sidecar's egress rules: `block_all`, or allow lists that fit inside
            the
            sandbox's own `network`. Each host name must be one of the sandbox's or sit under
            one of its wildcards, and each range inside one of its ranges. A sidecar's egress
            is never open. Every sidecar can reach the main container.
        provider_secrets (list[str] | Unset): Names of Modal Secrets to add to the sidecar's environment. Each must be
            in the provider key's `allowed_provider_secrets`.
    """

    name: str
    image: str
    command: list[str] | Unset = UNSET
    hold: SandboxSidecarHold | Unset = UNSET
    network: SandboxSidecarNetwork | Unset = UNSET
    provider_secrets: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        image = self.image

        command: list[str] | Unset = UNSET
        if not isinstance(self.command, Unset):
            command = self.command

        hold: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hold, Unset):
            hold = self.hold.to_dict()

        network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.to_dict()

        provider_secrets: list[str] | Unset = UNSET
        if not isinstance(self.provider_secrets, Unset):
            provider_secrets = self.provider_secrets

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "image": image,
            }
        )
        if command is not UNSET:
            field_dict["command"] = command
        if hold is not UNSET:
            field_dict["hold"] = hold
        if network is not UNSET:
            field_dict["network"] = network
        if provider_secrets is not UNSET:
            field_dict["provider_secrets"] = provider_secrets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_sidecar_hold import SandboxSidecarHold  # noqa: PLC0415
        from ..models.sandbox_sidecar_network import SandboxSidecarNetwork  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        image = d.pop("image")

        command = cast(list[str], d.pop("command", UNSET))

        _hold = d.pop("hold", UNSET)
        hold: SandboxSidecarHold | Unset
        if isinstance(_hold, Unset):
            hold = UNSET
        else:
            hold = SandboxSidecarHold.from_dict(_hold)

        _network = d.pop("network", UNSET)
        network: SandboxSidecarNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = SandboxSidecarNetwork.from_dict(_network)

        provider_secrets = cast(list[str], d.pop("provider_secrets", UNSET))

        sandbox_sidecar_create = cls(
            name=name,
            image=image,
            command=command,
            hold=hold,
            network=network,
            provider_secrets=provider_secrets,
        )

        sandbox_sidecar_create.additional_properties = d
        return sandbox_sidecar_create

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
