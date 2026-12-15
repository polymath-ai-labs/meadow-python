from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AlertChannels")


@_attrs_define
class AlertChannels:
    """
    Attributes:
        email (bool): Whether the project email alert channel is enabled.
        webhook (bool): Whether the project webhook alert channel is enabled.
    """

    email: bool
    webhook: bool

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        webhook = self.webhook

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
                "webhook": webhook,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        webhook = d.pop("webhook")

        alert_channels = cls(
            email=email,
            webhook=webhook,
        )

        return alert_channels
