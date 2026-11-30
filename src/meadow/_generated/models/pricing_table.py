from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.pricing_table_currency import PricingTableCurrency
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pricing_model import PricingModel
    from ..models.pricing_modifier import PricingModifier
    from ..models.pricing_sandbox import PricingSandbox
    from ..models.pricing_table_prices_as_of import PricingTablePricesAsOf
    from ..models.pricing_tool import PricingTool
    from ..models.pricing_unpriced_provider import PricingUnpricedProvider


T = TypeVar("T", bound="PricingTable")


@_attrs_define
class PricingTable:
    """The price table in `internal/pricing/prices.json`, with the staleness of each vendor's prices. Only the fields named
    here are returned; the file's internal notes are not.

        Attributes:
            version (str): The table's version. The same string as `price_version` on `GET /v1/usage`. Example:
                2026-11-28.5.
            currency (PricingTableCurrency):
            unit (str): The unit of the prices, in words.
            prices_as_of (PricingTablePricesAsOf): For each vendor, the day (`YYYY-MM-DD`) every one of its entries was last
                compared with its pricing page. Example: {'anthropic': '2026-11-28', 'daytona': '2026-11-28'}.
            stale_after_days (int): The age in days after which a vendor's `prices_as_of` counts as stale. Example: 30.
            stale_vendors (list[str]): Vendors whose `prices_as_of` is older than `stale_after_days`, or that have entries
                and no date. Empty when every vendor is current.
            models (list[PricingModel]):
            tools (list[PricingTool]):
            modifiers (list[PricingModifier]):
            sandboxes (list[PricingSandbox]):
            unpriced_providers (list[PricingUnpricedProvider] | Unset): Model providers whose calls Meadow stores with no
                cost on purpose, and why. A call through one has `cost_status` `price_unknown` with this `reason` as
                `cost_reason`, and a key with a dollar limit refuses a route that includes it.
    """

    version: str
    currency: PricingTableCurrency
    unit: str
    prices_as_of: PricingTablePricesAsOf
    stale_after_days: int
    stale_vendors: list[str]
    models: list[PricingModel]
    tools: list[PricingTool]
    modifiers: list[PricingModifier]
    sandboxes: list[PricingSandbox]
    unpriced_providers: list[PricingUnpricedProvider] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        currency = self.currency.value

        unit = self.unit

        prices_as_of = self.prices_as_of.to_dict()

        stale_after_days = self.stale_after_days

        stale_vendors = self.stale_vendors

        models = []
        for models_item_data in self.models:
            models_item = models_item_data.to_dict()
            models.append(models_item)

        tools = []
        for tools_item_data in self.tools:
            tools_item = tools_item_data.to_dict()
            tools.append(tools_item)

        modifiers = []
        for modifiers_item_data in self.modifiers:
            modifiers_item = modifiers_item_data.to_dict()
            modifiers.append(modifiers_item)

        sandboxes = []
        for sandboxes_item_data in self.sandboxes:
            sandboxes_item = sandboxes_item_data.to_dict()
            sandboxes.append(sandboxes_item)

        unpriced_providers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.unpriced_providers, Unset):
            unpriced_providers = []
            for unpriced_providers_item_data in self.unpriced_providers:
                unpriced_providers_item = unpriced_providers_item_data.to_dict()
                unpriced_providers.append(unpriced_providers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "currency": currency,
                "unit": unit,
                "prices_as_of": prices_as_of,
                "stale_after_days": stale_after_days,
                "stale_vendors": stale_vendors,
                "models": models,
                "tools": tools,
                "modifiers": modifiers,
                "sandboxes": sandboxes,
            }
        )
        if unpriced_providers is not UNSET:
            field_dict["unpriced_providers"] = unpriced_providers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_model import PricingModel  # noqa: PLC0415
        from ..models.pricing_modifier import PricingModifier  # noqa: PLC0415
        from ..models.pricing_sandbox import PricingSandbox  # noqa: PLC0415
        from ..models.pricing_table_prices_as_of import PricingTablePricesAsOf  # noqa: PLC0415
        from ..models.pricing_tool import PricingTool  # noqa: PLC0415
        from ..models.pricing_unpriced_provider import PricingUnpricedProvider  # noqa: PLC0415

        d = dict(src_dict)
        version = d.pop("version")

        currency = PricingTableCurrency(d.pop("currency"))

        unit = d.pop("unit")

        prices_as_of = PricingTablePricesAsOf.from_dict(d.pop("prices_as_of"))

        stale_after_days = d.pop("stale_after_days")

        stale_vendors = cast(list[str], d.pop("stale_vendors"))

        models = []
        _models = d.pop("models")
        for models_item_data in _models:
            models_item = PricingModel.from_dict(models_item_data)

            models.append(models_item)

        tools = []
        _tools = d.pop("tools")
        for tools_item_data in _tools:
            tools_item = PricingTool.from_dict(tools_item_data)

            tools.append(tools_item)

        modifiers = []
        _modifiers = d.pop("modifiers")
        for modifiers_item_data in _modifiers:
            modifiers_item = PricingModifier.from_dict(modifiers_item_data)

            modifiers.append(modifiers_item)

        sandboxes = []
        _sandboxes = d.pop("sandboxes")
        for sandboxes_item_data in _sandboxes:
            sandboxes_item = PricingSandbox.from_dict(sandboxes_item_data)

            sandboxes.append(sandboxes_item)

        _unpriced_providers = d.pop("unpriced_providers", UNSET)
        unpriced_providers: list[PricingUnpricedProvider] | Unset = UNSET
        if _unpriced_providers is not UNSET:
            unpriced_providers = []
            for unpriced_providers_item_data in _unpriced_providers:
                unpriced_providers_item = PricingUnpricedProvider.from_dict(unpriced_providers_item_data)

                unpriced_providers.append(unpriced_providers_item)

        pricing_table = cls(
            version=version,
            currency=currency,
            unit=unit,
            prices_as_of=prices_as_of,
            stale_after_days=stale_after_days,
            stale_vendors=stale_vendors,
            models=models,
            tools=tools,
            modifiers=modifiers,
            sandboxes=sandboxes,
            unpriced_providers=unpriced_providers,
        )

        pricing_table.additional_properties = d
        return pricing_table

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
