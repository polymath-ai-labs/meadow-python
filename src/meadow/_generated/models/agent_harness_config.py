from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.agent_auth_mode import AgentAuthMode
from ..models.personal_api_key_provider import PersonalAPIKeyProvider
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_sign_in_pool_selector import AgentSignInPoolSelector


T = TypeVar("T", bound="AgentHarnessConfig")


@_attrs_define
class AgentHarnessConfig:
    """Configuration for one coding agent harness inside an agent profile. Unknown fields return 400.

    Attributes:
        auth_mode (AgentAuthMode): Authentication mode for a coding agent harness inside a machine.
        sign_in (str | Unset): Optional sign-in name from `user_agent_sign_ins`. Only valid when `auth_mode` is
            `subscription`. Empty strings return 400 `parameter_invalid`.
        pool (AgentSignInPoolSelector | Unset): A pool of the caller's own `claude-code` sign-ins for a
            `private_owner_only`
            machine. Send exactly one of `names` and `all_owned`. `all_owned` takes every
            `claude-code` sign-in you store in your account now (up to 20); one stored
            later needs a new attachment. An empty list never means all. Because
            sign-ins are strictly personal, any unknown name or name belonging to another
            person returns 400 `parameter_invalid`, and `all_owned` with more than 20
            migrated sign-ins returns 400 `parameter_invalid`. Behind the
            `agent-sign-in-pools` feature flag.
        personal_key_provider (PersonalAPIKeyProvider | Unset): Model provider slug supported for personal user API
            keys.
        personal_key_name (str | Unset): Optional personal API key name (defaults to `default` when omitted). Only valid
            when `auth_mode` is `personal_api_key`. Empty strings return 400 `parameter_invalid`.
        default_model (str | Unset): Optional default model configured on machine start. `codex` writes
            `~/.codex/config.toml` and `opencode` writes `~/.config/opencode/opencode.json` (file-only, no process env var);
            `claude-code` sets `ANTHROPIC_MODEL` and `~/.claude/settings.json`; `antigravity` sets `AGY_MODEL` and
            `~/.gemini/antigravity-cli/settings.json`.
    """

    auth_mode: AgentAuthMode
    sign_in: str | Unset = UNSET
    pool: AgentSignInPoolSelector | Unset = UNSET
    personal_key_provider: PersonalAPIKeyProvider | Unset = UNSET
    personal_key_name: str | Unset = UNSET
    default_model: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        auth_mode = self.auth_mode.value

        sign_in = self.sign_in

        pool: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pool, Unset):
            pool = self.pool.to_dict()

        personal_key_provider: str | Unset = UNSET
        if not isinstance(self.personal_key_provider, Unset):
            personal_key_provider = self.personal_key_provider.value

        personal_key_name = self.personal_key_name

        default_model = self.default_model

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "auth_mode": auth_mode,
            }
        )
        if sign_in is not UNSET:
            field_dict["sign_in"] = sign_in
        if pool is not UNSET:
            field_dict["pool"] = pool
        if personal_key_provider is not UNSET:
            field_dict["personal_key_provider"] = personal_key_provider
        if personal_key_name is not UNSET:
            field_dict["personal_key_name"] = personal_key_name
        if default_model is not UNSET:
            field_dict["default_model"] = default_model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_sign_in_pool_selector import AgentSignInPoolSelector  # noqa: PLC0415

        d = dict(src_dict)
        auth_mode = AgentAuthMode(d.pop("auth_mode"))

        sign_in = d.pop("sign_in", UNSET)

        _pool = d.pop("pool", UNSET)
        pool: AgentSignInPoolSelector | Unset
        if isinstance(_pool, Unset):
            pool = UNSET
        else:
            pool = AgentSignInPoolSelector.from_dict(_pool)

        _personal_key_provider = d.pop("personal_key_provider", UNSET)
        personal_key_provider: PersonalAPIKeyProvider | Unset
        if isinstance(_personal_key_provider, Unset):
            personal_key_provider = UNSET
        else:
            personal_key_provider = PersonalAPIKeyProvider(_personal_key_provider)

        personal_key_name = d.pop("personal_key_name", UNSET)

        default_model = d.pop("default_model", UNSET)

        agent_harness_config = cls(
            auth_mode=auth_mode,
            sign_in=sign_in,
            pool=pool,
            personal_key_provider=personal_key_provider,
            personal_key_name=personal_key_name,
            default_model=default_model,
        )

        return agent_harness_config
