from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.pricing_table_currency import PricingTableCurrency
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.pricing_cache_storage import PricingCacheStorage
    from ..models.pricing_image import PricingImage
    from ..models.pricing_machine import PricingMachine
    from ..models.pricing_machine_class import PricingMachineClass
    from ..models.pricing_model import PricingModel
    from ..models.pricing_modifier import PricingModifier
    from ..models.pricing_operation import PricingOperation
    from ..models.pricing_realtime import PricingRealtime
    from ..models.pricing_rerank import PricingRerank
    from ..models.pricing_reserved_machine import PricingReservedMachine
    from ..models.pricing_speech import PricingSpeech
    from ..models.pricing_table_prices_as_of import PricingTablePricesAsOf
    from ..models.pricing_tool import PricingTool
    from ..models.pricing_tool_result import PricingToolResult
    from ..models.pricing_transcription import PricingTranscription
    from ..models.pricing_unpriced_provider import PricingUnpricedProvider


T = TypeVar("T", bound="PricingTable")


@_attrs_define
class PricingTable:
    """The price table in `internal/pricing/prices.json`, with the staleness of each provider's prices. Only the fields
    named here are returned; the file's internal notes are not.

        Attributes:
            version (str): The table's version. The same string as `price_version` on `GET /v1/usage`. Example:
                2026-11-28.5.
            currency (PricingTableCurrency):
            unit (str): The unit of the prices, in words.
            prices_as_of (PricingTablePricesAsOf): For each provider, the day (`YYYY-MM-DD`) every one of its entries was
                last compared with its pricing page. Example: {'anthropic': '2026-11-28', 'daytona': '2026-11-28'}.
            stale_after_days (int): The age in days after which a provider's `prices_as_of` counts as stale. Example: 30.
            stale_providers (list[str]): Providers whose `prices_as_of` is older than `stale_after_days`, or that have
                entries and no date. Empty when every provider is current.
            stale_vendors (list[str]): Deprecated alias for `stale_providers`. Providers whose `prices_as_of` is older than
                `stale_after_days`, or that have entries and no date. Empty when every provider is current.
            models (list[PricingModel]):
            tools (list[PricingTool]):
            modifiers (list[PricingModifier]):
            machines (list[PricingMachine]):
            tool_results (list[PricingToolResult] | Unset): The largest result Meadow has measured for one use of a server
                tool, in input tokens. Only a key with `tool_hold` `estimated` reads it: each tool use holds the larger of
                50,000 tokens and 3 times this number. It is an estimate and no bound. A tool with no row holds 50,000. See the
                Spend limits guide, Estimated holds.
            images (list[PricingImage] | Unset): Per-image prices of `POST /v1/images/generations`, which is behind the
                `model-image-generation` flag.
            speech (list[PricingSpeech] | Unset): Per-character prices of `POST /v1/audio/speech`, which is behind the
                `model-audio` flag.
            transcription (list[PricingTranscription] | Unset): Per-minute prices of `POST /v1/audio/transcriptions` and
                `POST /v1/audio/translations`, which are behind the `model-media-multipart` flag.
            reserved_machines (list[PricingReservedMachine] | Unset): What a machine on a machine bought for a fixed period,
                such as a Daytona Mac, may be billed on top of the machine while it runs. The machine's own price is not here. A
                row with `confirmed` false is not settled by a provider bill: the Daytona Mac rows are 0 until a Daytona bill
                shows whether a machine on a reserved Mac costs more than the Mac, and until then a macOS create under a dollar
                limit or a hard budget is refused with 403 `key_spend_price_unknown`.
            machine_classes (list[PricingMachineClass] | Unset): Machine classes a provider bills apart from its `machines`
                row, such as a Linux machine on Daytona's v2 API. A row with `confirmed` false is not settled by a provider
                bill, and until it is, a create of that class under a dollar limit or a hard budget is refused with 403
                `key_spend_price_unknown`.
            unpriced_providers (list[PricingUnpricedProvider] | Unset): Model providers whose calls Meadow stores with no
                cost on purpose, and why. A call through one has `cost_status` `price_unknown` with this `reason` as
                `cost_reason`, and a key with a dollar limit refuses a route that includes it. When an authenticated caller has
                `deepseek-peak-pricing` enabled, `deepseek` is omitted from this list.
            reranks (list[PricingRerank] | Unset): The prices of the models `POST /v1/rerank` serves. A row has
                `per_million_tokens` or `per_search`. A row with `confirmed` false is a placeholder no provider bill has
                settled.
            realtime (list[PricingRealtime] | Unset): Realtime socket prices for POST /v1/realtime/sessions. Every row is a
                placeholder until a live billing proof.
            cache_storage (list[PricingCacheStorage] | Unset): Storage prices of Gemini explicit context caches (`POST
                /v1beta/cachedContents`), per million cached tokens per hour. Every row is a placeholder until a provider bill
                confirms it.
            operations (list[PricingOperation] | Unset): Prices of the provider operation routes (video, Rune, OCR, DeepSeek
                search and fetch, xAI documents search, Lyria, Virtual Try-On), each in its `unit`. Every row is a placeholder
                until a provider bill confirms it.
    """

    version: str
    currency: PricingTableCurrency
    unit: str
    prices_as_of: PricingTablePricesAsOf
    stale_after_days: int
    stale_providers: list[str]
    stale_vendors: list[str]
    models: list[PricingModel]
    tools: list[PricingTool]
    modifiers: list[PricingModifier]
    machines: list[PricingMachine]
    tool_results: list[PricingToolResult] | Unset = UNSET
    images: list[PricingImage] | Unset = UNSET
    speech: list[PricingSpeech] | Unset = UNSET
    transcription: list[PricingTranscription] | Unset = UNSET
    reserved_machines: list[PricingReservedMachine] | Unset = UNSET
    machine_classes: list[PricingMachineClass] | Unset = UNSET
    unpriced_providers: list[PricingUnpricedProvider] | Unset = UNSET
    reranks: list[PricingRerank] | Unset = UNSET
    realtime: list[PricingRealtime] | Unset = UNSET
    cache_storage: list[PricingCacheStorage] | Unset = UNSET
    operations: list[PricingOperation] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        currency = self.currency.value

        unit = self.unit

        prices_as_of = self.prices_as_of.to_dict()

        stale_after_days = self.stale_after_days

        stale_providers = self.stale_providers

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

        machines = []
        for machines_item_data in self.machines:
            machines_item = machines_item_data.to_dict()
            machines.append(machines_item)

        tool_results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tool_results, Unset):
            tool_results = []
            for tool_results_item_data in self.tool_results:
                tool_results_item = tool_results_item_data.to_dict()
                tool_results.append(tool_results_item)

        images: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.images, Unset):
            images = []
            for images_item_data in self.images:
                images_item = images_item_data.to_dict()
                images.append(images_item)

        speech: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.speech, Unset):
            speech = []
            for speech_item_data in self.speech:
                speech_item = speech_item_data.to_dict()
                speech.append(speech_item)

        transcription: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.transcription, Unset):
            transcription = []
            for transcription_item_data in self.transcription:
                transcription_item = transcription_item_data.to_dict()
                transcription.append(transcription_item)

        reserved_machines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.reserved_machines, Unset):
            reserved_machines = []
            for reserved_machines_item_data in self.reserved_machines:
                reserved_machines_item = reserved_machines_item_data.to_dict()
                reserved_machines.append(reserved_machines_item)

        machine_classes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.machine_classes, Unset):
            machine_classes = []
            for machine_classes_item_data in self.machine_classes:
                machine_classes_item = machine_classes_item_data.to_dict()
                machine_classes.append(machine_classes_item)

        unpriced_providers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.unpriced_providers, Unset):
            unpriced_providers = []
            for unpriced_providers_item_data in self.unpriced_providers:
                unpriced_providers_item = unpriced_providers_item_data.to_dict()
                unpriced_providers.append(unpriced_providers_item)

        reranks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.reranks, Unset):
            reranks = []
            for reranks_item_data in self.reranks:
                reranks_item = reranks_item_data.to_dict()
                reranks.append(reranks_item)

        realtime: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.realtime, Unset):
            realtime = []
            for realtime_item_data in self.realtime:
                realtime_item = realtime_item_data.to_dict()
                realtime.append(realtime_item)

        cache_storage: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cache_storage, Unset):
            cache_storage = []
            for cache_storage_item_data in self.cache_storage:
                cache_storage_item = cache_storage_item_data.to_dict()
                cache_storage.append(cache_storage_item)

        operations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.operations, Unset):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.to_dict()
                operations.append(operations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "currency": currency,
                "unit": unit,
                "prices_as_of": prices_as_of,
                "stale_after_days": stale_after_days,
                "stale_providers": stale_providers,
                "stale_vendors": stale_vendors,
                "models": models,
                "tools": tools,
                "modifiers": modifiers,
                "machines": machines,
            }
        )
        if tool_results is not UNSET:
            field_dict["tool_results"] = tool_results
        if images is not UNSET:
            field_dict["images"] = images
        if speech is not UNSET:
            field_dict["speech"] = speech
        if transcription is not UNSET:
            field_dict["transcription"] = transcription
        if reserved_machines is not UNSET:
            field_dict["reserved_machines"] = reserved_machines
        if machine_classes is not UNSET:
            field_dict["machine_classes"] = machine_classes
        if unpriced_providers is not UNSET:
            field_dict["unpriced_providers"] = unpriced_providers
        if reranks is not UNSET:
            field_dict["reranks"] = reranks
        if realtime is not UNSET:
            field_dict["realtime"] = realtime
        if cache_storage is not UNSET:
            field_dict["cache_storage"] = cache_storage
        if operations is not UNSET:
            field_dict["operations"] = operations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pricing_cache_storage import PricingCacheStorage  # noqa: PLC0415
        from ..models.pricing_image import PricingImage  # noqa: PLC0415
        from ..models.pricing_machine import PricingMachine  # noqa: PLC0415
        from ..models.pricing_machine_class import PricingMachineClass  # noqa: PLC0415
        from ..models.pricing_model import PricingModel  # noqa: PLC0415
        from ..models.pricing_modifier import PricingModifier  # noqa: PLC0415
        from ..models.pricing_operation import PricingOperation  # noqa: PLC0415
        from ..models.pricing_realtime import PricingRealtime  # noqa: PLC0415
        from ..models.pricing_rerank import PricingRerank  # noqa: PLC0415
        from ..models.pricing_reserved_machine import PricingReservedMachine  # noqa: PLC0415
        from ..models.pricing_speech import PricingSpeech  # noqa: PLC0415
        from ..models.pricing_table_prices_as_of import PricingTablePricesAsOf  # noqa: PLC0415
        from ..models.pricing_tool import PricingTool  # noqa: PLC0415
        from ..models.pricing_tool_result import PricingToolResult  # noqa: PLC0415
        from ..models.pricing_transcription import PricingTranscription  # noqa: PLC0415
        from ..models.pricing_unpriced_provider import PricingUnpricedProvider  # noqa: PLC0415

        d = dict(src_dict)
        version = d.pop("version")

        currency = PricingTableCurrency(d.pop("currency"))

        unit = d.pop("unit")

        prices_as_of = PricingTablePricesAsOf.from_dict(d.pop("prices_as_of"))

        stale_after_days = d.pop("stale_after_days")

        stale_providers = cast(list[str], d.pop("stale_providers"))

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

        machines = []
        _machines = d.pop("machines")
        for machines_item_data in _machines:
            machines_item = PricingMachine.from_dict(machines_item_data)

            machines.append(machines_item)

        _tool_results = d.pop("tool_results", UNSET)
        tool_results: list[PricingToolResult] | Unset = UNSET
        if _tool_results is not UNSET:
            tool_results = []
            for tool_results_item_data in _tool_results:
                tool_results_item = PricingToolResult.from_dict(tool_results_item_data)

                tool_results.append(tool_results_item)

        _images = d.pop("images", UNSET)
        images: list[PricingImage] | Unset = UNSET
        if _images is not UNSET:
            images = []
            for images_item_data in _images:
                images_item = PricingImage.from_dict(images_item_data)

                images.append(images_item)

        _speech = d.pop("speech", UNSET)
        speech: list[PricingSpeech] | Unset = UNSET
        if _speech is not UNSET:
            speech = []
            for speech_item_data in _speech:
                speech_item = PricingSpeech.from_dict(speech_item_data)

                speech.append(speech_item)

        _transcription = d.pop("transcription", UNSET)
        transcription: list[PricingTranscription] | Unset = UNSET
        if _transcription is not UNSET:
            transcription = []
            for transcription_item_data in _transcription:
                transcription_item = PricingTranscription.from_dict(transcription_item_data)

                transcription.append(transcription_item)

        _reserved_machines = d.pop("reserved_machines", UNSET)
        reserved_machines: list[PricingReservedMachine] | Unset = UNSET
        if _reserved_machines is not UNSET:
            reserved_machines = []
            for reserved_machines_item_data in _reserved_machines:
                reserved_machines_item = PricingReservedMachine.from_dict(reserved_machines_item_data)

                reserved_machines.append(reserved_machines_item)

        _machine_classes = d.pop("machine_classes", UNSET)
        machine_classes: list[PricingMachineClass] | Unset = UNSET
        if _machine_classes is not UNSET:
            machine_classes = []
            for machine_classes_item_data in _machine_classes:
                machine_classes_item = PricingMachineClass.from_dict(machine_classes_item_data)

                machine_classes.append(machine_classes_item)

        _unpriced_providers = d.pop("unpriced_providers", UNSET)
        unpriced_providers: list[PricingUnpricedProvider] | Unset = UNSET
        if _unpriced_providers is not UNSET:
            unpriced_providers = []
            for unpriced_providers_item_data in _unpriced_providers:
                unpriced_providers_item = PricingUnpricedProvider.from_dict(unpriced_providers_item_data)

                unpriced_providers.append(unpriced_providers_item)

        _reranks = d.pop("reranks", UNSET)
        reranks: list[PricingRerank] | Unset = UNSET
        if _reranks is not UNSET:
            reranks = []
            for reranks_item_data in _reranks:
                reranks_item = PricingRerank.from_dict(reranks_item_data)

                reranks.append(reranks_item)

        _realtime = d.pop("realtime", UNSET)
        realtime: list[PricingRealtime] | Unset = UNSET
        if _realtime is not UNSET:
            realtime = []
            for realtime_item_data in _realtime:
                realtime_item = PricingRealtime.from_dict(realtime_item_data)

                realtime.append(realtime_item)

        _cache_storage = d.pop("cache_storage", UNSET)
        cache_storage: list[PricingCacheStorage] | Unset = UNSET
        if _cache_storage is not UNSET:
            cache_storage = []
            for cache_storage_item_data in _cache_storage:
                cache_storage_item = PricingCacheStorage.from_dict(cache_storage_item_data)

                cache_storage.append(cache_storage_item)

        _operations = d.pop("operations", UNSET)
        operations: list[PricingOperation] | Unset = UNSET
        if _operations is not UNSET:
            operations = []
            for operations_item_data in _operations:
                operations_item = PricingOperation.from_dict(operations_item_data)

                operations.append(operations_item)

        pricing_table = cls(
            version=version,
            currency=currency,
            unit=unit,
            prices_as_of=prices_as_of,
            stale_after_days=stale_after_days,
            stale_providers=stale_providers,
            stale_vendors=stale_vendors,
            models=models,
            tools=tools,
            modifiers=modifiers,
            machines=machines,
            tool_results=tool_results,
            images=images,
            speech=speech,
            transcription=transcription,
            reserved_machines=reserved_machines,
            machine_classes=machine_classes,
            unpriced_providers=unpriced_providers,
            reranks=reranks,
            realtime=realtime,
            cache_storage=cache_storage,
            operations=operations,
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
