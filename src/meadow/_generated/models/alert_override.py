from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.alert_event_type import AlertEventType

T = TypeVar("T", bound="AlertOverride")


@_attrs_define
class AlertOverride:
    """
    Attributes:
        event_type (AlertEventType): Canonical project alert event type.
        email (bool): Email selection for this event. Must be false for managed email events.
        webhook (bool): Webhook selection for this event.
    """

    event_type: AlertEventType
    email: bool
    webhook: bool

    def to_dict(self) -> dict[str, Any]:
        event_type = self.event_type.value

        email = self.email

        webhook = self.webhook

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "event_type": event_type,
                "email": email,
                "webhook": webhook,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        event_type = AlertEventType(d.pop("event_type"))

        email = d.pop("email")

        webhook = d.pop("webhook")

        alert_override = cls(
            event_type=event_type,
            email=email,
            webhook=webhook,
        )

        return alert_override
