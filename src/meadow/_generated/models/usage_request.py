from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.usage_request_kind import UsageRequestKind
from ..models.usage_request_usage_status import UsageRequestUsageStatus
from ..models.zdr_basis import ZdrBasis
from ..models.zdr_request_change import ZdrRequestChange
from ..models.zdr_source import ZdrSource
from ..types import UNSET, Unset

T = TypeVar("T", bound="UsageRequest")


@_attrs_define
class UsageRequest:
    """The record of one model call, or of one attempt at a provider that may have billed.

    Attributes:
        id (str): The call's `x-request-id`. Example: req_000000000000000000000138.
        occurred_at (datetime.datetime): When Meadow received the call. Example: 2026-01-01T00:31:00Z.
        project_id (str):  Example: prj_0000223e.
        key_id (str):  Example: key_00009946.
        kind (UsageRequestKind): `call` is one model call. `abandoned_attempt` is an attempt that may have been billed
            though it did not answer. Example: call.
        provider (str): The provider that answered, or the last one tried. Empty when no provider was reached. Example:
            anthropic.
        model (str): The model id Meadow sent to the provider. Example: claude-haiku-4-5-20251001.
        format_ (str): The format of the call: `chat_completions`, `messages`, `responses`, `generate_content`,
            `embeddings`, `embed_content` or `moderations`. Example: messages.
        attempts (int): Providers tried for the call. Example: 1.
        usage_status (UsageRequestUsageStatus): `measured`: the vendor reported the tokens. `estimated`: Meadow
            estimated them from sizes. `unmeasured`: the provider may have billed and nothing is known. `none`: no provider
            billed. Example: measured.
        requested_model (None | str | Unset): The `model` of the request. Example: claude-haiku-4-5-20251001.
        served_model (None | str | Unset): The model named in the vendor's answer. It differs from `model` when the
            vendor resolved an alias or served another model. When it is set, the cost uses its price. Example: claude-
            haiku-4-5-20251001.
        status (int | None | Unset): The HTTP status Meadow returned. 499 when the caller left first. Example: 200.
        streamed (bool | None | Unset):  Example: True.
        attempt (int | Unset): 0 on a `call` record. On an `abandoned_attempt`, its place among the attempts of that
            request: 1, 2 and so on, in the order they happened. An attempt that never reached a vendor has no record.
            Example: 0.
        fell_back (bool | None | Unset): True when an earlier provider failed and this one answered. Example: False.
        route_reason (None | str | Unset): Why the call went where it did, in words. Example: served by anthropic.
        input_tokens (int | None | Unset): The whole prompt, tokens read from and written to a prompt cache included.
            Example: 2000.
        output_tokens (int | None | Unset): Every token billed at the output price, reasoning included. It is the
            vendor's output count plus `unattributed_tokens`. Example: 200.
        total_tokens (int | None | Unset): `input_tokens` plus `output_tokens`. Example: 2000.
        cache_read_tokens (int | None | Unset): The part of `input_tokens` read from a prompt cache. Example: 1000.
        cache_write_tokens (int | None | Unset): The part of `input_tokens` written to a prompt cache.
        reasoning_tokens (int | None | Unset): The part of `output_tokens` that was reasoning, as in
            `completion_tokens_details.reasoning_tokens` on OpenAI and OpenRouter. Never above `output_tokens`.
        unattributed_tokens (int | None | Unset): Tokens that were in the vendor's total and in neither its input nor
            its output count. Meadow reads them as reasoning: they are inside `output_tokens` and `reasoning_tokens`, and
            are priced at the output rate. `null` when the vendor's counts add up.
        cost (float | None | Unset): US dollars. `null` when the cost is unknown. Example: 0.002.
        cost_status (None | str | Unset): `price_table`: tokens times list price. `price_estimated`: the cost is an
            estimate, and `cost_reason` says why. `provider_reported`: the cost the vendor returned, with the call or when
            Meadow read the call back from the vendor. `price_unknown`: no price for this model, tier or tool, or for any
            model of this provider (`deepseek` has none, `azure` has prices only for a deployment stored as
            `GlobalStandard`, and `vertex` only for the Claude and Gemini models Google's page prices). `tokens_estimated`:
            the tokens are an estimate and the model has no list price, so there is no cost. `unmeasured`: an abandoned
            attempt. `not_served`: the call was not answered. Example: price_table.
        cost_reason (None | str | Unset): Why the cost is unknown or an estimate. With `price_unknown`: `unknown_model`,
            `service_tier_unconfirmed` (the request asked for a `service_tier` other than the list price and the vendor did
            not say which tier served it), `served_model_unknown` (the answer names a model other than the one sent, and
            Meadow holds no price for it), `provider_not_priced`, `time_of_day_price` (the vendor's price depends on the
            hour of the call, which Meadow does not price: every `deepseek` call), `deployment_type_unknown` (an Azure
            deployment with no type stored in `deployment_types`), `deployment_type_unpriced` (an Azure deployment type
            Meadow does not price: Data Zone, Standard, Batch or Developer), `provisioned_throughput` (an Azure provisioned
            deployment, billed per hour, not per call), `region_unknown` (a Vertex call with no stored region, such as one
            made before Vertex had prices), `pricing_modifier` (a service tier, speed or inference region Meadow holds no
            price for, or audio), `server_tool`, `no_cache_rate`, `out_of_range`, or `cache_split_unknown` (a record written
            before token classes were stored, on a model with a cache price). With `price_estimated` or `tokens_estimated`:
            `stream_cut` (the stream ended before the vendor sent its counts, so the tokens are estimated from the text
            sent) or `usage_not_reported` (the answer carried no counts). With `price_estimated` only:
            `repriced_no_token_classes` (priced after the fact from list prices, for a record written before token classes
            were stored), and `grounding_full_rate` (the call used Google Search grounding, and every search query is priced
            at the full rate in `GET /v1/pricing`; Google's monthly free allowance is not taken off, so the bill can be
            lower). With `provider_reported`: `vendor_lookup` (a cut stream read back from the vendor's own record).
            `repriced`: priced after the fact with nothing assumed. `interrupted`: on an `abandoned_attempt`, the Meadow
            server stopped while the call was at the vendor, so nothing is known of its tokens or cost. `null` otherwise.
        duration_ms (int | None | Unset): From the request arriving to the last byte sent. Example: 2000.
        first_byte_ms (int | None | Unset): From the request arriving to the first byte of the answer. For a stream this
            is close to the time to the first token. Example: 600.
        provider_request_id (None | str | Unset): The vendor's own id for the request, to find it in the vendor's logs
            or usage export. Example: req_00000000000000000000b839.
        held_usd (float | None | Unset): US dollars the call held against the key's dollar limit and the hard budgets.
            Set only on an `abandoned_attempt` with `cost_reason` `interrupted`, whose cost is unknown: Meadow charges this
            amount to those limits when the hold ends, 10 minutes after the call started or 2 hours after a stream's first
            byte. `null` on every other record and when the call held nothing.
        held_tokens (int | None | Unset): Tokens the call held against the key's token limit, on the same records as
            `held_usd`. Charged to the limit when the hold ends. `null` otherwise.
        error_code (None | str | Unset): The `error.code` Meadow answered with when it refused or failed the call, the
            same code as in the error body: for example `key_request_limit_exceeded` (the key reached `max_requests`),
            `key_token_limit_exceeded`, `key_spend_limit_exceeded`, `budget_exceeded`, `no_provider_key` or
            `all_providers_failed`. The codes are listed in the errors guide. `null` for a served call, for a provider error
            passed through as written (read `status`), on an `abandoned_attempt`, and on records written before 2026-11-30.
            Example: key_request_limit_exceeded.
        zdr (bool | Unset): True when the call was handled under zero data retention (ZDR): Meadow kept no request or
            response content and routed the call only to a provider key eligible under ZDR. It describes what Meadow did;
            your provider's retention is set by your account with that provider. False on records written before 2026-12-04.
            Example: False.
        zdr_sources (list[ZdrSource] | None | Unset): The settings that turned ZDR on for the call: the project's `zdr`,
            the key's own or inherited `zdr`, or the request's `provider.zdr`. `null` when the call was not ZDR.
        zdr_basis (None | Unset | ZdrBasis): On a ZDR call a provider key served: why that key was eligible.
            `provider_default` means the provider's own pages say the format and model are not stored by default; `attested`
            means you attested the key's account; `verified` means Meadow also read the setting with the stored key. `null`
            otherwise.
        zdr_request_changes (list[ZdrRequestChange] | None | Unset): The fields Meadow wrote into a ZDR call to ask the
            provider not to store it: `store_false` (`store: false`) and `openrouter_zdr` (OpenRouter's `provider.zdr: true`
            and `provider.data_collection: "deny"`). `null` when it wrote none.
    """

    id: str
    occurred_at: datetime.datetime
    project_id: str
    key_id: str
    kind: UsageRequestKind
    provider: str
    model: str
    format_: str
    attempts: int
    usage_status: UsageRequestUsageStatus
    requested_model: None | str | Unset = UNSET
    served_model: None | str | Unset = UNSET
    status: int | None | Unset = UNSET
    streamed: bool | None | Unset = UNSET
    attempt: int | Unset = UNSET
    fell_back: bool | None | Unset = UNSET
    route_reason: None | str | Unset = UNSET
    input_tokens: int | None | Unset = UNSET
    output_tokens: int | None | Unset = UNSET
    total_tokens: int | None | Unset = UNSET
    cache_read_tokens: int | None | Unset = UNSET
    cache_write_tokens: int | None | Unset = UNSET
    reasoning_tokens: int | None | Unset = UNSET
    unattributed_tokens: int | None | Unset = UNSET
    cost: float | None | Unset = UNSET
    cost_status: None | str | Unset = UNSET
    cost_reason: None | str | Unset = UNSET
    duration_ms: int | None | Unset = UNSET
    first_byte_ms: int | None | Unset = UNSET
    provider_request_id: None | str | Unset = UNSET
    held_usd: float | None | Unset = UNSET
    held_tokens: int | None | Unset = UNSET
    error_code: None | str | Unset = UNSET
    zdr: bool | Unset = UNSET
    zdr_sources: list[ZdrSource] | None | Unset = UNSET
    zdr_basis: None | Unset | ZdrBasis = UNSET
    zdr_request_changes: list[ZdrRequestChange] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        occurred_at = self.occurred_at.isoformat()

        project_id = self.project_id

        key_id = self.key_id

        kind = self.kind.value

        provider = self.provider

        model = self.model

        format_ = self.format_

        attempts = self.attempts

        usage_status = self.usage_status.value

        requested_model: None | str | Unset
        if isinstance(self.requested_model, Unset):
            requested_model = UNSET
        else:
            requested_model = self.requested_model

        served_model: None | str | Unset
        if isinstance(self.served_model, Unset):
            served_model = UNSET
        else:
            served_model = self.served_model

        status: int | None | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        streamed: bool | None | Unset
        if isinstance(self.streamed, Unset):
            streamed = UNSET
        else:
            streamed = self.streamed

        attempt = self.attempt

        fell_back: bool | None | Unset
        if isinstance(self.fell_back, Unset):
            fell_back = UNSET
        else:
            fell_back = self.fell_back

        route_reason: None | str | Unset
        if isinstance(self.route_reason, Unset):
            route_reason = UNSET
        else:
            route_reason = self.route_reason

        input_tokens: int | None | Unset
        if isinstance(self.input_tokens, Unset):
            input_tokens = UNSET
        else:
            input_tokens = self.input_tokens

        output_tokens: int | None | Unset
        if isinstance(self.output_tokens, Unset):
            output_tokens = UNSET
        else:
            output_tokens = self.output_tokens

        total_tokens: int | None | Unset
        if isinstance(self.total_tokens, Unset):
            total_tokens = UNSET
        else:
            total_tokens = self.total_tokens

        cache_read_tokens: int | None | Unset
        if isinstance(self.cache_read_tokens, Unset):
            cache_read_tokens = UNSET
        else:
            cache_read_tokens = self.cache_read_tokens

        cache_write_tokens: int | None | Unset
        if isinstance(self.cache_write_tokens, Unset):
            cache_write_tokens = UNSET
        else:
            cache_write_tokens = self.cache_write_tokens

        reasoning_tokens: int | None | Unset
        if isinstance(self.reasoning_tokens, Unset):
            reasoning_tokens = UNSET
        else:
            reasoning_tokens = self.reasoning_tokens

        unattributed_tokens: int | None | Unset
        if isinstance(self.unattributed_tokens, Unset):
            unattributed_tokens = UNSET
        else:
            unattributed_tokens = self.unattributed_tokens

        cost: float | None | Unset
        if isinstance(self.cost, Unset):
            cost = UNSET
        else:
            cost = self.cost

        cost_status: None | str | Unset
        if isinstance(self.cost_status, Unset):
            cost_status = UNSET
        else:
            cost_status = self.cost_status

        cost_reason: None | str | Unset
        if isinstance(self.cost_reason, Unset):
            cost_reason = UNSET
        else:
            cost_reason = self.cost_reason

        duration_ms: int | None | Unset
        if isinstance(self.duration_ms, Unset):
            duration_ms = UNSET
        else:
            duration_ms = self.duration_ms

        first_byte_ms: int | None | Unset
        if isinstance(self.first_byte_ms, Unset):
            first_byte_ms = UNSET
        else:
            first_byte_ms = self.first_byte_ms

        provider_request_id: None | str | Unset
        if isinstance(self.provider_request_id, Unset):
            provider_request_id = UNSET
        else:
            provider_request_id = self.provider_request_id

        held_usd: float | None | Unset
        if isinstance(self.held_usd, Unset):
            held_usd = UNSET
        else:
            held_usd = self.held_usd

        held_tokens: int | None | Unset
        if isinstance(self.held_tokens, Unset):
            held_tokens = UNSET
        else:
            held_tokens = self.held_tokens

        error_code: None | str | Unset
        if isinstance(self.error_code, Unset):
            error_code = UNSET
        else:
            error_code = self.error_code

        zdr = self.zdr

        zdr_sources: list[str] | None | Unset
        if isinstance(self.zdr_sources, Unset):
            zdr_sources = UNSET
        elif isinstance(self.zdr_sources, list):
            zdr_sources = []
            for zdr_sources_type_0_item_data in self.zdr_sources:
                zdr_sources_type_0_item = zdr_sources_type_0_item_data.value
                zdr_sources.append(zdr_sources_type_0_item)

        else:
            zdr_sources = self.zdr_sources

        zdr_basis: None | str | Unset
        if isinstance(self.zdr_basis, Unset):
            zdr_basis = UNSET
        elif isinstance(self.zdr_basis, ZdrBasis):
            zdr_basis = self.zdr_basis.value
        else:
            zdr_basis = self.zdr_basis

        zdr_request_changes: list[str] | None | Unset
        if isinstance(self.zdr_request_changes, Unset):
            zdr_request_changes = UNSET
        elif isinstance(self.zdr_request_changes, list):
            zdr_request_changes = []
            for zdr_request_changes_type_0_item_data in self.zdr_request_changes:
                zdr_request_changes_type_0_item = zdr_request_changes_type_0_item_data.value
                zdr_request_changes.append(zdr_request_changes_type_0_item)

        else:
            zdr_request_changes = self.zdr_request_changes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "occurred_at": occurred_at,
                "project_id": project_id,
                "key_id": key_id,
                "kind": kind,
                "provider": provider,
                "model": model,
                "format": format_,
                "attempts": attempts,
                "usage_status": usage_status,
            }
        )
        if requested_model is not UNSET:
            field_dict["requested_model"] = requested_model
        if served_model is not UNSET:
            field_dict["served_model"] = served_model
        if status is not UNSET:
            field_dict["status"] = status
        if streamed is not UNSET:
            field_dict["streamed"] = streamed
        if attempt is not UNSET:
            field_dict["attempt"] = attempt
        if fell_back is not UNSET:
            field_dict["fell_back"] = fell_back
        if route_reason is not UNSET:
            field_dict["route_reason"] = route_reason
        if input_tokens is not UNSET:
            field_dict["input_tokens"] = input_tokens
        if output_tokens is not UNSET:
            field_dict["output_tokens"] = output_tokens
        if total_tokens is not UNSET:
            field_dict["total_tokens"] = total_tokens
        if cache_read_tokens is not UNSET:
            field_dict["cache_read_tokens"] = cache_read_tokens
        if cache_write_tokens is not UNSET:
            field_dict["cache_write_tokens"] = cache_write_tokens
        if reasoning_tokens is not UNSET:
            field_dict["reasoning_tokens"] = reasoning_tokens
        if unattributed_tokens is not UNSET:
            field_dict["unattributed_tokens"] = unattributed_tokens
        if cost is not UNSET:
            field_dict["cost"] = cost
        if cost_status is not UNSET:
            field_dict["cost_status"] = cost_status
        if cost_reason is not UNSET:
            field_dict["cost_reason"] = cost_reason
        if duration_ms is not UNSET:
            field_dict["duration_ms"] = duration_ms
        if first_byte_ms is not UNSET:
            field_dict["first_byte_ms"] = first_byte_ms
        if provider_request_id is not UNSET:
            field_dict["provider_request_id"] = provider_request_id
        if held_usd is not UNSET:
            field_dict["held_usd"] = held_usd
        if held_tokens is not UNSET:
            field_dict["held_tokens"] = held_tokens
        if error_code is not UNSET:
            field_dict["error_code"] = error_code
        if zdr is not UNSET:
            field_dict["zdr"] = zdr
        if zdr_sources is not UNSET:
            field_dict["zdr_sources"] = zdr_sources
        if zdr_basis is not UNSET:
            field_dict["zdr_basis"] = zdr_basis
        if zdr_request_changes is not UNSET:
            field_dict["zdr_request_changes"] = zdr_request_changes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        project_id = d.pop("project_id")

        key_id = d.pop("key_id")

        kind = UsageRequestKind(d.pop("kind"))

        provider = d.pop("provider")

        model = d.pop("model")

        format_ = d.pop("format")

        attempts = d.pop("attempts")

        usage_status = UsageRequestUsageStatus(d.pop("usage_status"))

        def _parse_requested_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        requested_model = _parse_requested_model(d.pop("requested_model", UNSET))

        def _parse_served_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        served_model = _parse_served_model(d.pop("served_model", UNSET))

        def _parse_status(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        def _parse_streamed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        streamed = _parse_streamed(d.pop("streamed", UNSET))

        attempt = d.pop("attempt", UNSET)

        def _parse_fell_back(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        fell_back = _parse_fell_back(d.pop("fell_back", UNSET))

        def _parse_route_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        route_reason = _parse_route_reason(d.pop("route_reason", UNSET))

        def _parse_input_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        input_tokens = _parse_input_tokens(d.pop("input_tokens", UNSET))

        def _parse_output_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        output_tokens = _parse_output_tokens(d.pop("output_tokens", UNSET))

        def _parse_total_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_tokens = _parse_total_tokens(d.pop("total_tokens", UNSET))

        def _parse_cache_read_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cache_read_tokens = _parse_cache_read_tokens(d.pop("cache_read_tokens", UNSET))

        def _parse_cache_write_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cache_write_tokens = _parse_cache_write_tokens(d.pop("cache_write_tokens", UNSET))

        def _parse_reasoning_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reasoning_tokens = _parse_reasoning_tokens(d.pop("reasoning_tokens", UNSET))

        def _parse_unattributed_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        unattributed_tokens = _parse_unattributed_tokens(d.pop("unattributed_tokens", UNSET))

        def _parse_cost(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        cost = _parse_cost(d.pop("cost", UNSET))

        def _parse_cost_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_status = _parse_cost_status(d.pop("cost_status", UNSET))

        def _parse_cost_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_reason = _parse_cost_reason(d.pop("cost_reason", UNSET))

        def _parse_duration_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_ms = _parse_duration_ms(d.pop("duration_ms", UNSET))

        def _parse_first_byte_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        first_byte_ms = _parse_first_byte_ms(d.pop("first_byte_ms", UNSET))

        def _parse_provider_request_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_request_id = _parse_provider_request_id(d.pop("provider_request_id", UNSET))

        def _parse_held_usd(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        held_usd = _parse_held_usd(d.pop("held_usd", UNSET))

        def _parse_held_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        held_tokens = _parse_held_tokens(d.pop("held_tokens", UNSET))

        def _parse_error_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_code = _parse_error_code(d.pop("error_code", UNSET))

        zdr = d.pop("zdr", UNSET)

        def _parse_zdr_sources(data: object) -> list[ZdrSource] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                zdr_sources_type_0 = []
                _zdr_sources_type_0 = data
                for zdr_sources_type_0_item_data in _zdr_sources_type_0:
                    zdr_sources_type_0_item = ZdrSource(zdr_sources_type_0_item_data)

                    zdr_sources_type_0.append(zdr_sources_type_0_item)

                return zdr_sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ZdrSource] | None | Unset, data)

        zdr_sources = _parse_zdr_sources(d.pop("zdr_sources", UNSET))

        def _parse_zdr_basis(data: object) -> None | Unset | ZdrBasis:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                zdr_basis_type_1 = ZdrBasis(data)

                return zdr_basis_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | ZdrBasis, data)

        zdr_basis = _parse_zdr_basis(d.pop("zdr_basis", UNSET))

        def _parse_zdr_request_changes(data: object) -> list[ZdrRequestChange] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                zdr_request_changes_type_0 = []
                _zdr_request_changes_type_0 = data
                for zdr_request_changes_type_0_item_data in _zdr_request_changes_type_0:
                    zdr_request_changes_type_0_item = ZdrRequestChange(zdr_request_changes_type_0_item_data)

                    zdr_request_changes_type_0.append(zdr_request_changes_type_0_item)

                return zdr_request_changes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ZdrRequestChange] | None | Unset, data)

        zdr_request_changes = _parse_zdr_request_changes(d.pop("zdr_request_changes", UNSET))

        usage_request = cls(
            id=id,
            occurred_at=occurred_at,
            project_id=project_id,
            key_id=key_id,
            kind=kind,
            provider=provider,
            model=model,
            format_=format_,
            attempts=attempts,
            usage_status=usage_status,
            requested_model=requested_model,
            served_model=served_model,
            status=status,
            streamed=streamed,
            attempt=attempt,
            fell_back=fell_back,
            route_reason=route_reason,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=total_tokens,
            cache_read_tokens=cache_read_tokens,
            cache_write_tokens=cache_write_tokens,
            reasoning_tokens=reasoning_tokens,
            unattributed_tokens=unattributed_tokens,
            cost=cost,
            cost_status=cost_status,
            cost_reason=cost_reason,
            duration_ms=duration_ms,
            first_byte_ms=first_byte_ms,
            provider_request_id=provider_request_id,
            held_usd=held_usd,
            held_tokens=held_tokens,
            error_code=error_code,
            zdr=zdr,
            zdr_sources=zdr_sources,
            zdr_basis=zdr_basis,
            zdr_request_changes=zdr_request_changes,
        )

        usage_request.additional_properties = d
        return usage_request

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
