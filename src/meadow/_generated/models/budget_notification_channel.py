from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.budget_notification_channel_type import BudgetNotificationChannelType

T = TypeVar("T", bound="BudgetNotificationChannel")


@_attrs_define
class BudgetNotificationChannel:
    """Where alert emails go, shaped as on OpenAI spend alerts. Null or left out sends no email. Webhook events are sent
    either way.

        Attributes:
            type_ (BudgetNotificationChannelType): Always `email`.
            recipients (list[str]): Addresses that get the alert. At most 20. Every address must belong to an active member
                of the account.
    """

    type_: BudgetNotificationChannelType
    recipients: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        recipients = self.recipients

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "recipients": recipients,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = BudgetNotificationChannelType(d.pop("type"))

        recipients = cast(list[str], d.pop("recipients"))

        budget_notification_channel = cls(
            type_=type_,
            recipients=recipients,
        )

        budget_notification_channel.additional_properties = d
        return budget_notification_channel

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
