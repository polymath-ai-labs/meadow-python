from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.budget_notification_channel_type import BudgetNotificationChannelType

T = TypeVar("T", bound="BudgetNotificationChannelPatchChannel")


@_attrs_define
class BudgetNotificationChannelPatchChannel:
    """Where alert emails go. Null removes all email recipients.

    Attributes:
        type_ (BudgetNotificationChannelType): Always `email`.
        recipients (list[str]): Addresses that get the alert. At most 20. Every address must belong to an active member
            of the account.
    """

    type_: BudgetNotificationChannelType
    recipients: list[str]

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        recipients = self.recipients

        field_dict: dict[str, Any] = {}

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

        budget_notification_channel_patch_channel = cls(
            type_=type_,
            recipients=recipients,
        )

        return budget_notification_channel_patch_channel
