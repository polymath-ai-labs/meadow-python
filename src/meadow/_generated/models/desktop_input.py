from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.desktop_input_button import DesktopInputButton
from ..models.desktop_input_direction import DesktopInputDirection
from ..models.desktop_input_type import DesktopInputType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DesktopInput")


@_attrs_define
class DesktopInput:
    """The body of `POST /v1/sandboxes/{sandbox_id}/desktop/input`. Unknown fields return 400. Extra input types and click
    options (`button`, `double`, `mouse_move`, `mouse_down`, `mouse_up`, `key_down`, `key_up`, `hotkey`) require the
    `desktop-extras` feature flag.

        Attributes:
            type_ (DesktopInputType): The input.
            x (int | Unset): Horizontal position in pixels, for `click`, `drag`, `scroll`, `mouse_move`, and optionally
                `mouse_down`/`mouse_up`.
            y (int | Unset): Vertical position in pixels, for `click`, `drag`, `scroll`, `mouse_move`, and optionally
                `mouse_down`/`mouse_up`.
            to_x (int | Unset): Where a `drag` ends, horizontally.
            to_y (int | Unset): Where a `drag` ends, vertically.
            direction (DesktopInputDirection | Unset): The direction of a `scroll`.
            amount (int | Unset): How far to `scroll`, in steps.
            text (str | Unset): The text to type, for `text`.
            keys (list[str] | Unset): The keys to press together, for `key` or `hotkey`, such as `["ctrl", "c"]`. The
                modifiers (`ctrl`, `alt`, `shift`, `cmd`) come first and the last entry is the key, such as `enter`, `escape`,
                `tab`, `f1` or a letter.
            button (DesktopInputButton | Unset): Mouse button for `click`, `mouse_down`, or `mouse_up`. Requires the
                `desktop-extras` flag.
            double (bool | Unset): Perform a double click when true on `click`. Requires the `desktop-extras` flag.
            key (str | Unset): Single key name for `key_down` or `key_up`. Requires the `desktop-extras` flag.
    """

    type_: DesktopInputType
    x: int | Unset = UNSET
    y: int | Unset = UNSET
    to_x: int | Unset = UNSET
    to_y: int | Unset = UNSET
    direction: DesktopInputDirection | Unset = UNSET
    amount: int | Unset = UNSET
    text: str | Unset = UNSET
    keys: list[str] | Unset = UNSET
    button: DesktopInputButton | Unset = UNSET
    double: bool | Unset = UNSET
    key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        x = self.x

        y = self.y

        to_x = self.to_x

        to_y = self.to_y

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction.value

        amount = self.amount

        text = self.text

        keys: list[str] | Unset = UNSET
        if not isinstance(self.keys, Unset):
            keys = self.keys

        button: str | Unset = UNSET
        if not isinstance(self.button, Unset):
            button = self.button.value

        double = self.double

        key = self.key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if x is not UNSET:
            field_dict["x"] = x
        if y is not UNSET:
            field_dict["y"] = y
        if to_x is not UNSET:
            field_dict["to_x"] = to_x
        if to_y is not UNSET:
            field_dict["to_y"] = to_y
        if direction is not UNSET:
            field_dict["direction"] = direction
        if amount is not UNSET:
            field_dict["amount"] = amount
        if text is not UNSET:
            field_dict["text"] = text
        if keys is not UNSET:
            field_dict["keys"] = keys
        if button is not UNSET:
            field_dict["button"] = button
        if double is not UNSET:
            field_dict["double"] = double
        if key is not UNSET:
            field_dict["key"] = key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = DesktopInputType(d.pop("type"))

        x = d.pop("x", UNSET)

        y = d.pop("y", UNSET)

        to_x = d.pop("to_x", UNSET)

        to_y = d.pop("to_y", UNSET)

        _direction = d.pop("direction", UNSET)
        direction: DesktopInputDirection | Unset
        if isinstance(_direction, Unset):
            direction = UNSET
        else:
            direction = DesktopInputDirection(_direction)

        amount = d.pop("amount", UNSET)

        text = d.pop("text", UNSET)

        keys = cast(list[str], d.pop("keys", UNSET))

        _button = d.pop("button", UNSET)
        button: DesktopInputButton | Unset
        if isinstance(_button, Unset):
            button = UNSET
        else:
            button = DesktopInputButton(_button)

        double = d.pop("double", UNSET)

        key = d.pop("key", UNSET)

        desktop_input = cls(
            type_=type_,
            x=x,
            y=y,
            to_x=to_x,
            to_y=to_y,
            direction=direction,
            amount=amount,
            text=text,
            keys=keys,
            button=button,
            double=double,
            key=key,
        )

        desktop_input.additional_properties = d
        return desktop_input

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
