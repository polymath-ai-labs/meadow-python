from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agent import Agent
from ..models.machine_agent_login_mode import MachineAgentLoginMode
from ..models.machine_agent_login_object import MachineAgentLoginObject
from ..models.machine_agent_login_state import MachineAgentLoginState
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachineAgentLogin")


@_attrs_define
class MachineAgentLogin:
    """Non-secret metadata for a private coding agent sign-in attempt on a machine. Never contains OAuth tokens, refresh
    tokens, setup tokens, or terminal output.

        Attributes:
            object_ (MachineAgentLoginObject): Always `machine_agent_login`.
            id (str): Opaque login operation ID (`mal_...`).
            machine_id (str): Private machine ID running the official client login.
            owner_user_id (str): User ID of the person who owns this private login.
            agent (Agent): A coding agent whose sign-in you can store in your account. `codex` is the OpenAI Codex CLI.
                `claude-code` is Anthropic's Claude Code CLI. `antigravity` is Google's Antigravity CLI (`agy`).
            alias (str): Validated account alias.
            mode (MachineAgentLoginMode): Official client authentication flow used inside the private machine.
            generation (int): Monotonic generation number for `(owner_user_id, machine_id, agent)`.
            state (MachineAgentLoginState): Current lifecycle state of a private agent login handshake.
            next_action (str): Next step for the caller (`open_verification_uri`, `complete_browser_login`, `connected`,
                `retry`, or `cancelled`).
            expires_at (datetime.datetime): When the pending login challenge expires.
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            verification_uri (None | str | Unset): Verified provider HTTPS sign-in URL. Null when unavailable or after
                terminal state.
            verification_host (None | str | Unset): Verified provider hostname extracted from `verification_uri`.
            device_user_code (None | str | Unset): Short Codex device verification code to enter on OpenAI verification
                page. Null for non-device flows.
            channel_ticket (None | str | Unset): Single-use opaque channel ticket returned only on initial creation for
                isolated browser login flows. Always null on GET.
    """

    object_: MachineAgentLoginObject
    id: str
    machine_id: str
    owner_user_id: str
    agent: Agent
    alias: str
    mode: MachineAgentLoginMode
    generation: int
    state: MachineAgentLoginState
    next_action: str
    expires_at: datetime.datetime
    created_at: datetime.datetime
    updated_at: datetime.datetime
    verification_uri: None | str | Unset = UNSET
    verification_host: None | str | Unset = UNSET
    device_user_code: None | str | Unset = _attrs_field(default=UNSET, repr=False)
    channel_ticket: None | str | Unset = _attrs_field(default=UNSET, repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        machine_id = self.machine_id

        owner_user_id = self.owner_user_id

        agent = self.agent.value

        alias = self.alias

        mode = self.mode.value

        generation = self.generation

        state = self.state.value

        next_action = self.next_action

        expires_at = self.expires_at.isoformat()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        verification_uri: None | str | Unset
        if isinstance(self.verification_uri, Unset):
            verification_uri = UNSET
        else:
            verification_uri = self.verification_uri

        verification_host: None | str | Unset
        if isinstance(self.verification_host, Unset):
            verification_host = UNSET
        else:
            verification_host = self.verification_host

        device_user_code: None | str | Unset
        if isinstance(self.device_user_code, Unset):
            device_user_code = UNSET
        else:
            device_user_code = self.device_user_code

        channel_ticket: None | str | Unset
        if isinstance(self.channel_ticket, Unset):
            channel_ticket = UNSET
        else:
            channel_ticket = self.channel_ticket

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "machine_id": machine_id,
                "owner_user_id": owner_user_id,
                "agent": agent,
                "alias": alias,
                "mode": mode,
                "generation": generation,
                "state": state,
                "next_action": next_action,
                "expires_at": expires_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if verification_uri is not UNSET:
            field_dict["verification_uri"] = verification_uri
        if verification_host is not UNSET:
            field_dict["verification_host"] = verification_host
        if device_user_code is not UNSET:
            field_dict["device_user_code"] = device_user_code
        if channel_ticket is not UNSET:
            field_dict["channel_ticket"] = channel_ticket

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MachineAgentLoginObject(d.pop("object"))

        id = d.pop("id")

        machine_id = d.pop("machine_id")

        owner_user_id = d.pop("owner_user_id")

        agent = Agent(d.pop("agent"))

        alias = d.pop("alias")

        mode = MachineAgentLoginMode(d.pop("mode"))

        generation = d.pop("generation")

        state = MachineAgentLoginState(d.pop("state"))

        next_action = d.pop("next_action")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_verification_uri(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        verification_uri = _parse_verification_uri(d.pop("verification_uri", UNSET))

        def _parse_verification_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        verification_host = _parse_verification_host(d.pop("verification_host", UNSET))

        def _parse_device_user_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_user_code = _parse_device_user_code(d.pop("device_user_code", UNSET))

        def _parse_channel_ticket(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_ticket = _parse_channel_ticket(d.pop("channel_ticket", UNSET))

        machine_agent_login = cls(
            object_=object_,
            id=id,
            machine_id=machine_id,
            owner_user_id=owner_user_id,
            agent=agent,
            alias=alias,
            mode=mode,
            generation=generation,
            state=state,
            next_action=next_action,
            expires_at=expires_at,
            created_at=created_at,
            updated_at=updated_at,
            verification_uri=verification_uri,
            verification_host=verification_host,
            device_user_code=device_user_code,
            channel_ticket=channel_ticket,
        )

        machine_agent_login.additional_properties = d
        return machine_agent_login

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
