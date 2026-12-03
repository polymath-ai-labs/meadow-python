from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sandbox_routing_ignore_item import SandboxRoutingIgnoreItem
from ..models.sandbox_routing_sort import SandboxRoutingSort
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sandbox_routing_options import SandboxRoutingOptions


T = TypeVar("T", bound="SandboxRouting")


@_attrs_define
class SandboxRouting:
    """Which sandbox providers may host a sandbox, and in what order. Send it as
    `provider` on `POST /v1/sandboxes`, or store it on a project as
    `routing.sandboxes`. A field set on the request replaces the same field from the
    project. A provider that cannot meet the request (GPU type, lifetime, network
    rule, private registry) is skipped and recorded in `attempts` as `unsupported`.

        Attributes:
            order (list[str] | Unset): Providers to try, in this order. Default is the project's order, else
                `daytona` then `modal`. Providers not named are never tried, with or without
                `allow_fallbacks`. A named provider with no usable key is skipped. When no
                named provider has one, the create returns 422 `no_provider_key`.
            only (list[str] | Unset): Use only these providers.
            allow_fallbacks (bool | Unset): When false, only the first provider in the route that has a usable key is tried.
                Default: True.
            ignore (list[SandboxRoutingIgnoreItem] | Unset): Providers never to try, even when `order` or `only` names them.
                Each is listed
                in the route's `excluded` with reason `ignored`. A project's
                `routing.sandboxes` does not take it and returns 400.
            sort (SandboxRoutingSort | Unset): Order the providers by a measure instead of by `order`. The values are
                OpenRouter's (https://openrouter.ai/docs/guides/routing/provider-selection.md).

                - `price`: lowest hourly list price of the size asked for first, from the
                  price table `GET /v1/pricing` returns. A provider whose price is unknown
                  goes last.
                - `latency`: shortest median create time first, over this account's last 20
                  creates each provider served in the past 24 hours, as October does. A
                  provider with none goes last. A tie is broken by price.
                - `throughput`, OpenRouter's third value, has no meaning for a sandbox and returns 400.

                An `order` wins over `sort`: on the request, and on the project when the
                request sends neither. A request `sort` wins over the project's `order`.
                A sorted route is not a configured order: an open circuit breaker moves a
                provider to the end as it does on the automatic route.
            create_timeout_seconds (int | Unset): How long to wait on one provider before trying the next, in seconds. The
                vendor sandbox is created with a lifetime that covers this wait, so a value
                above 3600 returns 400. A build of `image_id` that has to run first counts
                toward it.

                When neither the request nor the project sets it, the last provider in the
                route gets 300 seconds and each earlier one gets 120 seconds from the moment
                Meadow asks the vendor, so a slow provider is left sooner. That shorter wait
                is used only when a later provider can take over: it accepts this request
                and is not marked `open` in `sandbox_health`. It is not used for a GPU
                sandbox. Set this field to wait the same time on every provider.
                 Default: 300.
            options (SandboxRoutingOptions | Unset): Vendor-specific settings, keyed by provider, for example
                `{"daytona": {"spot": true}}`. This is the only place vendor-specific
                settings appear. A provider's entry is ignored when another provider serves
                the request. On a request, the options for a provider replace the project's
                options for that provider.

                Meadow accepts a fixed set of keys for each provider and checks their types:

                - `daytona`: `spot`, `public`, `ephemeral`, `kvm` (booleans), `target`, `user`
                  (strings), `language` (`python`, `javascript`, or `typescript`).
                - `modal`: `cloud` (string), `regions` (array of strings), `runtime` (`gvisor`
                  or `vm`), `burst` (boolean). With `burst` true, `resources.cpu` and
                  `resources.memory_mb` are only reserved and the sandbox may use more, as
                  Modal's own default does. Left out or false, they are hard limits.

                Any other key returns 400, whichever provider would have served the request.
                The same check runs when a project is created or patched with
                `routing.sandboxes.options`, and that 400 names the project field. A setting
                that Meadow controls itself, such as the name, image, timeouts, or network
                rules, cannot be set here.
    """

    order: list[str] | Unset = UNSET
    only: list[str] | Unset = UNSET
    allow_fallbacks: bool | Unset = True
    ignore: list[SandboxRoutingIgnoreItem] | Unset = UNSET
    sort: SandboxRoutingSort | Unset = UNSET
    create_timeout_seconds: int | Unset = 300
    options: SandboxRoutingOptions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        order: list[str] | Unset = UNSET
        if not isinstance(self.order, Unset):
            order = self.order

        only: list[str] | Unset = UNSET
        if not isinstance(self.only, Unset):
            only = self.only

        allow_fallbacks = self.allow_fallbacks

        ignore: list[str] | Unset = UNSET
        if not isinstance(self.ignore, Unset):
            ignore = []
            for ignore_item_data in self.ignore:
                ignore_item = ignore_item_data.value
                ignore.append(ignore_item)

        sort: str | Unset = UNSET
        if not isinstance(self.sort, Unset):
            sort = self.sort.value

        create_timeout_seconds = self.create_timeout_seconds

        options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = self.options.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if order is not UNSET:
            field_dict["order"] = order
        if only is not UNSET:
            field_dict["only"] = only
        if allow_fallbacks is not UNSET:
            field_dict["allow_fallbacks"] = allow_fallbacks
        if ignore is not UNSET:
            field_dict["ignore"] = ignore
        if sort is not UNSET:
            field_dict["sort"] = sort
        if create_timeout_seconds is not UNSET:
            field_dict["create_timeout_seconds"] = create_timeout_seconds
        if options is not UNSET:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_routing_options import SandboxRoutingOptions  # noqa: PLC0415

        d = dict(src_dict)
        order = cast(list[str], d.pop("order", UNSET))

        only = cast(list[str], d.pop("only", UNSET))

        allow_fallbacks = d.pop("allow_fallbacks", UNSET)

        _ignore = d.pop("ignore", UNSET)
        ignore: list[SandboxRoutingIgnoreItem] | Unset = UNSET
        if _ignore is not UNSET:
            ignore = []
            for ignore_item_data in _ignore:
                ignore_item = SandboxRoutingIgnoreItem(ignore_item_data)

                ignore.append(ignore_item)

        _sort = d.pop("sort", UNSET)
        sort: SandboxRoutingSort | Unset
        if isinstance(_sort, Unset):
            sort = UNSET
        else:
            sort = SandboxRoutingSort(_sort)

        create_timeout_seconds = d.pop("create_timeout_seconds", UNSET)

        _options = d.pop("options", UNSET)
        options: SandboxRoutingOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = SandboxRoutingOptions.from_dict(_options)

        sandbox_routing = cls(
            order=order,
            only=only,
            allow_fallbacks=allow_fallbacks,
            ignore=ignore,
            sort=sort,
            create_timeout_seconds=create_timeout_seconds,
            options=options,
        )

        sandbox_routing.additional_properties = d
        return sandbox_routing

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
