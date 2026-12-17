from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.provider_slug import ProviderSlug
from ..types import UNSET, Unset

T = TypeVar("T", bound="PlaygroundKeyCreate")


@_attrs_define
class PlaygroundKeyCreate:
    """
    Attributes:
        project_id (str): The project the ephemeral playground key belongs to.
        model (str): The single model id this playground key may call.
        provider (ProviderSlug | Unset): The name of a provider. Model providers and machine providers share one list.
            Model providers: `anthropic`, `openai`, `google`, `xai`, `azure`, `bedrock`,
            `vertex`, `openrouter`, `fireworks`, `deepseek`, `wafer`, `modalmodelapis`, `custom`, `fal`, `mistral`,
            `munito`, `luma`, `runanywhere`, `isoquant`, `openlake`, `meshapi`, `arcee`, `truefoundry`, `experientiallabs`,
            `dotwave`, `morse`, `tinfoil`, `replicate`, `morph`, `sail`, `openrelay`. Machine providers: `daytona`, `modal`,
            `e2b`, `blaxel`, `vercel`, `instabox`, `boat`, `primeintellect`, `munito`, `blacksmith`, `hyperbrowser`,
            `boxesdev`, `sail`, `openrelay`, `agent37`, `kernel`, `offstage`, `starsling`, `digitalocean`, `boxd`, `byoc`,
            `aws`, `gcp`, `runpod`, `lambda`, `beam`.
    """

    project_id: str
    model: str
    provider: ProviderSlug | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        project_id = self.project_id

        model = self.model

        provider: str | Unset = UNSET
        if not isinstance(self.provider, Unset):
            provider = self.provider.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "project_id": project_id,
                "model": model,
            }
        )
        if provider is not UNSET:
            field_dict["provider"] = provider

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        project_id = d.pop("project_id")

        model = d.pop("model")

        _provider = d.pop("provider", UNSET)
        provider: ProviderSlug | Unset
        if isinstance(_provider, Unset):
            provider = UNSET
        else:
            provider = ProviderSlug(_provider)

        playground_key_create = cls(
            project_id=project_id,
            model=model,
            provider=provider,
        )

        return playground_key_create
