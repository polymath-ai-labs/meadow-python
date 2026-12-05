from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.usage_model_stats_fallback_reasons import UsageModelStatsFallbackReasons
    from ..models.usage_percentiles import UsagePercentiles


T = TypeVar("T", bound="UsageModelStats")


@_attrs_define
class UsageModelStats:
    """One model at one provider, over the whole range.

    Attributes:
        requests (int): Model calls that passed authentication. Example: 40.
        requests_served (int): Model calls whose `outcome` is `succeeded`. A stream committed early answers status 200
            and can still fail, so the status does not decide this. Example: 40.
        requests_failed (int): Model calls whose `outcome` is `failed`: a provider or Meadow error, whatever status
            Meadow answered. Example: 1.
        requests_cut_by_limit (int): Model calls whose `outcome` is `cut_by_limit`: a key limit, a budget or an in-
            flight limit refused them. Example: 1.
        requests_cut_by_meadow (int): Model calls whose `outcome` is `cut_by_meadow`: Meadow ended them on a restart or
            deploy, at the stream cap, or after the provider sent nothing for too long (a `stream_cut` event). Example: 0.
        requests_cancelled_by_client (int): Model calls whose `outcome` is `cancelled_by_client`: the caller left or
            stopped reading first. Example: 0.
        input_tokens (int): Input tokens of measured calls, as the providers reported them. Includes tokens read from
            and written to a prompt cache. Example: 80000.
        output_tokens (int): Output tokens of measured calls: every token billed at the output price, reasoning
            included. When a provider leaves reasoning out of its output count and shows it only in its total (Gemini does),
            Meadow adds the difference here. Example: 9000.
        cache_read_tokens (int): The part of `input_tokens` read from a prompt cache. Example: 50000.
        cache_write_tokens (int): The part of `input_tokens` written to a prompt cache. Example: 6000.
        reasoning_tokens (int): The part of `output_tokens` that was reasoning, as on OpenAI and OpenRouter
            (`completion_tokens_details.reasoning_tokens`). Never above `output_tokens`. Example: 1000.
        estimated_requests (int): Served calls whose provider reported no token counts, or whose stream was cut before
            the counts arrived. Their cost is an estimate from the estimated tokens when the model has a list price, and
            unknown otherwise. Example: 1.
        estimated_input_tokens (int): Meadow's estimate of the input tokens of those calls, from the size of the
            request. Not in `input_tokens`. Example: 300.
        estimated_output_tokens (int): Meadow's estimate of their output tokens, from the size of the answer. Not in
            `output_tokens`. Example: 90.
        unmeasured_attempts (int): Attempts at a provider that received the request and may have billed it, though it
            did not answer the call: the caller left, the provider timed out, or Meadow moved to the next provider. Tokens
            and cost are unknown. Example: 1.
        model_cost (float): Cost of the model calls with a known cost, at list price: tokens times the price table, or
            the cost the provider reported (OpenRouter). Example: 0.1.
        sandboxes (int): Sandboxes that were alive at a provider at any time in the range. Example: 3.
        sandbox_seconds (float): Seconds sandboxes were alive at a provider inside the range by Meadow's own clock, from
            the create call to the confirmed delete. A sandbox that fell back from one provider to another counts on both
            while both held it. `sandbox_cost` can cover fewer seconds: see there. Example: 5000.
        gpu_seconds (float): Seconds times GPUs, for sandboxes with a GPU. Example: 0.
        sandbox_cost (float): What the providers reported billing for the sandboxes that ended inside the range, each
            counted whole in the range that holds its end. Daytona and Modal report dollars per sandbox. A sandbox still
            running adds nothing here. A create attempt the provider reports no usage for costs 0. Example: 0.2.
        cost (float): `model_cost` plus `sandbox_cost`. Example: 0.4.
        unknown_cost_records (int): Records with no cost: model calls that succeeded, or that a provider answered with
            tokens before they ended, with no price or no measured tokens; unmeasured attempts; and sandboxes that ended
            inside the range with no cost from the provider (a sandbox whose figure Meadow has not read yet). When this is
            above 0, `cost` is lower than what you were billed. Example: 2.
        provider (str): The provider that handled the calls. Example: anthropic.
        model (str): The model id Meadow sent to that provider. Example: claude-haiku-4-5-20251001.
        error_rate (float): `requests_failed` plus `requests_cut_by_meadow`, divided by `requests` less
            `requests_cancelled_by_client`, from 0 to 1. A call the caller left is in neither. A call a limit cut is in the
            total and not an error: it is in `requests_cut_by_limit`. Example: 0.05.
        tries (int): Tries at this provider and model, from the `attempts_detail` of every call in the range, a try for
            a call another provider then served included. Example: 40.
        tries_failed (int): The part of `tries` the provider failed: no answer (a timeout or a connection error), an
            answer Meadow could not use, a 429 or a 5xx, or an abandoned try that may have been billed. It counts what the
            provider did on each try, never the status Meadow answered the caller, so a stream committed early counts the
            same. A 529 that fell back to a provider that served is one failed try here and one succeeded call at the
            provider that served. Example: 1.
        fell_back (int): Served calls that this provider answered after an earlier provider in the route failed.
            Example: 0.
        fallback_rate (float): `fell_back` divided by `requests_served`. Example: 0.
        fallback_reasons (UsageModelStatsFallbackReasons): Why the first provider in the route failed, by reason code,
            with the number of calls. The codes are the ones in `error.attempts[].reason`. Example: {'rate_limited': 3}.
        cache_read_share (float): `cache_read_tokens` divided by `input_tokens`: the share of measured input that came
            from a prompt cache. Example: 0.6.
        latency_ms (UsagePercentiles): The median, the 95th and the 99th percentile of a duration in milliseconds. All
            three are 0 when no call had the duration recorded.
        first_byte_ms (UsagePercentiles): The median, the 95th and the 99th percentile of a duration in milliseconds.
            All three are 0 when no call had the duration recorded.
    """

    requests: int
    requests_served: int
    requests_failed: int
    requests_cut_by_limit: int
    requests_cut_by_meadow: int
    requests_cancelled_by_client: int
    input_tokens: int
    output_tokens: int
    cache_read_tokens: int
    cache_write_tokens: int
    reasoning_tokens: int
    estimated_requests: int
    estimated_input_tokens: int
    estimated_output_tokens: int
    unmeasured_attempts: int
    model_cost: float
    sandboxes: int
    sandbox_seconds: float
    gpu_seconds: float
    sandbox_cost: float
    cost: float
    unknown_cost_records: int
    provider: str
    model: str
    error_rate: float
    tries: int
    tries_failed: int
    fell_back: int
    fallback_rate: float
    fallback_reasons: UsageModelStatsFallbackReasons
    cache_read_share: float
    latency_ms: UsagePercentiles
    first_byte_ms: UsagePercentiles
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        requests = self.requests

        requests_served = self.requests_served

        requests_failed = self.requests_failed

        requests_cut_by_limit = self.requests_cut_by_limit

        requests_cut_by_meadow = self.requests_cut_by_meadow

        requests_cancelled_by_client = self.requests_cancelled_by_client

        input_tokens = self.input_tokens

        output_tokens = self.output_tokens

        cache_read_tokens = self.cache_read_tokens

        cache_write_tokens = self.cache_write_tokens

        reasoning_tokens = self.reasoning_tokens

        estimated_requests = self.estimated_requests

        estimated_input_tokens = self.estimated_input_tokens

        estimated_output_tokens = self.estimated_output_tokens

        unmeasured_attempts = self.unmeasured_attempts

        model_cost = self.model_cost

        sandboxes = self.sandboxes

        sandbox_seconds = self.sandbox_seconds

        gpu_seconds = self.gpu_seconds

        sandbox_cost = self.sandbox_cost

        cost = self.cost

        unknown_cost_records = self.unknown_cost_records

        provider = self.provider

        model = self.model

        error_rate = self.error_rate

        tries = self.tries

        tries_failed = self.tries_failed

        fell_back = self.fell_back

        fallback_rate = self.fallback_rate

        fallback_reasons = self.fallback_reasons.to_dict()

        cache_read_share = self.cache_read_share

        latency_ms = self.latency_ms.to_dict()

        first_byte_ms = self.first_byte_ms.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "requests": requests,
                "requests_served": requests_served,
                "requests_failed": requests_failed,
                "requests_cut_by_limit": requests_cut_by_limit,
                "requests_cut_by_meadow": requests_cut_by_meadow,
                "requests_cancelled_by_client": requests_cancelled_by_client,
                "input_tokens": input_tokens,
                "output_tokens": output_tokens,
                "cache_read_tokens": cache_read_tokens,
                "cache_write_tokens": cache_write_tokens,
                "reasoning_tokens": reasoning_tokens,
                "estimated_requests": estimated_requests,
                "estimated_input_tokens": estimated_input_tokens,
                "estimated_output_tokens": estimated_output_tokens,
                "unmeasured_attempts": unmeasured_attempts,
                "model_cost": model_cost,
                "sandboxes": sandboxes,
                "sandbox_seconds": sandbox_seconds,
                "gpu_seconds": gpu_seconds,
                "sandbox_cost": sandbox_cost,
                "cost": cost,
                "unknown_cost_records": unknown_cost_records,
                "provider": provider,
                "model": model,
                "error_rate": error_rate,
                "tries": tries,
                "tries_failed": tries_failed,
                "fell_back": fell_back,
                "fallback_rate": fallback_rate,
                "fallback_reasons": fallback_reasons,
                "cache_read_share": cache_read_share,
                "latency_ms": latency_ms,
                "first_byte_ms": first_byte_ms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.usage_model_stats_fallback_reasons import UsageModelStatsFallbackReasons  # noqa: PLC0415
        from ..models.usage_percentiles import UsagePercentiles  # noqa: PLC0415

        d = dict(src_dict)
        requests = d.pop("requests")

        requests_served = d.pop("requests_served")

        requests_failed = d.pop("requests_failed")

        requests_cut_by_limit = d.pop("requests_cut_by_limit")

        requests_cut_by_meadow = d.pop("requests_cut_by_meadow")

        requests_cancelled_by_client = d.pop("requests_cancelled_by_client")

        input_tokens = d.pop("input_tokens")

        output_tokens = d.pop("output_tokens")

        cache_read_tokens = d.pop("cache_read_tokens")

        cache_write_tokens = d.pop("cache_write_tokens")

        reasoning_tokens = d.pop("reasoning_tokens")

        estimated_requests = d.pop("estimated_requests")

        estimated_input_tokens = d.pop("estimated_input_tokens")

        estimated_output_tokens = d.pop("estimated_output_tokens")

        unmeasured_attempts = d.pop("unmeasured_attempts")

        model_cost = d.pop("model_cost")

        sandboxes = d.pop("sandboxes")

        sandbox_seconds = d.pop("sandbox_seconds")

        gpu_seconds = d.pop("gpu_seconds")

        sandbox_cost = d.pop("sandbox_cost")

        cost = d.pop("cost")

        unknown_cost_records = d.pop("unknown_cost_records")

        provider = d.pop("provider")

        model = d.pop("model")

        error_rate = d.pop("error_rate")

        tries = d.pop("tries")

        tries_failed = d.pop("tries_failed")

        fell_back = d.pop("fell_back")

        fallback_rate = d.pop("fallback_rate")

        fallback_reasons = UsageModelStatsFallbackReasons.from_dict(d.pop("fallback_reasons"))

        cache_read_share = d.pop("cache_read_share")

        latency_ms = UsagePercentiles.from_dict(d.pop("latency_ms"))

        first_byte_ms = UsagePercentiles.from_dict(d.pop("first_byte_ms"))

        usage_model_stats = cls(
            requests=requests,
            requests_served=requests_served,
            requests_failed=requests_failed,
            requests_cut_by_limit=requests_cut_by_limit,
            requests_cut_by_meadow=requests_cut_by_meadow,
            requests_cancelled_by_client=requests_cancelled_by_client,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            cache_read_tokens=cache_read_tokens,
            cache_write_tokens=cache_write_tokens,
            reasoning_tokens=reasoning_tokens,
            estimated_requests=estimated_requests,
            estimated_input_tokens=estimated_input_tokens,
            estimated_output_tokens=estimated_output_tokens,
            unmeasured_attempts=unmeasured_attempts,
            model_cost=model_cost,
            sandboxes=sandboxes,
            sandbox_seconds=sandbox_seconds,
            gpu_seconds=gpu_seconds,
            sandbox_cost=sandbox_cost,
            cost=cost,
            unknown_cost_records=unknown_cost_records,
            provider=provider,
            model=model,
            error_rate=error_rate,
            tries=tries,
            tries_failed=tries_failed,
            fell_back=fell_back,
            fallback_rate=fallback_rate,
            fallback_reasons=fallback_reasons,
            cache_read_share=cache_read_share,
            latency_ms=latency_ms,
            first_byte_ms=first_byte_ms,
        )

        usage_model_stats.additional_properties = d
        return usage_model_stats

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
