from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.machine_route_cost_tier import MachineRouteCostTier
from ..models.machine_route_object import MachineRouteObject
from ..models.machine_route_route_source import MachineRouteRouteSource
from ..models.machine_route_sort import MachineRouteSort
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine_route_candidate import MachineRouteCandidate
    from ..models.machine_route_exclusion import MachineRouteExclusion


T = TypeVar("T", bound="MachineRoute")


@_attrs_define
class MachineRoute:
    """Where a create with the given body would go now. Returned by `POST /v1/machines/route`.

    Attributes:
        object_ (MachineRouteObject):
        route_source (MachineRouteRouteSource): Where the order came from, as in the `sandbox_route_decided` log line.
            `request_sort` and `project_sort` mean `sort` on the request or on the project ordered it.
        order_configured (bool): True when the order came from `provider.order` or the project's
            `routing.machines.order`. Such a route is tried as written unless its first provider is open on a hard signal.
        allow_fallbacks (bool):
        candidates (list[MachineRouteCandidate]): The providers a create would try, in that order.
        excluded (list[MachineRouteExclusion]): Providers of the route that a create would not try.
        sort (MachineRouteSort | Unset): The `sort` that ordered the route. Left out when no sort applied, which
            includes a sort sent with an order: the order wins.
        cost_tier (MachineRouteCostTier | Unset): The `cost_tier` that ordered the route. Left out when no cost tier
            applied.
    """

    object_: MachineRouteObject
    route_source: MachineRouteRouteSource
    order_configured: bool
    allow_fallbacks: bool
    candidates: list[MachineRouteCandidate]
    excluded: list[MachineRouteExclusion]
    sort: MachineRouteSort | Unset = UNSET
    cost_tier: MachineRouteCostTier | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        route_source = self.route_source.value

        order_configured = self.order_configured

        allow_fallbacks = self.allow_fallbacks

        candidates = []
        for candidates_item_data in self.candidates:
            candidates_item = candidates_item_data.to_dict()
            candidates.append(candidates_item)

        excluded = []
        for excluded_item_data in self.excluded:
            excluded_item = excluded_item_data.to_dict()
            excluded.append(excluded_item)

        sort: str | Unset = UNSET
        if not isinstance(self.sort, Unset):
            sort = self.sort.value

        cost_tier: str | Unset = UNSET
        if not isinstance(self.cost_tier, Unset):
            cost_tier = self.cost_tier.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "route_source": route_source,
                "order_configured": order_configured,
                "allow_fallbacks": allow_fallbacks,
                "candidates": candidates,
                "excluded": excluded,
            }
        )
        if sort is not UNSET:
            field_dict["sort"] = sort
        if cost_tier is not UNSET:
            field_dict["cost_tier"] = cost_tier

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine_route_candidate import MachineRouteCandidate  # noqa: PLC0415
        from ..models.machine_route_exclusion import MachineRouteExclusion  # noqa: PLC0415

        d = dict(src_dict)
        object_ = MachineRouteObject(d.pop("object"))

        route_source = MachineRouteRouteSource(d.pop("route_source"))

        order_configured = d.pop("order_configured")

        allow_fallbacks = d.pop("allow_fallbacks")

        candidates = []
        _candidates = d.pop("candidates")
        for candidates_item_data in _candidates:
            candidates_item = MachineRouteCandidate.from_dict(candidates_item_data)

            candidates.append(candidates_item)

        excluded = []
        _excluded = d.pop("excluded")
        for excluded_item_data in _excluded:
            excluded_item = MachineRouteExclusion.from_dict(excluded_item_data)

            excluded.append(excluded_item)

        _sort = d.pop("sort", UNSET)
        sort: MachineRouteSort | Unset
        if isinstance(_sort, Unset):
            sort = UNSET
        else:
            sort = MachineRouteSort(_sort)

        _cost_tier = d.pop("cost_tier", UNSET)
        cost_tier: MachineRouteCostTier | Unset
        if isinstance(_cost_tier, Unset):
            cost_tier = UNSET
        else:
            cost_tier = MachineRouteCostTier(_cost_tier)

        machine_route = cls(
            object_=object_,
            route_source=route_source,
            order_configured=order_configured,
            allow_fallbacks=allow_fallbacks,
            candidates=candidates,
            excluded=excluded,
            sort=sort,
            cost_tier=cost_tier,
        )

        machine_route.additional_properties = d
        return machine_route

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
