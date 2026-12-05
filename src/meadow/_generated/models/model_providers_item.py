from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.model_providers_item_formats_item import ModelProvidersItemFormatsItem
from ..models.provider_slug import ProviderSlug
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_param_rules import ModelParamRules


T = TypeVar("T", bound="ModelProvidersItem")


@_attrs_define
class ModelProvidersItem:
    """
    Attributes:
        provider (ProviderSlug): The name of a provider. Model providers and sandbox providers share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`. Sandbox providers: `daytona`, `modal`, `e2b`, `blaxel`,
            `vercel`, `instabox`, `boat`, `primeintellect`.
        formats (list[ModelProvidersItemFormatsItem]): Formats this provider accepts for this model: `chat_completions`
            for
            `POST /v1/chat/completions`, `responses` for `POST /v1/responses`,
            `messages` for `POST /v1/messages`, `generate_content` for
            `POST /v1beta/models/{model}:generateContent` and `:streamGenerateContent`.
            On a `provider_list` row they come from the provider's own model list:
            Google's `supportedGenerationMethods`, OpenRouter's `architecture.output_modalities`,
            and `messages` for every model Anthropic lists. The lists of OpenAI, xAI,
            DeepSeek and Fireworks name no formats, so their rows have none.
            A model of a specialized route has none: see `route`.
        provider_model_id (str | Unset): The provider's own id for this model. It is what `x-meadow-model` reports.
        route (str | Unset): Only for a model of a specialized route: the one route that calls it at this
            provider. No model format takes such a model, and a model route answers 4xx
            for it. `deepseek-ocr`, `deepseek-search` and `deepseek-fetch` at `deepseek`
            are `POST /v1/tools/ocr`, `POST /v1/tools/search` and `POST /v1/tools/fetch`;
            `collections-search` at `xai` is `POST /v1/documents/search`; `lyria-002` and
            `virtual-try-on-001` at `vertex` are `POST /v1/music` and
            `POST /v1/virtual-try-on`. Each is the route's default model, and
            `allowed_models` names it as it names any model: by its id, or pinned as
            `<provider>/<id>`.
        param_rules (ModelParamRules | Unset): What this model takes on this provider, by format, from the provider's
            docs
            and Meadow's live parameter sweep of 2026-12-04. Meadow applies the rules of
            the format a call is sent in: a call that Meadow converts (for example Chat
            Completions to a Claude model) is checked against the rules of the format it
            is converted to, with that format's field names, and an error names the
            caller's own field. A field that `params` does not list is passed through.
    """

    provider: ProviderSlug
    formats: list[ModelProvidersItemFormatsItem]
    provider_model_id: str | Unset = UNSET
    route: str | Unset = UNSET
    param_rules: ModelParamRules | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        formats = []
        for formats_item_data in self.formats:
            formats_item = formats_item_data.value
            formats.append(formats_item)

        provider_model_id = self.provider_model_id

        route = self.route

        param_rules: dict[str, Any] | Unset = UNSET
        if not isinstance(self.param_rules, Unset):
            param_rules = self.param_rules.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "formats": formats,
            }
        )
        if provider_model_id is not UNSET:
            field_dict["provider_model_id"] = provider_model_id
        if route is not UNSET:
            field_dict["route"] = route
        if param_rules is not UNSET:
            field_dict["param_rules"] = param_rules

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_param_rules import ModelParamRules  # noqa: PLC0415

        d = dict(src_dict)
        provider = ProviderSlug(d.pop("provider"))

        formats = []
        _formats = d.pop("formats")
        for formats_item_data in _formats:
            formats_item = ModelProvidersItemFormatsItem(formats_item_data)

            formats.append(formats_item)

        provider_model_id = d.pop("provider_model_id", UNSET)

        route = d.pop("route", UNSET)

        _param_rules = d.pop("param_rules", UNSET)
        param_rules: ModelParamRules | Unset
        if isinstance(_param_rules, Unset):
            param_rules = UNSET
        else:
            param_rules = ModelParamRules.from_dict(_param_rules)

        model_providers_item = cls(
            provider=provider,
            formats=formats,
            provider_model_id=provider_model_id,
            route=route,
            param_rules=param_rules,
        )

        model_providers_item.additional_properties = d
        return model_providers_item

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
