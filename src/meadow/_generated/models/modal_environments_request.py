from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ModalEnvironmentsRequest")


@_attrs_define
class ModalEnvironmentsRequest:
    """
    Attributes:
        token_id (str): The Modal token id, `ak-...`.
        token_secret (str): The Modal token secret, `as-...`.
    """

    token_id: str = _attrs_field(repr=False)
    token_secret: str = _attrs_field(repr=False)

    def to_dict(self) -> dict[str, Any]:
        token_id = self.token_id

        token_secret = self.token_secret

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "token_id": token_id,
                "token_secret": token_secret,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        token_id = d.pop("token_id")

        token_secret = d.pop("token_secret")

        modal_environments_request = cls(
            token_id=token_id,
            token_secret=token_secret,
        )

        return modal_environments_request
