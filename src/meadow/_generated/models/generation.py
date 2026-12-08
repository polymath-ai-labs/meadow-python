from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.call_outcome import CallOutcome
from ..models.generation_api_type import GenerationApiType
from ..models.generation_data_region import GenerationDataRegion
from ..models.zdr_basis import ZdrBasis
from ..models.zdr_request_change import ZdrRequestChange
from ..models.zdr_source import ZdrSource

if TYPE_CHECKING:
    from ..models.attempt_trail_entry import AttemptTrailEntry


T = TypeVar("T", bound="Generation")


@_attrs_define
class Generation:
    """OpenRouter's generation fields, filled from Meadow's record of the call, then
    Meadow's own fields. Each OpenRouter field keeps its name and type. A field Meadow
    has no data for is `null`, and `origin` is `""`.

        Attributes:
            id (str): Meadow's request id for the call, the `x-request-id` it returned. Example:
                req_000000000000000000000138.
            upstream_id (None | str): The `id` in the provider's answer. `null` when no provider answered. Example:
                msg_000000000000000000000139.
            total_cost (float | None): US dollars: what the call cost at the provider, the same as
                `upstream_inference_cost`, since Meadow adds no fee. `null` when the cost is unknown. OpenRouter never returns
                `null` here. Example: 0.002.
            cache_discount (float | None): Always `null`. Meadow prices cache reads at their own rate in `total_cost`.
            upstream_inference_cost (float | None): US dollars the provider charges for the call, as Meadow measured or
                estimated it: `cost_status` says which. `null` when unknown. Example: 0.002.
            created_at (datetime.datetime): When Meadow received the call. Example: 2026-01-01T00:31:00Z.
            model (str): The model the request named, as Meadow resolved it. `provider_model_id` is the id sent to the
                provider. Example: claude-haiku-4-5-20251001.
            app_id (None): Always `null`. Meadow has no apps.
            streamed (bool | None):  Example: True.
            cancelled (bool | None): True when the caller left before the answer ended: `outcome` is `cancelled_by_client`.
                Example: False.
            provider_name (None | str): The Meadow provider that answered, or the last one tried: `anthropic`, `openai`,
                `google`, `bedrock` and so on. OpenRouter writes a display name here. `null` when no provider was reached.
                Example: anthropic.
            latency (float | None): Milliseconds from the call arriving to the last byte sent. Example: 2000.
            moderation_latency (None): Always `null`. Meadow does no moderation.
            generation_time (float | None): Milliseconds from the first byte of the answer to the last. `null` when no
                answer came. Example: 1000.
            finish_reason (None | str): Why the answer ended, in OpenRouter's set: `stop`, `length`, `tool_calls`,
                `content_filter` or `error`. A reason outside the set is passed on as the provider wrote it, as OpenRouter does.
                `null` when the provider gave none, such as on a failed call or a stream that was cut. Example: stop.
            service_tier (None | str): The service tier the provider reported serving the call on. Example: standard.
            tokens_prompt (int | None): Prompt tokens, cache reads and writes included. The same as `input_tokens` on `GET
                /v1/usage/requests`. Example: 2000.
            tokens_completion (int | None): Tokens billed at the output price, reasoning included. The same as
                `output_tokens` on `GET /v1/usage/requests`. Example: 200.
            native_tokens_prompt (int | None): The same as `tokens_prompt`. Meadow's counts are the provider's own. Example:
                2000.
            native_tokens_completion (int | None): The same as `tokens_completion`. Example: 200.
            native_tokens_completion_images (None): Always `null`. Meadow does not count image output tokens.
            native_tokens_reasoning (int | None): The part of `tokens_completion` that was reasoning.
            native_tokens_cached (int | None): The part of `tokens_prompt` read from a prompt cache. Example: 1000.
            num_media_prompt (None): Always `null`. Meadow stores nothing about the prompt's content.
            num_input_audio_prompt (None): Always `null`.
            num_media_completion (None): Always `null`.
            num_search_results (int | None): Web searches the provider ran for the call and reported. `null` when none were
                reported.
            num_fetches (None): Always `null`.
            web_search_engine (None): Always `null`. Meadow runs no search of its own.
            origin (str): Always `""`. Meadow does not store the `Origin` header.
            usage (float): US dollars Meadow charged for the call: always 0. Meadow does no billing. The provider bills you
                directly; see `upstream_inference_cost`. Example: 0.
            is_byok (bool): Always `true`. Every call uses your own provider key. Example: True.
            native_finish_reason (None | str): Why the answer ended, as the provider wrote it: `finish_reason` on Chat
                Completions, `stop_reason` on Messages, `status` or `incomplete_details.reason` on Responses, `finishReason` or
                `blockReason` on Gemini. Example: end_turn.
            external_user (None): Always `null`. Meadow does not store the request's `user`.
            api_type (GenerationApiType): Always `completions`. Meadow serves model calls only. Example: completions.
            preset_id (None): Always `null`. Meadow has no presets yet.
            router (None): Always `null`.
            provider_responses (None): Always `null`. `attempts` and `fell_back` say whether a provider failed first.
            user_agent (None): Always `null`. Meadow does not store request headers.
            http_referer (None): Always `null`.
            data_region (GenerationDataRegion): Always `global`. Meadow has no regional routing. Example: global.
            workspace_id (str): The project of the key that made the call. A Meadow project is the closest thing to an
                OpenRouter workspace. Example: prj_0000223e.
            request_id (str): The same as `id`. Example: req_000000000000000000000138.
            session_id (None): Always `null`.
            response_cache_source_id (None): Always `null`. Meadow caches no responses.
            project_id (str): Meadow. The project of the key that made the call. Example: prj_0000223e.
            key_id (str): Meadow. The key that made the call. Example: key_00009946.
            provider_model_id (str): Meadow. The model id Meadow sent to the provider. Example: claude-haiku-4-5-20251001.
            format_ (str): Meadow. `chat_completions`, `messages`, `responses`, `generate_content`, `embeddings`,
                `embed_content`, `moderations`, `interactions`, or a specialized route: `completions`, `decisions`, `systemone`,
                `tools.ocr`, `tools.search`, `tools.fetch`, `documents.search`, `music` or `virtual_try_on`. Example: messages.
            status (int | None): Meadow. The HTTP status Meadow answered the caller. 499 when the caller left before Meadow
                sent the response headers. A caller that left after the headers keeps the status Meadow sent, such as 200, and
                `outcome` is `cancelled_by_client`. It does not say whether the call worked: a stream committed early answers
                200 and can still fail. Read `outcome`. Example: 200.
            outcome (CallOutcome): How the call ended. Read this, never the HTTP status, to learn whether a call
                worked: a stream committed early answers 200 before any provider event and can
                still fail.

                - `succeeded`: the call worked. `error_code` is `null`.
                - `failed`: the call failed. `error_code` says why: Meadow's code, or
                  `provider_error` for a provider's error passed on as written, or
                  `stream_failed` for a provider stream that broke after it started.
                - `cut_by_limit`: a key limit, a budget or an in-flight limit refused it.
                - `cut_by_meadow`: Meadow ended it: a restart or deploy, the stream cap, or a
                  provider that sent nothing for too long (the `stream_cut` event).
                - `cancelled_by_client`: the caller left or stopped reading first.

                On an `abandoned_attempt` record the outcome is the try's own: `failed`, or
                `cancelled_by_client` when the caller left after Meadow sent it, or
                `cut_by_meadow` when Meadow stopped during the call. A failed call keeps the
                cost a provider billed for it.
                 Example: succeeded.
            last_provider_status (int | None): Meadow. The HTTP status the provider answered on the last try. `null` when
                that try got no answer (a timeout or a connection error) and on calls no provider was tried for. Example: 200.
            committed_early (bool): Meadow. True when Meadow sent status 200 and the stream headers before the first
                provider event, because the provider was silent for 15 seconds (`stream-early-commit-*` flags). `status` is then
                200 whether or not the call worked. Example: False.
            attempts (int): Meadow. Providers tried for the call. Example: 1.
            fell_back (bool | None): Meadow. True when an earlier provider failed and this one answered. Example: False.
            first_byte_ms (int | None): Meadow. Milliseconds from the call arriving to the first byte of the answer.
                Example: 600.
            cost_status (None | str): Meadow. How the cost was found, as on `GET /v1/usage/requests`: `price_table`,
                `provider_reported`, `price_estimated`, `price_unknown` and so on. Example: price_table.
            cost_reason (None | str): Meadow. Why the cost is unknown or an estimate, as on `GET /v1/usage/requests`.
            error_code (None | str): Meadow. The `error.code` Meadow answered with when it refused or failed the call, such
                as `key_request_limit_exceeded` or `budget_exceeded`. `provider_error` for a provider error passed through as
                written: read `last_provider_status` for the provider's status. `null` for a served call and for calls before
                2026-11-30.
            zdr (bool): Meadow. True when the call was handled under zero data retention (ZDR): Meadow kept no request or
                response content and routed the call only to a provider key eligible under ZDR. It describes what Meadow did;
                your provider's retention is set by your account with that provider. False for calls before 2026-12-04. Example:
                False.
            zdr_sources (list[ZdrSource] | None): Meadow. The settings that turned ZDR on for the call: the project's `zdr`,
                the key's own or inherited `zdr`, or the request's `provider.zdr`. `null` when the call was not ZDR.
            zdr_basis (None | ZdrBasis): Meadow. On a ZDR call a provider key served: why that key was eligible.
                `provider_default` means the provider's own pages say the format and model are not stored by default; `attested`
                means you attested the key's account; `verified` means Meadow also read the setting with the stored key. `null`
                otherwise.
            zdr_request_changes (list[ZdrRequestChange] | None): Meadow. The fields and headers Meadow wrote into a ZDR call
                to ask the provider not to store it: `store_false` (`store: false`), `openrouter_zdr` (OpenRouter's
                `provider.zdr: true` and `provider.data_collection: "deny"`), `fal_no_store_io` (`X-Fal-Store-IO: 0`),
                `isoquant_zdr` (Isoquant's `Isoquant-ZDR: required` header), `experientiallabs_zdr` (Experiential Labs's
                `provider.zdr: true`, `X-Gateway-ZDR: true`, `X-Explabs-Storage: none`, and `X-Explabs-Cache: false`), and
                `morse_min_privacy_private` (Morse's `provider.min_privacy: "private"`). `null` when it wrote none.
            provider_key_name (None | str): Meadow. The name of the stored provider key that served the call. `null` when no
                key served it. Example: default.
            attempts_detail (list[AttemptTrailEntry] | None): Meadow. Every try of the call, in order, the one that served
                last. `null` on calls recorded before 2026-12-04 and on image, speech and rerank calls.
    """

    id: str
    upstream_id: None | str
    total_cost: float | None
    cache_discount: float | None
    upstream_inference_cost: float | None
    created_at: datetime.datetime
    model: str
    app_id: None
    streamed: bool | None
    cancelled: bool | None
    provider_name: None | str
    latency: float | None
    moderation_latency: None
    generation_time: float | None
    finish_reason: None | str
    service_tier: None | str
    tokens_prompt: int | None
    tokens_completion: int | None
    native_tokens_prompt: int | None
    native_tokens_completion: int | None
    native_tokens_completion_images: None
    native_tokens_reasoning: int | None
    native_tokens_cached: int | None
    num_media_prompt: None
    num_input_audio_prompt: None
    num_media_completion: None
    num_search_results: int | None
    num_fetches: None
    web_search_engine: None
    origin: str
    usage: float
    is_byok: bool
    native_finish_reason: None | str
    external_user: None
    api_type: GenerationApiType
    preset_id: None
    router: None
    provider_responses: None
    user_agent: None
    http_referer: None
    data_region: GenerationDataRegion
    workspace_id: str
    request_id: str
    session_id: None
    response_cache_source_id: None
    project_id: str
    key_id: str
    provider_model_id: str
    format_: str
    status: int | None
    outcome: CallOutcome
    last_provider_status: int | None
    committed_early: bool
    attempts: int
    fell_back: bool | None
    first_byte_ms: int | None
    cost_status: None | str
    cost_reason: None | str
    error_code: None | str
    zdr: bool
    zdr_sources: list[ZdrSource] | None
    zdr_basis: None | ZdrBasis
    zdr_request_changes: list[ZdrRequestChange] | None
    provider_key_name: None | str
    attempts_detail: list[AttemptTrailEntry] | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        upstream_id: None | str
        upstream_id = self.upstream_id

        total_cost: float | None
        total_cost = self.total_cost

        cache_discount: float | None
        cache_discount = self.cache_discount

        upstream_inference_cost: float | None
        upstream_inference_cost = self.upstream_inference_cost

        created_at = self.created_at.isoformat()

        model = self.model

        app_id: None
        app_id = self.app_id

        streamed: bool | None
        streamed = self.streamed

        cancelled: bool | None
        cancelled = self.cancelled

        provider_name: None | str
        provider_name = self.provider_name

        latency: float | None
        latency = self.latency

        moderation_latency: None
        moderation_latency = self.moderation_latency

        generation_time: float | None
        generation_time = self.generation_time

        finish_reason: None | str
        finish_reason = self.finish_reason

        service_tier: None | str
        service_tier = self.service_tier

        tokens_prompt: int | None
        tokens_prompt = self.tokens_prompt

        tokens_completion: int | None
        tokens_completion = self.tokens_completion

        native_tokens_prompt: int | None
        native_tokens_prompt = self.native_tokens_prompt

        native_tokens_completion: int | None
        native_tokens_completion = self.native_tokens_completion

        native_tokens_completion_images: None
        native_tokens_completion_images = self.native_tokens_completion_images

        native_tokens_reasoning: int | None
        native_tokens_reasoning = self.native_tokens_reasoning

        native_tokens_cached: int | None
        native_tokens_cached = self.native_tokens_cached

        num_media_prompt: None
        num_media_prompt = self.num_media_prompt

        num_input_audio_prompt: None
        num_input_audio_prompt = self.num_input_audio_prompt

        num_media_completion: None
        num_media_completion = self.num_media_completion

        num_search_results: int | None
        num_search_results = self.num_search_results

        num_fetches: None
        num_fetches = self.num_fetches

        web_search_engine: None
        web_search_engine = self.web_search_engine

        origin = self.origin

        usage = self.usage

        is_byok = self.is_byok

        native_finish_reason: None | str
        native_finish_reason = self.native_finish_reason

        external_user: None
        external_user = self.external_user

        api_type = self.api_type.value

        preset_id: None
        preset_id = self.preset_id

        router: None
        router = self.router

        provider_responses: None
        provider_responses = self.provider_responses

        user_agent: None
        user_agent = self.user_agent

        http_referer: None
        http_referer = self.http_referer

        data_region = self.data_region.value

        workspace_id = self.workspace_id

        request_id = self.request_id

        session_id: None
        session_id = self.session_id

        response_cache_source_id: None
        response_cache_source_id = self.response_cache_source_id

        project_id = self.project_id

        key_id = self.key_id

        provider_model_id = self.provider_model_id

        format_ = self.format_

        status: int | None
        status = self.status

        outcome = self.outcome.value

        last_provider_status: int | None
        last_provider_status = self.last_provider_status

        committed_early = self.committed_early

        attempts = self.attempts

        fell_back: bool | None
        fell_back = self.fell_back

        first_byte_ms: int | None
        first_byte_ms = self.first_byte_ms

        cost_status: None | str
        cost_status = self.cost_status

        cost_reason: None | str
        cost_reason = self.cost_reason

        error_code: None | str
        error_code = self.error_code

        zdr = self.zdr

        zdr_sources: list[str] | None
        if isinstance(self.zdr_sources, list):
            zdr_sources = []
            for zdr_sources_type_0_item_data in self.zdr_sources:
                zdr_sources_type_0_item = zdr_sources_type_0_item_data.value
                zdr_sources.append(zdr_sources_type_0_item)

        else:
            zdr_sources = self.zdr_sources

        zdr_basis: None | str
        if isinstance(self.zdr_basis, ZdrBasis):
            zdr_basis = self.zdr_basis.value
        else:
            zdr_basis = self.zdr_basis

        zdr_request_changes: list[str] | None
        if isinstance(self.zdr_request_changes, list):
            zdr_request_changes = []
            for zdr_request_changes_type_0_item_data in self.zdr_request_changes:
                zdr_request_changes_type_0_item = zdr_request_changes_type_0_item_data.value
                zdr_request_changes.append(zdr_request_changes_type_0_item)

        else:
            zdr_request_changes = self.zdr_request_changes

        provider_key_name: None | str
        provider_key_name = self.provider_key_name

        attempts_detail: list[dict[str, Any]] | None
        if isinstance(self.attempts_detail, list):
            attempts_detail = []
            for attempts_detail_type_0_item_data in self.attempts_detail:
                attempts_detail_type_0_item = attempts_detail_type_0_item_data.to_dict()
                attempts_detail.append(attempts_detail_type_0_item)

        else:
            attempts_detail = self.attempts_detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "upstream_id": upstream_id,
                "total_cost": total_cost,
                "cache_discount": cache_discount,
                "upstream_inference_cost": upstream_inference_cost,
                "created_at": created_at,
                "model": model,
                "app_id": app_id,
                "streamed": streamed,
                "cancelled": cancelled,
                "provider_name": provider_name,
                "latency": latency,
                "moderation_latency": moderation_latency,
                "generation_time": generation_time,
                "finish_reason": finish_reason,
                "service_tier": service_tier,
                "tokens_prompt": tokens_prompt,
                "tokens_completion": tokens_completion,
                "native_tokens_prompt": native_tokens_prompt,
                "native_tokens_completion": native_tokens_completion,
                "native_tokens_completion_images": native_tokens_completion_images,
                "native_tokens_reasoning": native_tokens_reasoning,
                "native_tokens_cached": native_tokens_cached,
                "num_media_prompt": num_media_prompt,
                "num_input_audio_prompt": num_input_audio_prompt,
                "num_media_completion": num_media_completion,
                "num_search_results": num_search_results,
                "num_fetches": num_fetches,
                "web_search_engine": web_search_engine,
                "origin": origin,
                "usage": usage,
                "is_byok": is_byok,
                "native_finish_reason": native_finish_reason,
                "external_user": external_user,
                "api_type": api_type,
                "preset_id": preset_id,
                "router": router,
                "provider_responses": provider_responses,
                "user_agent": user_agent,
                "http_referer": http_referer,
                "data_region": data_region,
                "workspace_id": workspace_id,
                "request_id": request_id,
                "session_id": session_id,
                "response_cache_source_id": response_cache_source_id,
                "project_id": project_id,
                "key_id": key_id,
                "provider_model_id": provider_model_id,
                "format": format_,
                "status": status,
                "outcome": outcome,
                "last_provider_status": last_provider_status,
                "committed_early": committed_early,
                "attempts": attempts,
                "fell_back": fell_back,
                "first_byte_ms": first_byte_ms,
                "cost_status": cost_status,
                "cost_reason": cost_reason,
                "error_code": error_code,
                "zdr": zdr,
                "zdr_sources": zdr_sources,
                "zdr_basis": zdr_basis,
                "zdr_request_changes": zdr_request_changes,
                "provider_key_name": provider_key_name,
                "attempts_detail": attempts_detail,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attempt_trail_entry import AttemptTrailEntry  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_upstream_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        upstream_id = _parse_upstream_id(d.pop("upstream_id"))

        def _parse_total_cost(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        total_cost = _parse_total_cost(d.pop("total_cost"))

        def _parse_cache_discount(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        cache_discount = _parse_cache_discount(d.pop("cache_discount"))

        def _parse_upstream_inference_cost(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        upstream_inference_cost = _parse_upstream_inference_cost(d.pop("upstream_inference_cost"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        model = d.pop("model")

        def _parse_app_id(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        app_id = _parse_app_id(d.pop("app_id"))

        def _parse_streamed(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        streamed = _parse_streamed(d.pop("streamed"))

        def _parse_cancelled(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        cancelled = _parse_cancelled(d.pop("cancelled"))

        def _parse_provider_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider_name = _parse_provider_name(d.pop("provider_name"))

        def _parse_latency(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        latency = _parse_latency(d.pop("latency"))

        def _parse_moderation_latency(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        moderation_latency = _parse_moderation_latency(d.pop("moderation_latency"))

        def _parse_generation_time(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        generation_time = _parse_generation_time(d.pop("generation_time"))

        def _parse_finish_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        finish_reason = _parse_finish_reason(d.pop("finish_reason"))

        def _parse_service_tier(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_tier = _parse_service_tier(d.pop("service_tier"))

        def _parse_tokens_prompt(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        tokens_prompt = _parse_tokens_prompt(d.pop("tokens_prompt"))

        def _parse_tokens_completion(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        tokens_completion = _parse_tokens_completion(d.pop("tokens_completion"))

        def _parse_native_tokens_prompt(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        native_tokens_prompt = _parse_native_tokens_prompt(d.pop("native_tokens_prompt"))

        def _parse_native_tokens_completion(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        native_tokens_completion = _parse_native_tokens_completion(d.pop("native_tokens_completion"))

        def _parse_native_tokens_completion_images(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        native_tokens_completion_images = _parse_native_tokens_completion_images(
            d.pop("native_tokens_completion_images")
        )

        def _parse_native_tokens_reasoning(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        native_tokens_reasoning = _parse_native_tokens_reasoning(d.pop("native_tokens_reasoning"))

        def _parse_native_tokens_cached(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        native_tokens_cached = _parse_native_tokens_cached(d.pop("native_tokens_cached"))

        def _parse_num_media_prompt(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        num_media_prompt = _parse_num_media_prompt(d.pop("num_media_prompt"))

        def _parse_num_input_audio_prompt(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        num_input_audio_prompt = _parse_num_input_audio_prompt(d.pop("num_input_audio_prompt"))

        def _parse_num_media_completion(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        num_media_completion = _parse_num_media_completion(d.pop("num_media_completion"))

        def _parse_num_search_results(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        num_search_results = _parse_num_search_results(d.pop("num_search_results"))

        def _parse_num_fetches(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        num_fetches = _parse_num_fetches(d.pop("num_fetches"))

        def _parse_web_search_engine(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        web_search_engine = _parse_web_search_engine(d.pop("web_search_engine"))

        origin = d.pop("origin")

        usage = d.pop("usage")

        is_byok = d.pop("is_byok")

        def _parse_native_finish_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        native_finish_reason = _parse_native_finish_reason(d.pop("native_finish_reason"))

        def _parse_external_user(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        external_user = _parse_external_user(d.pop("external_user"))

        api_type = GenerationApiType(d.pop("api_type"))

        def _parse_preset_id(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        preset_id = _parse_preset_id(d.pop("preset_id"))

        def _parse_router(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        router = _parse_router(d.pop("router"))

        def _parse_provider_responses(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        provider_responses = _parse_provider_responses(d.pop("provider_responses"))

        def _parse_user_agent(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        user_agent = _parse_user_agent(d.pop("user_agent"))

        def _parse_http_referer(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        http_referer = _parse_http_referer(d.pop("http_referer"))

        data_region = GenerationDataRegion(d.pop("data_region"))

        workspace_id = d.pop("workspace_id")

        request_id = d.pop("request_id")

        def _parse_session_id(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        session_id = _parse_session_id(d.pop("session_id"))

        def _parse_response_cache_source_id(data: object) -> None:
            if data is None:
                return data
            return cast(None, data)

        response_cache_source_id = _parse_response_cache_source_id(d.pop("response_cache_source_id"))

        project_id = d.pop("project_id")

        key_id = d.pop("key_id")

        provider_model_id = d.pop("provider_model_id")

        format_ = d.pop("format")

        def _parse_status(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        status = _parse_status(d.pop("status"))

        outcome = CallOutcome(d.pop("outcome"))

        def _parse_last_provider_status(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        last_provider_status = _parse_last_provider_status(d.pop("last_provider_status"))

        committed_early = d.pop("committed_early")

        attempts = d.pop("attempts")

        def _parse_fell_back(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        fell_back = _parse_fell_back(d.pop("fell_back"))

        def _parse_first_byte_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        first_byte_ms = _parse_first_byte_ms(d.pop("first_byte_ms"))

        def _parse_cost_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost_status = _parse_cost_status(d.pop("cost_status"))

        def _parse_cost_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost_reason = _parse_cost_reason(d.pop("cost_reason"))

        def _parse_error_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_code = _parse_error_code(d.pop("error_code"))

        zdr = d.pop("zdr")

        def _parse_zdr_sources(data: object) -> list[ZdrSource] | None:
            if data is None:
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
            return cast(list[ZdrSource] | None, data)

        zdr_sources = _parse_zdr_sources(d.pop("zdr_sources"))

        def _parse_zdr_basis(data: object) -> None | ZdrBasis:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                zdr_basis_type_1 = ZdrBasis(data)

                return zdr_basis_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ZdrBasis, data)

        zdr_basis = _parse_zdr_basis(d.pop("zdr_basis"))

        def _parse_zdr_request_changes(data: object) -> list[ZdrRequestChange] | None:
            if data is None:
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
            return cast(list[ZdrRequestChange] | None, data)

        zdr_request_changes = _parse_zdr_request_changes(d.pop("zdr_request_changes"))

        def _parse_provider_key_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        provider_key_name = _parse_provider_key_name(d.pop("provider_key_name"))

        def _parse_attempts_detail(data: object) -> list[AttemptTrailEntry] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                attempts_detail_type_0 = []
                _attempts_detail_type_0 = data
                for attempts_detail_type_0_item_data in _attempts_detail_type_0:
                    attempts_detail_type_0_item = AttemptTrailEntry.from_dict(attempts_detail_type_0_item_data)

                    attempts_detail_type_0.append(attempts_detail_type_0_item)

                return attempts_detail_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AttemptTrailEntry] | None, data)

        attempts_detail = _parse_attempts_detail(d.pop("attempts_detail"))

        generation = cls(
            id=id,
            upstream_id=upstream_id,
            total_cost=total_cost,
            cache_discount=cache_discount,
            upstream_inference_cost=upstream_inference_cost,
            created_at=created_at,
            model=model,
            app_id=app_id,
            streamed=streamed,
            cancelled=cancelled,
            provider_name=provider_name,
            latency=latency,
            moderation_latency=moderation_latency,
            generation_time=generation_time,
            finish_reason=finish_reason,
            service_tier=service_tier,
            tokens_prompt=tokens_prompt,
            tokens_completion=tokens_completion,
            native_tokens_prompt=native_tokens_prompt,
            native_tokens_completion=native_tokens_completion,
            native_tokens_completion_images=native_tokens_completion_images,
            native_tokens_reasoning=native_tokens_reasoning,
            native_tokens_cached=native_tokens_cached,
            num_media_prompt=num_media_prompt,
            num_input_audio_prompt=num_input_audio_prompt,
            num_media_completion=num_media_completion,
            num_search_results=num_search_results,
            num_fetches=num_fetches,
            web_search_engine=web_search_engine,
            origin=origin,
            usage=usage,
            is_byok=is_byok,
            native_finish_reason=native_finish_reason,
            external_user=external_user,
            api_type=api_type,
            preset_id=preset_id,
            router=router,
            provider_responses=provider_responses,
            user_agent=user_agent,
            http_referer=http_referer,
            data_region=data_region,
            workspace_id=workspace_id,
            request_id=request_id,
            session_id=session_id,
            response_cache_source_id=response_cache_source_id,
            project_id=project_id,
            key_id=key_id,
            provider_model_id=provider_model_id,
            format_=format_,
            status=status,
            outcome=outcome,
            last_provider_status=last_provider_status,
            committed_early=committed_early,
            attempts=attempts,
            fell_back=fell_back,
            first_byte_ms=first_byte_ms,
            cost_status=cost_status,
            cost_reason=cost_reason,
            error_code=error_code,
            zdr=zdr,
            zdr_sources=zdr_sources,
            zdr_basis=zdr_basis,
            zdr_request_changes=zdr_request_changes,
            provider_key_name=provider_key_name,
            attempts_detail=attempts_detail,
        )

        generation.additional_properties = d
        return generation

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
