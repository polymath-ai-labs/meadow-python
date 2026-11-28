from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.user_preferences_write_home_layout import UserPreferencesWriteHomeLayout


T = TypeVar("T", bound="UserPreferencesWrite")


@_attrs_define
class UserPreferencesWrite:
    """
    Attributes:
        home_layout (UserPreferencesWriteHomeLayout):
    """

    home_layout: UserPreferencesWriteHomeLayout

    def to_dict(self) -> dict[str, Any]:
        home_layout = self.home_layout.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "home_layout": home_layout,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.user_preferences_write_home_layout import UserPreferencesWriteHomeLayout  # noqa: PLC0415

        d = dict(src_dict)
        home_layout = UserPreferencesWriteHomeLayout.from_dict(d.pop("home_layout"))

        user_preferences_write = cls(
            home_layout=home_layout,
        )

        return user_preferences_write
