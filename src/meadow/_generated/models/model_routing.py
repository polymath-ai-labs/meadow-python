from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.model_routing_sort_by import ModelRoutingSortBy
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_routing_max_price import ModelRoutingMaxPrice
    from ..models.model_routing_options import ModelRoutingOptions
    from ..models.model_routing_sort_options import ModelRoutingSortOptions


T = TypeVar("T", bound="ModelRouting")


@_attrs_define
class ModelRouting:
    """Which model providers may serve a request, and in what order. Send it as
    `provider` on a model request, or store it on a project as `routing.models`. The
    field names follow OpenRouter's `provider` object. A field set on the request
    replaces the same field from the project. Fields the request leaves out keep
    the project's value. Every entry must be a model provider, or one stored key
    of it written `provider:key`. A provider's keys are tried in their order
    (`GET /v1/provider-keys`), and a rate limit or an error before any output moves
    the call to the next key, as OpenRouter does with your keys. An unknown field
    returns 400 with `param` naming it, such as `provider.quantizations`: OpenRouter's
    `require_parameters`, `data_collection`, `enforce_distillable_text`,
    `quantizations`, `preferred_min_throughput` and `preferred_max_latency` are not
    supported yet at this level, and say why. Send OpenRouter's own preferences in
    `options.openrouter`.

        Attributes:
            order (list[str] | Unset): Providers to try first, in this order. An entry `provider:key` puts that key
                of the provider first among its keys. Providers not named are still tried
                afterwards, in the default order, unless `allow_fallbacks` is false. When
                neither the request nor the project sets it, Meadow uses the model's own
                provider, then hosts (`azure`, `bedrock`, `vertex`, `fireworks`, `wafer`, `munito`, `runanywhere`, `isoquant`,
                `openlake`, `arcee`, `dotwave`, `tinfoil`, `replicate`, `morph`, `sail`, `openrelay`), then
                gateways (`openrouter`, `meshapi`, `truefoundry`, `experientiallabs`, `morse`). Providers the account has no key
                for are skipped.

                With `allow_fallbacks` false, only the providers named here may serve the
                call, as on OpenRouter ("Setting `allow_fallbacks: false` with a
                `provider.order` list normally limits a request to the providers in that
                list", https://openrouter.ai/docs/guides/routing/private-endpoints.md).
                The first named provider that can serve the call is tried, and an entry
                `provider:key` keeps the call on that key. When none can, the call returns
                422 `no_provider_key` with `param` `provider.order`, and the message names
                each provider and why it cannot serve. A model id with a host prefix
                (`openrouter/`, `azure/`, `bedrock/`, `vertex/`, `fireworks/`, `wafer/`, `modalmodelapis/`, `munito/`,
                `runanywhere/`, `isoquant/`, `openlake/`, `meshapi/`, `arcee/`, `truefoundry/`, `experientiallabs/`, `dotwave/`,
                `morse/`, `tinfoil/`, `morph/`, `sail/`, `openrelay/`) is not
                restricted.
            only (list[str] | Unset): Use only these providers. Others are never tried. When the list names keys of
                a provider (`provider:key`) and not the provider alone, only those keys of it
                are used.
            ignore (list[str] | Unset): Never use these providers. An entry `provider:key` skips that key alone.
            allow_fallbacks (bool | Unset): When false, one provider is tried and the ids in `models` are not tried.
                With `order` set, that provider is the first one `order` names that can
                serve the call, and no provider outside `order` is used. Without `order`,
                it is the first provider of the route.
                 Default: True.
            sort (ModelRoutingSortBy | ModelRoutingSortOptions | Unset): Order the providers by list price, cheapest first,
                as OpenRouter's `sort`
                does (https://openrouter.ai/docs/guides/routing/provider-selection.md). Send
                `"price"`, or the object form `{"by": "price", "partition": "model"}`. The
                price of a provider is the sum of its input and output list prices per million
                tokens for the model, from `GET /v1/pricing`. A provider with no list price
                goes last. Ties keep the default order.

                `partition` `model` (the default) sorts each model's providers and keeps the
                ids in `models` after the first model. `none` sorts the providers of every
                model together, so a cheaper fallback model can go first.

                As on OpenRouter, `sort` applies when `order` is not set. An `order` on the
                request drops any `sort`. An `order` on the project drops the project's
                `sort`, and a `sort` on the request still applies.

                `throughput`, `latency` and `exacto` return 400 with `param`
                `provider.sort`: Meadow holds no throughput, latency or tool-quality figures.
                 Example: price.
            max_price (ModelRoutingMaxPrice | Unset): The highest list price a provider may charge for the model, in US
                dollars per
                million tokens, as OpenRouter's `max_price` does
                (https://openrouter.ai/docs/guides/routing/provider-selection.md#max-price).
                A provider above either cap is skipped, and so is a provider with no list
                price in `GET /v1/pricing` (OpenRouter's own provider among them), since
                Meadow cannot tell it is under the cap. It filters by unit price and does not
                cap what the whole call costs: use a key's `limit` for that.

                When no provider is left, the call returns 404 `no_provider_under_max_price`
                and no provider is called. OpenRouter's `request`, `image` and `audio` caps
                return 400 naming the field: Meadow has no such prices.
            options (ModelRoutingOptions | Unset): Preferences for one provider, on a model request only. A project's
                `routing.models` refuses it. While the `openrouter-routing-options` flag is
                off, `provider.options.openrouter` returns 400 with `param` `provider.options`.
                `provider.options.morse` needs no feature flag.
    """

    order: list[str] | Unset = UNSET
    only: list[str] | Unset = UNSET
    ignore: list[str] | Unset = UNSET
    allow_fallbacks: bool | Unset = True
    sort: ModelRoutingSortBy | ModelRoutingSortOptions | Unset = UNSET
    max_price: ModelRoutingMaxPrice | Unset = UNSET
    options: ModelRoutingOptions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        order: list[str] | Unset = UNSET
        if not isinstance(self.order, Unset):
            order = self.order

        only: list[str] | Unset = UNSET
        if not isinstance(self.only, Unset):
            only = self.only

        ignore: list[str] | Unset = UNSET
        if not isinstance(self.ignore, Unset):
            ignore = self.ignore

        allow_fallbacks = self.allow_fallbacks

        sort: dict[str, Any] | str | Unset
        if isinstance(self.sort, Unset):
            sort = UNSET
        elif isinstance(self.sort, ModelRoutingSortBy):
            sort = self.sort.value
        else:
            sort = self.sort.to_dict()

        max_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.max_price, Unset):
            max_price = self.max_price.to_dict()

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
        if ignore is not UNSET:
            field_dict["ignore"] = ignore
        if allow_fallbacks is not UNSET:
            field_dict["allow_fallbacks"] = allow_fallbacks
        if sort is not UNSET:
            field_dict["sort"] = sort
        if max_price is not UNSET:
            field_dict["max_price"] = max_price
        if options is not UNSET:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_routing_max_price import ModelRoutingMaxPrice  # noqa: PLC0415
        from ..models.model_routing_options import ModelRoutingOptions  # noqa: PLC0415
        from ..models.model_routing_sort_options import ModelRoutingSortOptions  # noqa: PLC0415

        d = dict(src_dict)
        order = cast(list[str], d.pop("order", UNSET))

        only = cast(list[str], d.pop("only", UNSET))

        ignore = cast(list[str], d.pop("ignore", UNSET))

        allow_fallbacks = d.pop("allow_fallbacks", UNSET)

        def _parse_sort(data: object) -> ModelRoutingSortBy | ModelRoutingSortOptions | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sort_type_0 = ModelRoutingSortBy(data)

                return sort_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            sort_type_1 = ModelRoutingSortOptions.from_dict(data)

            return sort_type_1

        sort = _parse_sort(d.pop("sort", UNSET))

        _max_price = d.pop("max_price", UNSET)
        max_price: ModelRoutingMaxPrice | Unset
        if isinstance(_max_price, Unset):
            max_price = UNSET
        else:
            max_price = ModelRoutingMaxPrice.from_dict(_max_price)

        _options = d.pop("options", UNSET)
        options: ModelRoutingOptions | Unset
        if isinstance(_options, Unset):
            options = UNSET
        else:
            options = ModelRoutingOptions.from_dict(_options)

        model_routing = cls(
            order=order,
            only=only,
            ignore=ignore,
            allow_fallbacks=allow_fallbacks,
            sort=sort,
            max_price=max_price,
            options=options,
        )

        model_routing.additional_properties = d
        return model_routing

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
