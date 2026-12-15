from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ci_provider_policy_mode import CIProviderPolicyMode
from ..models.ci_provider_policy_sort import CIProviderPolicySort
from ..types import UNSET, Unset

T = TypeVar("T", bound="CIProviderPolicy")


@_attrs_define
class CIProviderPolicy:
    """
    Attributes:
        mode (CIProviderPolicyMode | Unset): How Meadow selects qualifying Docker machine providers.
        order (list[str] | Unset):
        only (list[str] | Unset):
        ignore (list[str] | Unset):
        sort (CIProviderPolicySort | Unset):
        allow_reserved_lease (bool | Unset): Explicitly allow 24-hour reserved macOS leases alongside per-second macOS
            providers.
    """

    mode: CIProviderPolicyMode | Unset = UNSET
    order: list[str] | Unset = UNSET
    only: list[str] | Unset = UNSET
    ignore: list[str] | Unset = UNSET
    sort: CIProviderPolicySort | Unset = UNSET
    allow_reserved_lease: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        order: list[str] | Unset = UNSET
        if not isinstance(self.order, Unset):
            order = self.order

        only: list[str] | Unset = UNSET
        if not isinstance(self.only, Unset):
            only = self.only

        ignore: list[str] | Unset = UNSET
        if not isinstance(self.ignore, Unset):
            ignore = self.ignore

        sort: str | Unset = UNSET
        if not isinstance(self.sort, Unset):
            sort = self.sort.value

        allow_reserved_lease = self.allow_reserved_lease

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mode is not UNSET:
            field_dict["mode"] = mode
        if order is not UNSET:
            field_dict["order"] = order
        if only is not UNSET:
            field_dict["only"] = only
        if ignore is not UNSET:
            field_dict["ignore"] = ignore
        if sort is not UNSET:
            field_dict["sort"] = sort
        if allow_reserved_lease is not UNSET:
            field_dict["allow_reserved_lease"] = allow_reserved_lease

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _mode = d.pop("mode", UNSET)
        mode: CIProviderPolicyMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = CIProviderPolicyMode(_mode)

        order = cast(list[str], d.pop("order", UNSET))

        only = cast(list[str], d.pop("only", UNSET))

        ignore = cast(list[str], d.pop("ignore", UNSET))

        _sort = d.pop("sort", UNSET)
        sort: CIProviderPolicySort | Unset
        if isinstance(_sort, Unset):
            sort = UNSET
        else:
            sort = CIProviderPolicySort(_sort)

        allow_reserved_lease = d.pop("allow_reserved_lease", UNSET)

        ci_provider_policy = cls(
            mode=mode,
            order=order,
            only=only,
            ignore=ignore,
            sort=sort,
            allow_reserved_lease=allow_reserved_lease,
        )

        ci_provider_policy.additional_properties = d
        return ci_provider_policy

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
