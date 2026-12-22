from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.machine_model_access_allowed_providers_item import MachineModelAccessAllowedProvidersItem
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineModelAccess")


@_attrs_define
class MachineModelAccess:
    """Mint a machine-bound Meadow API key scoped strictly to `models` and inject standard
    SDK environment variables into the machine (`MEADOW_API_KEY`, `MEADOW_BASE_URL`,
    `OPENAI_API_KEY`, `OPENAI_BASE_URL`, `ANTHROPIC_API_KEY`, `ANTHROPIC_BASE_URL`,
    `GEMINI_API_KEY` and `GOOGLE_GEMINI_BASE_URL`). When combined with `agent` or
    `agents`, Meadow still injects `MEADOW_API_KEY`, `MEADOW_BASE_URL` and every
    non-conflicting SDK alias, omits default SDK aliases that conflict with the
    requested agents (`ANTHROPIC_API_KEY` and `ANTHROPIC_BASE_URL` for `claude-code`;
    `GEMINI_API_KEY` and `GOOGLE_GEMINI_BASE_URL` for `antigravity`), and writes each
    agent's mode 0600 sign-in file separately. When combined with `profile`, Meadow
    injects `MEADOW_API_KEY` and `MEADOW_BASE_URL`, suppresses implicit default SDK
    aliases, and configures each `project_relay` harness directly. Pass `{}` to inherit
    the calling key's bounds without extra limits. The caller needs both `machines` and
    `models` scopes.
    Raw provider keys never enter the machine, the minted key is revoked when the
    machine ends, and snapshots, forks and persistent copies of the machine are refused.

    Returns 400 if any injected variable is also set in `env` or `machine_secrets`, if
    `env` sets a variable that conflicts with a requested agent, if `sidecars` or
    `proxy_traffic_via_sidecar` is set, or if `network` blocks Meadow's configured
    public host. Off by default behind the feature `machine-model-access` (`features`
    on `GET /v1/key`): sending it while the feature is off returns 403
    `feature_disabled`.

        Attributes:
            limit (float | Unset): Lifetime US dollar spend cap for this machine's minted key. Parsed from the
                raw JSON digits as exact decimal (never a binary float), matching `limit` on
                `POST /v1/keys`. Must not exceed the calling key's `limit` or `model_limit`.
                For `count > 1`, each machine gets its own key and its own `limit` cap, bounded
                by shared ancestor limits.
            allowed_models (list[str] | Unset): Model ids the minted key may call. Left out, inherits the calling key's
                `allowed_models`. Must be within the calling key's bounds. An empty list
                returns 400.
            allowed_providers (list[MachineModelAccessAllowedProvidersItem] | Unset): Model providers the minted key may
                route to. Left out, inherits the calling
                key's `allowed_providers`. Must be within the calling key's bounds. An empty
                list returns 400.
            zdr (bool | Unset): Enable zero data retention (ZDR) on the minted key. Left out, inherits ZDR
                from the calling key and project. Cannot be set to `false` when the calling
                key or project enforces ZDR. Requires the `zero-data-retention` feature when
                sent explicitly.
            max_requests (int | Unset): Maximum model requests the minted key may make over its life. Left out,
                inherits the calling key's `max_requests`. Must not exceed the calling key's
                cap.
            max_tokens (int | Unset): Maximum total model tokens the minted key may use over its life. Left out,
                inherits the calling key's `max_tokens`. Must not exceed the calling key's cap.
    """

    limit: float | Unset = UNSET
    allowed_models: list[str] | Unset = UNSET
    allowed_providers: list[MachineModelAccessAllowedProvidersItem] | Unset = UNSET
    zdr: bool | Unset = UNSET
    max_requests: int | Unset = UNSET
    max_tokens: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        limit = self.limit

        allowed_models: list[str] | Unset = UNSET
        if not isinstance(self.allowed_models, Unset):
            allowed_models = self.allowed_models

        allowed_providers: list[str] | Unset = UNSET
        if not isinstance(self.allowed_providers, Unset):
            allowed_providers = []
            for allowed_providers_item_data in self.allowed_providers:
                allowed_providers_item = allowed_providers_item_data.value
                allowed_providers.append(allowed_providers_item)

        zdr = self.zdr

        max_requests = self.max_requests

        max_tokens = self.max_tokens

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if limit is not UNSET:
            field_dict["limit"] = limit
        if allowed_models is not UNSET:
            field_dict["allowed_models"] = allowed_models
        if allowed_providers is not UNSET:
            field_dict["allowed_providers"] = allowed_providers
        if zdr is not UNSET:
            field_dict["zdr"] = zdr
        if max_requests is not UNSET:
            field_dict["max_requests"] = max_requests
        if max_tokens is not UNSET:
            field_dict["max_tokens"] = max_tokens

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        limit = d.pop("limit", UNSET)

        allowed_models = cast(list[str], d.pop("allowed_models", UNSET))

        _allowed_providers = d.pop("allowed_providers", UNSET)
        allowed_providers: list[MachineModelAccessAllowedProvidersItem] | Unset = UNSET
        if _allowed_providers is not UNSET:
            allowed_providers = []
            for allowed_providers_item_data in _allowed_providers:
                allowed_providers_item = MachineModelAccessAllowedProvidersItem(allowed_providers_item_data)

                allowed_providers.append(allowed_providers_item)

        zdr = d.pop("zdr", UNSET)

        max_requests = d.pop("max_requests", UNSET)

        max_tokens = d.pop("max_tokens", UNSET)

        machine_model_access = cls(
            limit=limit,
            allowed_models=allowed_models,
            allowed_providers=allowed_providers,
            zdr=zdr,
            max_requests=max_requests,
            max_tokens=max_tokens,
        )

        return machine_model_access
