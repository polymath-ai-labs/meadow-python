from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PricingRerank")


@_attrs_define
class PricingRerank:
    """The price of one rerank model at one provider.

    Attributes:
        provider (str):  Example: fireworks.
        model (str): The model id the provider knows. Example: accounts/fireworks/models/qwen3-reranker-8b.
        source (str): The provider page that was read.
        checked (datetime.date):  Example: 2026-12-04.
        confirmed (bool): True once a call was compared with the provider's bill.
        per_million_tokens (str | Unset): US dollars per million billed tokens. A provider bills the query once for each
            document. Example: 0.20.
        per_search (str | Unset): US dollars per search. Example: 0.002.
        documents_per_search (int | Unset): The documents one search covers, with `per_search`. More documents are
            billed as more searches. Example: 100.
    """

    provider: str
    model: str
    source: str
    checked: datetime.date
    confirmed: bool
    per_million_tokens: str | Unset = UNSET
    per_search: str | Unset = UNSET
    documents_per_search: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        model = self.model

        source = self.source

        checked = self.checked.isoformat()

        confirmed = self.confirmed

        per_million_tokens = self.per_million_tokens

        per_search = self.per_search

        documents_per_search = self.documents_per_search

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "provider": provider,
                "model": model,
                "source": source,
                "checked": checked,
                "confirmed": confirmed,
            }
        )
        if per_million_tokens is not UNSET:
            field_dict["per_million_tokens"] = per_million_tokens
        if per_search is not UNSET:
            field_dict["per_search"] = per_search
        if documents_per_search is not UNSET:
            field_dict["documents_per_search"] = documents_per_search

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        model = d.pop("model")

        source = d.pop("source")

        checked = datetime.date.fromisoformat(d.pop("checked"))

        confirmed = d.pop("confirmed")

        per_million_tokens = d.pop("per_million_tokens", UNSET)

        per_search = d.pop("per_search", UNSET)

        documents_per_search = d.pop("documents_per_search", UNSET)

        pricing_rerank = cls(
            provider=provider,
            model=model,
            source=source,
            checked=checked,
            confirmed=confirmed,
            per_million_tokens=per_million_tokens,
            per_search=per_search,
            documents_per_search=documents_per_search,
        )

        pricing_rerank.additional_properties = d
        return pricing_rerank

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
