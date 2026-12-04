from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.desktop_a11y_node import DesktopA11YNode


T = TypeVar("T", bound="DesktopA11YTree")


@_attrs_define
class DesktopA11YTree:
    """
    Attributes:
        root (DesktopA11YNode | None):
        truncated (bool):
    """

    root: DesktopA11YNode | None
    truncated: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.desktop_a11y_node import DesktopA11YNode  # noqa: PLC0415

        root: dict[str, Any] | None
        if isinstance(self.root, DesktopA11YNode):
            root = self.root.to_dict()
        else:
            root = self.root

        truncated = self.truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "root": root,
                "truncated": truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.desktop_a11y_node import DesktopA11YNode  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_root(data: object) -> DesktopA11YNode | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                root_type_0 = DesktopA11YNode.from_dict(data)

                return root_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DesktopA11YNode | None, data)

        root = _parse_root(d.pop("root"))

        truncated = d.pop("truncated")

        desktop_a11y_tree = cls(
            root=root,
            truncated=truncated,
        )

        desktop_a11y_tree.additional_properties = d
        return desktop_a11y_tree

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
