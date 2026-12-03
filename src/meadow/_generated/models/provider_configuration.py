from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProviderConfiguration")


@_attrs_define
class ProviderConfiguration:
    """
    Attributes:
        isolation (str): How the sandbox is kept apart from others on the host: `container` (a
            container on a shared kernel), `gvisor` (a container under gVisor's user-space
            kernel) or `vm` (a virtual machine).
        os (list[str]): The operating systems it starts.
        gpus (list[str]): The GPU types it offers.
        max_timeout_seconds (int | None): The longest `timeout_seconds` it takes. Null means no limit.
        capabilities (list[str]): The capability names it has. See `capabilities` in `GET /v1/providers`.
    """

    isolation: str
    os: list[str]
    gpus: list[str]
    max_timeout_seconds: int | None
    capabilities: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        isolation = self.isolation

        os = self.os

        gpus = self.gpus

        max_timeout_seconds: int | None
        max_timeout_seconds = self.max_timeout_seconds

        capabilities = self.capabilities

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isolation": isolation,
                "os": os,
                "gpus": gpus,
                "max_timeout_seconds": max_timeout_seconds,
                "capabilities": capabilities,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        isolation = d.pop("isolation")

        os = cast(list[str], d.pop("os"))

        gpus = cast(list[str], d.pop("gpus"))

        def _parse_max_timeout_seconds(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_timeout_seconds = _parse_max_timeout_seconds(d.pop("max_timeout_seconds"))

        capabilities = cast(list[str], d.pop("capabilities"))

        provider_configuration = cls(
            isolation=isolation,
            os=os,
            gpus=gpus,
            max_timeout_seconds=max_timeout_seconds,
            capabilities=capabilities,
        )

        provider_configuration.additional_properties = d
        return provider_configuration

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
