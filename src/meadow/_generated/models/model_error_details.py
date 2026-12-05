from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.model_error_details_reason import ModelErrorDetailsReason
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_error_details_excluded_item import ModelErrorDetailsExcludedItem


T = TypeVar("T", bound="ModelErrorDetails")


@_attrs_define
class ModelErrorDetails:
    """The data of a code a caller acts on. `no_provider_meets_zdr` sets `excluded`.
    `parameter_unsupported_for_model` sets `model`, `provider`, `format`, and
    `allowed` and `use_instead` when they apply. `key_spend_tool_unbounded` sets
    `reason`.

        Attributes:
            excluded (list[ModelErrorDetailsExcludedItem] | Unset): Each provider left out of a zero data retention call,
                and why.
            model (str | Unset): The catalog model that cannot honour the field.
            provider (str | Unset): The provider the refused attempt would have called.
            format_ (str | Unset): The format the call would have been sent in.
            allowed (Any | Unset): The values the model takes (an array), or the range (an object with `min` and `max`).
            use_instead (str | Unset): The field or route to use instead.
            reason (ModelErrorDetailsReason | Unset): For `key_spend_tool_unbounded`: why a hard spend limit cannot bound
                the
                server tool `param` names. `tool_uses_unbounded`: nothing bounds how often it
                runs (Google Search grounding, code execution). `dynamic_filtering`: an
                Anthropic web tool runs code execution on its results. `tool_calls_per_turn_unbounded`:
                xAI's `max_turns` bounds turns, and a turn may call several tools.
                `tool_cap_not_verified`: Meadow has not verified that the provider enforces
                `max_tool_calls`. `context_window_unknown`: Meadow knows no context window
                for the provider. `tool_not_held`: Meadow has no hold rule for the tool type,
                or for a field that makes the provider run billed work (`mcp_servers`,
                `container`, `web_search_options`, `search_parameters`, `plugins`, an
                OpenRouter `:online` model), or that lets OpenRouter run a model Meadow did
                not price (`fallbacks`, `route`). `tools_unreadable`: `tools` is not an array
                of objects with string types, or writes a key twice in one object.
                `tools_not_visible`: the provider runs tools the request does not show (a
                Responses `prompt` template, a cached content made before Meadow recorded its
                tools, `extra_body`, an OpenRouter `preset` or a model id OpenRouter resolves
                itself). `tool_price_not_held`: the tool is billed at a price Meadow does not
                hold on the route (`image_generation`). `beta_not_held`: an `anthropic-beta`
                value, in the header or the body's `anthropic_beta`, that starts billed server
                work or that Meadow has not read, or an `OpenAI-Beta` header sent to OpenAI.
    """

    excluded: list[ModelErrorDetailsExcludedItem] | Unset = UNSET
    model: str | Unset = UNSET
    provider: str | Unset = UNSET
    format_: str | Unset = UNSET
    allowed: Any | Unset = UNSET
    use_instead: str | Unset = UNSET
    reason: ModelErrorDetailsReason | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        excluded: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.excluded, Unset):
            excluded = []
            for excluded_item_data in self.excluded:
                excluded_item = excluded_item_data.to_dict()
                excluded.append(excluded_item)

        model = self.model

        provider = self.provider

        format_ = self.format_

        allowed = self.allowed

        use_instead = self.use_instead

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if excluded is not UNSET:
            field_dict["excluded"] = excluded
        if model is not UNSET:
            field_dict["model"] = model
        if provider is not UNSET:
            field_dict["provider"] = provider
        if format_ is not UNSET:
            field_dict["format"] = format_
        if allowed is not UNSET:
            field_dict["allowed"] = allowed
        if use_instead is not UNSET:
            field_dict["use_instead"] = use_instead
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_error_details_excluded_item import ModelErrorDetailsExcludedItem  # noqa: PLC0415

        d = dict(src_dict)
        _excluded = d.pop("excluded", UNSET)
        excluded: list[ModelErrorDetailsExcludedItem] | Unset = UNSET
        if _excluded is not UNSET:
            excluded = []
            for excluded_item_data in _excluded:
                excluded_item = ModelErrorDetailsExcludedItem.from_dict(excluded_item_data)

                excluded.append(excluded_item)

        model = d.pop("model", UNSET)

        provider = d.pop("provider", UNSET)

        format_ = d.pop("format", UNSET)

        allowed = d.pop("allowed", UNSET)

        use_instead = d.pop("use_instead", UNSET)

        _reason = d.pop("reason", UNSET)
        reason: ModelErrorDetailsReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = ModelErrorDetailsReason(_reason)

        model_error_details = cls(
            excluded=excluded,
            model=model,
            provider=provider,
            format_=format_,
            allowed=allowed,
            use_instead=use_instead,
            reason=reason,
        )

        model_error_details.additional_properties = d
        return model_error_details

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
