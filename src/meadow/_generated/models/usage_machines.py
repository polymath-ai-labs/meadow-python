from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.usage_machine_gpu import UsageMachineGpu
    from ..models.usage_machine_provider import UsageMachineProvider
    from ..models.usage_machines_by_state import UsageMachinesByState


T = TypeVar("T", bound="UsageMachines")


@_attrs_define
class UsageMachines:
    """Machine figures for the range.

    Attributes:
        by_state (UsageMachinesByState): Machines that existed in the range, by their status now: `creating`, `running`,
            `terminating`, `terminated` or `failed`. Example: {'running': 1, 'terminated': 2}.
        by_provider (list[UsageMachineProvider]):
        by_gpu (list[UsageMachineGpu]): Empty when no machine had a GPU.
    """

    by_state: UsageMachinesByState
    by_provider: list[UsageMachineProvider]
    by_gpu: list[UsageMachineGpu]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        by_state = self.by_state.to_dict()

        by_provider = []
        for by_provider_item_data in self.by_provider:
            by_provider_item = by_provider_item_data.to_dict()
            by_provider.append(by_provider_item)

        by_gpu = []
        for by_gpu_item_data in self.by_gpu:
            by_gpu_item = by_gpu_item_data.to_dict()
            by_gpu.append(by_gpu_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "by_state": by_state,
                "by_provider": by_provider,
                "by_gpu": by_gpu,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_machine_gpu import UsageMachineGpu  # noqa: PLC0415
        from ..models.usage_machine_provider import UsageMachineProvider  # noqa: PLC0415
        from ..models.usage_machines_by_state import UsageMachinesByState  # noqa: PLC0415

        d = dict(src_dict)
        by_state = UsageMachinesByState.from_dict(d.pop("by_state"))

        by_provider = []
        _by_provider = d.pop("by_provider")
        for by_provider_item_data in _by_provider:
            by_provider_item = UsageMachineProvider.from_dict(by_provider_item_data)

            by_provider.append(by_provider_item)

        by_gpu = []
        _by_gpu = d.pop("by_gpu")
        for by_gpu_item_data in _by_gpu:
            by_gpu_item = UsageMachineGpu.from_dict(by_gpu_item_data)

            by_gpu.append(by_gpu_item)

        usage_machines = cls(
            by_state=by_state,
            by_provider=by_provider,
            by_gpu=by_gpu,
        )

        usage_machines.additional_properties = d
        return usage_machines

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
