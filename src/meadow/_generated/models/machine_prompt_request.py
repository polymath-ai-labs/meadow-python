from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.machine_prompt_request_harness import MachinePromptRequestHarness
from ..types import UNSET, Unset

T = TypeVar("T", bound="MachinePromptRequest")


@_attrs_define
class MachinePromptRequest:
    """Request body for `POST /v1/machines/{machine_id}/prompt`.

    Attributes:
        prompt (str): Prompt text sent to the coding agent harness. Never logged.
        conversation_id (str | Unset): Existing conversation id to continue. Mutually exclusive with `new`.
        new (bool | Unset): Start a new parallel conversation thread on the machine. Default: False.
        harness (MachinePromptRequestHarness | Unset): Harness to run (`claude`, `codex`, `opencode`, or `agy`).
        model (str | Unset): Optional model id for this turn.
        reasoning_effort (str | Unset): Optional reasoning effort level (`low`, `medium`, `high`).
        title (str | Unset): Optional short title for a new conversation.
    """

    prompt: str
    conversation_id: str | Unset = UNSET
    new: bool | Unset = False
    harness: MachinePromptRequestHarness | Unset = UNSET
    model: str | Unset = UNSET
    reasoning_effort: str | Unset = UNSET
    title: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        prompt = self.prompt

        conversation_id = self.conversation_id

        new = self.new

        harness: str | Unset = UNSET
        if not isinstance(self.harness, Unset):
            harness = self.harness.value

        model = self.model

        reasoning_effort = self.reasoning_effort

        title = self.title

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "prompt": prompt,
            }
        )
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if new is not UNSET:
            field_dict["new"] = new
        if harness is not UNSET:
            field_dict["harness"] = harness
        if model is not UNSET:
            field_dict["model"] = model
        if reasoning_effort is not UNSET:
            field_dict["reasoning_effort"] = reasoning_effort
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        prompt = d.pop("prompt")

        conversation_id = d.pop("conversation_id", UNSET)

        new = d.pop("new", UNSET)

        _harness = d.pop("harness", UNSET)
        harness: MachinePromptRequestHarness | Unset
        if isinstance(_harness, Unset):
            harness = UNSET
        else:
            harness = MachinePromptRequestHarness(_harness)

        model = d.pop("model", UNSET)

        reasoning_effort = d.pop("reasoning_effort", UNSET)

        title = d.pop("title", UNSET)

        machine_prompt_request = cls(
            prompt=prompt,
            conversation_id=conversation_id,
            new=new,
            harness=harness,
            model=model,
            reasoning_effort=reasoning_effort,
            title=title,
        )

        return machine_prompt_request
