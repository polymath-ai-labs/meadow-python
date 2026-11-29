from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.usage_sandbox_gpu import UsageSandboxGpu
    from ..models.usage_sandbox_provider import UsageSandboxProvider
    from ..models.usage_sandboxes_by_state import UsageSandboxesByState


T = TypeVar("T", bound="UsageSandboxes")


@_attrs_define
class UsageSandboxes:
    """Sandbox figures for the range.

    Attributes:
        by_state (UsageSandboxesByState): Sandboxes that existed in the range, by their status now: `creating`,
            `running`, `terminating`, `terminated` or `failed`. Example: {'running': 1, 'terminated': 2}.
        by_provider (list[UsageSandboxProvider]):
        by_gpu (list[UsageSandboxGpu]): Empty when no sandbox had a GPU.
    """

    by_state: UsageSandboxesByState
    by_provider: list[UsageSandboxProvider]
    by_gpu: list[UsageSandboxGpu]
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
        from ..models.usage_sandbox_gpu import UsageSandboxGpu  # noqa: PLC0415
        from ..models.usage_sandbox_provider import UsageSandboxProvider  # noqa: PLC0415
        from ..models.usage_sandboxes_by_state import UsageSandboxesByState  # noqa: PLC0415

        d = dict(src_dict)
        by_state = UsageSandboxesByState.from_dict(d.pop("by_state"))

        by_provider = []
        _by_provider = d.pop("by_provider")
        for by_provider_item_data in _by_provider:
            by_provider_item = UsageSandboxProvider.from_dict(by_provider_item_data)

            by_provider.append(by_provider_item)

        by_gpu = []
        _by_gpu = d.pop("by_gpu")
        for by_gpu_item_data in _by_gpu:
            by_gpu_item = UsageSandboxGpu.from_dict(by_gpu_item_data)

            by_gpu.append(by_gpu_item)

        usage_sandboxes = cls(
            by_state=by_state,
            by_provider=by_provider,
            by_gpu=by_gpu,
        )

        usage_sandboxes.additional_properties = d
        return usage_sandboxes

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
