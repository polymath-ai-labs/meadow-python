from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.model_object import ModelObject
from ..models.model_price_source import ModelPriceSource
from ..models.model_source import ModelSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_pricing import ModelPricing
    from ..models.model_providers_item import ModelProvidersItem
    from ..models.model_thinking import ModelThinking


T = TypeVar("T", bound="Model")


@_attrs_define
class Model:
    """A model the calling key can use, and who can serve it.

    Attributes:
        id (str): The id to send as `model`.
        providers (list[ModelProvidersItem]): Providers that can serve it with the account's stored keys, in the default
            order Meadow would try them.
        object_ (ModelObject | Unset): Always `model`, as on OpenAI.
        created (int | Unset): Present so that an OpenAI SDK's `models.list()` can read the item. Meadow
            keeps no release dates, so it is always 0. Do not sort or filter by it.
        owned_by (str | Unset): The model's own provider, such as `anthropic`. For an id Meadow does not know,
            reached through a pinned id in `allowed_models`, it is the pinned provider.
        source (ModelSource | Unset): Only on `GET /v1/models`, while model lists from your provider keys are on
            for the account. `catalog`: a model in Meadow's own
            catalog. `provider_list`: a model only a stored key's own model list names.
            Its id is the provider's id, plain when one provider lists it, or pinned as
            `<provider>/<id>` when more than one does or the id holds a `/`.
        context_length (int | Unset): Only on `GET /v1/models`, while model lists from your provider keys are on for the
            account. The context window in tokens the provider's list gave, when it gave one.
        max_output_tokens (int | Unset): On `GET /v1/models/{model}`, and on `GET /v1/models` while model lists from
            your provider keys are on for the account.
            The largest output in tokens, from the catalog or the provider's list, when
            known. Left out when neither holds it.
        price_source (ModelPriceSource | Unset): Only on `GET /v1/models`, while model lists from your provider keys are
            on
            for the account. `meadow`: `pricing` is the lowest list
            price in Meadow's verified price table (`GET /v1/pricing`) among the model's
            providers: the row in effect today (by its `from` and `until`) for exactly the
            provider's model id, or for a provider alias Meadow's catalog declares, such as
            `claude-haiku-4-5` for `claude-haiku-4-5-20251001`. A row for a similar or
            shorter id never prices a model. `provider_reported`: `pricing` is the price the provider's own model
            list gave. Meadow has not checked it and never holds or bills by it.
            `unknown`: no price is known and `pricing` is absent.
        pricing (ModelPricing | Unset): Only on `GET /v1/models`, while model lists from your provider keys are on for
            the account. US dollars per million tokens, as decimal strings.
        spend_limit_callable (bool | Unset): Only on `GET /v1/models`, while model lists from your provider keys are on
            for the account. True when `price_source` is `meadow` and Meadow holds a
            verified price for every provider of the model that this project can call. A
            call under a key with a dollar `limit`, or under a budget with `hard_limit`,
            gets 403 `key_spend_price_unknown` when any provider in its route has no
            price, so where this is false send `provider.only` with priced providers,
            whatever `price_source` says. A model of a specialized route (one whose
            provider has a `route`) has no token price, so `price_source` is `unknown`
            and this is false: `operations` in `GET /v1/pricing` holds the route's price,
            and a dollar limit refuses a route with none there.
        thinking (ModelThinking | Unset): Only on `GET /v1/models/{model}`, for a Claude model. How it thinks, from
            Anthropic's model list.
        efforts (list[str] | Unset): Only on `GET /v1/models/{model}`, for a Claude model. The `output_config.effort`
            values it takes.
    """

    id: str
    providers: list[ModelProvidersItem]
    object_: ModelObject | Unset = UNSET
    created: int | Unset = UNSET
    owned_by: str | Unset = UNSET
    source: ModelSource | Unset = UNSET
    context_length: int | Unset = UNSET
    max_output_tokens: int | Unset = UNSET
    price_source: ModelPriceSource | Unset = UNSET
    pricing: ModelPricing | Unset = UNSET
    spend_limit_callable: bool | Unset = UNSET
    thinking: ModelThinking | Unset = UNSET
    efforts: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        providers = []
        for providers_item_data in self.providers:
            providers_item = providers_item_data.to_dict()
            providers.append(providers_item)

        object_: str | Unset = UNSET
        if not isinstance(self.object_, Unset):
            object_ = self.object_.value

        created = self.created

        owned_by = self.owned_by

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        context_length = self.context_length

        max_output_tokens = self.max_output_tokens

        price_source: str | Unset = UNSET
        if not isinstance(self.price_source, Unset):
            price_source = self.price_source.value

        pricing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pricing, Unset):
            pricing = self.pricing.to_dict()

        spend_limit_callable = self.spend_limit_callable

        thinking: dict[str, Any] | Unset = UNSET
        if not isinstance(self.thinking, Unset):
            thinking = self.thinking.to_dict()

        efforts: list[str] | Unset = UNSET
        if not isinstance(self.efforts, Unset):
            efforts = self.efforts

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "providers": providers,
            }
        )
        if object_ is not UNSET:
            field_dict["object"] = object_
        if created is not UNSET:
            field_dict["created"] = created
        if owned_by is not UNSET:
            field_dict["owned_by"] = owned_by
        if source is not UNSET:
            field_dict["source"] = source
        if context_length is not UNSET:
            field_dict["context_length"] = context_length
        if max_output_tokens is not UNSET:
            field_dict["max_output_tokens"] = max_output_tokens
        if price_source is not UNSET:
            field_dict["price_source"] = price_source
        if pricing is not UNSET:
            field_dict["pricing"] = pricing
        if spend_limit_callable is not UNSET:
            field_dict["spend_limit_callable"] = spend_limit_callable
        if thinking is not UNSET:
            field_dict["thinking"] = thinking
        if efforts is not UNSET:
            field_dict["efforts"] = efforts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_pricing import ModelPricing  # noqa: PLC0415
        from ..models.model_providers_item import ModelProvidersItem  # noqa: PLC0415
        from ..models.model_thinking import ModelThinking  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        providers = []
        _providers = d.pop("providers")
        for providers_item_data in _providers:
            providers_item = ModelProvidersItem.from_dict(providers_item_data)

            providers.append(providers_item)

        _object_ = d.pop("object", UNSET)
        object_: ModelObject | Unset
        if isinstance(_object_, Unset):
            object_ = UNSET
        else:
            object_ = ModelObject(_object_)

        created = d.pop("created", UNSET)

        owned_by = d.pop("owned_by", UNSET)

        _source = d.pop("source", UNSET)
        source: ModelSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = ModelSource(_source)

        context_length = d.pop("context_length", UNSET)

        max_output_tokens = d.pop("max_output_tokens", UNSET)

        _price_source = d.pop("price_source", UNSET)
        price_source: ModelPriceSource | Unset
        if isinstance(_price_source, Unset):
            price_source = UNSET
        else:
            price_source = ModelPriceSource(_price_source)

        _pricing = d.pop("pricing", UNSET)
        pricing: ModelPricing | Unset
        if isinstance(_pricing, Unset):
            pricing = UNSET
        else:
            pricing = ModelPricing.from_dict(_pricing)

        spend_limit_callable = d.pop("spend_limit_callable", UNSET)

        _thinking = d.pop("thinking", UNSET)
        thinking: ModelThinking | Unset
        if isinstance(_thinking, Unset):
            thinking = UNSET
        else:
            thinking = ModelThinking.from_dict(_thinking)

        efforts = cast(list[str], d.pop("efforts", UNSET))

        model = cls(
            id=id,
            providers=providers,
            object_=object_,
            created=created,
            owned_by=owned_by,
            source=source,
            context_length=context_length,
            max_output_tokens=max_output_tokens,
            price_source=price_source,
            pricing=pricing,
            spend_limit_callable=spend_limit_callable,
            thinking=thinking,
            efforts=efforts,
        )

        model.additional_properties = d
        return model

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
