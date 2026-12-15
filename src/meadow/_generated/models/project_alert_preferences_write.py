from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.alert_channels import AlertChannels
    from ..models.alert_override import AlertOverride


T = TypeVar("T", bound="ProjectAlertPreferencesWrite")


@_attrs_define
class ProjectAlertPreferencesWrite:
    """
    Attributes:
        revision (str): Opaque revision token returned by the latest read or write.
        channels (AlertChannels):
        overrides (list[AlertOverride]): Complete sparse list of per-event overrides. Omitted events revert to catalog
            defaults.
    """

    revision: str
    channels: AlertChannels
    overrides: list[AlertOverride]

    def to_dict(self) -> dict[str, Any]:
        revision = self.revision

        channels = self.channels.to_dict()

        overrides = []
        for overrides_item_data in self.overrides:
            overrides_item = overrides_item_data.to_dict()
            overrides.append(overrides_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "revision": revision,
                "channels": channels,
                "overrides": overrides,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.alert_channels import AlertChannels  # noqa: PLC0415
        from ..models.alert_override import AlertOverride  # noqa: PLC0415

        d = dict(src_dict)
        revision = d.pop("revision")

        channels = AlertChannels.from_dict(d.pop("channels"))

        overrides = []
        _overrides = d.pop("overrides")
        for overrides_item_data in _overrides:
            overrides_item = AlertOverride.from_dict(overrides_item_data)

            overrides.append(overrides_item)

        project_alert_preferences_write = cls(
            revision=revision,
            channels=channels,
            overrides=overrides,
        )

        return project_alert_preferences_write
