from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_route_object import SandboxRouteObject
from ..models.sandbox_route_route_source import SandboxRouteRouteSource
from ..models.sandbox_route_sort import SandboxRouteSort
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sandbox_route_candidate import SandboxRouteCandidate
    from ..models.sandbox_route_exclusion import SandboxRouteExclusion


T = TypeVar("T", bound="SandboxRoute")


@_attrs_define
class SandboxRoute:
    """Where a create with the given body would go now. Returned by `POST /v1/sandboxes/route`.

    Attributes:
        object_ (SandboxRouteObject):
        route_source (SandboxRouteRouteSource): Where the order came from, as in the `sandbox_route_decided` log line.
            `request_sort` and `project_sort` mean `sort` on the request or on the project ordered it.
        order_configured (bool): True when the order came from `provider.order` or the project's
            `routing.sandboxes.order`. Such a route is tried as written unless its first provider is open on a hard signal.
        allow_fallbacks (bool):
        candidates (list[SandboxRouteCandidate]): The providers a create would try, in that order.
        excluded (list[SandboxRouteExclusion]): Providers of the route that a create would not try.
        sort (SandboxRouteSort | Unset): The `sort` that ordered the route. Left out when no sort applied, which
            includes a sort sent with an order: the order wins.
    """

    object_: SandboxRouteObject
    route_source: SandboxRouteRouteSource
    order_configured: bool
    allow_fallbacks: bool
    candidates: list[SandboxRouteCandidate]
    excluded: list[SandboxRouteExclusion]
    sort: SandboxRouteSort | Unset = UNSET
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_route_candidate import SandboxRouteCandidate  # noqa: PLC0415
        from ..models.sandbox_route_exclusion import SandboxRouteExclusion  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SandboxRouteObject(d.pop("object"))

        route_source = SandboxRouteRouteSource(d.pop("route_source"))

        order_configured = d.pop("order_configured")

        allow_fallbacks = d.pop("allow_fallbacks")

        candidates = []
        _candidates = d.pop("candidates")
        for candidates_item_data in _candidates:
            candidates_item = SandboxRouteCandidate.from_dict(candidates_item_data)

            candidates.append(candidates_item)

        excluded = []
        _excluded = d.pop("excluded")
        for excluded_item_data in _excluded:
            excluded_item = SandboxRouteExclusion.from_dict(excluded_item_data)

            excluded.append(excluded_item)

        _sort = d.pop("sort", UNSET)
        sort: SandboxRouteSort | Unset
        if isinstance(_sort, Unset):
            sort = UNSET
        else:
            sort = SandboxRouteSort(_sort)

        sandbox_route = cls(
            object_=object_,
            route_source=route_source,
            order_configured=order_configured,
            allow_fallbacks=allow_fallbacks,
            candidates=candidates,
            excluded=excluded,
            sort=sort,
        )

        sandbox_route.additional_properties = d
        return sandbox_route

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
