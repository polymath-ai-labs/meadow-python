from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.budget_notification_channel_patch_channel import BudgetNotificationChannelPatchChannel


T = TypeVar("T", bound="BudgetNotificationChannelPatch")


@_attrs_define
class BudgetNotificationChannelPatch:
    """
    Attributes:
        expected_updated_at (datetime.datetime): The `updated_at` timestamp from the last budget read. Returns 409 if
            the budget changed since then.
        notification_channel (BudgetNotificationChannelPatchChannel | None): Where alert emails go. Null removes all
            email recipients.
    """

    expected_updated_at: datetime.datetime
    notification_channel: BudgetNotificationChannelPatchChannel | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.budget_notification_channel_patch_channel import BudgetNotificationChannelPatchChannel  # noqa: PLC0415

        expected_updated_at = self.expected_updated_at.isoformat()

        notification_channel: dict[str, Any] | None
        if isinstance(self.notification_channel, BudgetNotificationChannelPatchChannel):
            notification_channel = self.notification_channel.to_dict()
        else:
            notification_channel = self.notification_channel

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_updated_at": expected_updated_at,
                "notification_channel": notification_channel,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.budget_notification_channel_patch_channel import BudgetNotificationChannelPatchChannel  # noqa: PLC0415

        d = dict(src_dict)
        expected_updated_at = datetime.datetime.fromisoformat(d.pop("expected_updated_at"))

        def _parse_notification_channel(data: object) -> BudgetNotificationChannelPatchChannel | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                notification_channel_type_0 = BudgetNotificationChannelPatchChannel.from_dict(data)

                return notification_channel_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BudgetNotificationChannelPatchChannel | None, data)

        notification_channel = _parse_notification_channel(d.pop("notification_channel"))

        budget_notification_channel_patch = cls(
            expected_updated_at=expected_updated_at,
            notification_channel=notification_channel,
        )

        return budget_notification_channel_patch
