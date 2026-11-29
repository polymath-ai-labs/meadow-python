from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.budget_event_type import BudgetEventType

if TYPE_CHECKING:
    from ..models.budget import Budget


T = TypeVar("T", bound="BudgetEvent")


@_attrs_define
class BudgetEvent:
    """The body of a `budget.threshold_crossed` webhook delivery.

    Attributes:
        id (str): The event id. The same on every retry of one event.
        type_ (BudgetEventType): Always `budget.threshold_crossed`.
        created_at (datetime.datetime): When Meadow saw the threshold crossed.
        threshold (int): The percentage of `limit_usd` that was reached.
        budget (Budget):
    """

    id: str
    type_: BudgetEventType
    created_at: datetime.datetime
    threshold: int
    budget: Budget
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_.value

        created_at = self.created_at.isoformat()

        threshold = self.threshold

        budget = self.budget.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "created_at": created_at,
                "threshold": threshold,
                "budget": budget,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.budget import Budget  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        type_ = BudgetEventType(d.pop("type"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        threshold = d.pop("threshold")

        budget = Budget.from_dict(d.pop("budget"))

        budget_event = cls(
            id=id,
            type_=type_,
            created_at=created_at,
            threshold=threshold,
            budget=budget,
        )

        budget_event.additional_properties = d
        return budget_event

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
