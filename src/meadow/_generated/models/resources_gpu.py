from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourcesGpu")


@_attrs_define
class ResourcesGpu:
    """Ask for GPUs. Left out, the machine has none.

    Attributes:
        type_ (list[str] | Unset): GPU models in order of preference. Required and not empty when `gpu` is
            sent. A provider that offers none of them is skipped with an
            `unsupported` attempt. Names are matched without case, and `_` or a
            space counts as `-`. A name no provider offers returns 400.

            - Daytona offers `H100`, `H200`, `B200`, `B300`, `L40S`, `RTX-PRO-6000`,
              `RTX-4090`, `RTX-5090` and `MI355X`. It takes the first name with free
              capacity.
            - Lambda matches an on-demand instance by GPU type, count, architecture and resource minima. Clusters are
            excluded.
            - Beam accepts `H100` and `RTX-4090`. It sends the first supported
              type and the requested count, including on a named compute pool.
            - Modal offers `T4`, `L4`, `A10`, `A100`, `A100-40GB`, `A100-80GB`,
              `L40S`, `RTX-PRO-6000`, `H100`, `H200`, `B200`, `B200+` and `B300`. It
              takes the first name it offers and does not try the next one when that
              type has no capacity. Where the `sandbox-gpu-extras` feature flag is
              on, a list of more than one name is a fallback list: Modal gets every
              name and takes the first with capacity, a list with a name Modal does
              not offer skips Modal with an `unsupported` attempt, and the create
              holds the price of the dearest name in the list.

            A name may end in `!`, which means exactly this type, such as `H100!`.
            Modal may place a plain `H100` on an H200 and a plain `A100` on an 80 GB
            A100. With `!` it does not: `H100!` is sent to Modal as written and
            `A100!` is sent as `A100-40GB`. For every other type the mark changes
            nothing, because the providers already place exactly that type. Daytona
            has no such mark and gets the name without it. `B200+` means a B200 or
            a B300: Modal chooses, and Daytona takes whichever of the two has free
            capacity, B200 first. The machine returns the names as you wrote them.

            When the provider placed a different type than the first one asked for,
            the served attempt's `detail` says so.
        count (int | Unset): How many GPUs, at least 1. Default: 1.
    """

    type_: list[str] | Unset = UNSET
    count: int | Unset = 1
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        type_: list[str] | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if count is not UNSET:
            field_dict["count"] = count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = cast(list[str], d.pop("type", UNSET))

        count = d.pop("count", UNSET)

        resources_gpu = cls(
            type_=type_,
            count=count,
        )

        resources_gpu.additional_properties = d
        return resources_gpu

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
