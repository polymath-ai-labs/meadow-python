from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sandbox import Sandbox
    from ..models.sandbox_batch_error import SandboxBatchError


T = TypeVar("T", bound="SandboxBatchItem")


@_attrs_define
class SandboxBatchItem:
    """
    Attributes:
        index (int): The copy's place in the batch, from 0.
        sandbox (None | Sandbox | Unset): The copy. Null when `error` is set.
        error (None | SandboxBatchError | Unset): Why this copy was not created. Null when `sandbox` is set.
    """

    index: int
    sandbox: None | Sandbox | Unset = UNSET
    error: None | SandboxBatchError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.sandbox import Sandbox  # noqa: PLC0415
        from ..models.sandbox_batch_error import SandboxBatchError  # noqa: PLC0415

        index = self.index

        sandbox: dict[str, Any] | None | Unset
        if isinstance(self.sandbox, Unset):
            sandbox = UNSET
        elif isinstance(self.sandbox, Sandbox):
            sandbox = self.sandbox.to_dict()
        else:
            sandbox = self.sandbox

        error: dict[str, Any] | None | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        elif isinstance(self.error, SandboxBatchError):
            error = self.error.to_dict()
        else:
            error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "index": index,
            }
        )
        if sandbox is not UNSET:
            field_dict["sandbox"] = sandbox
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox import Sandbox  # noqa: PLC0415
        from ..models.sandbox_batch_error import SandboxBatchError  # noqa: PLC0415

        d = dict(src_dict)
        index = d.pop("index")

        def _parse_sandbox(data: object) -> None | Sandbox | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sandbox_type_0 = Sandbox.from_dict(data)

                return sandbox_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Sandbox | Unset, data)

        sandbox = _parse_sandbox(d.pop("sandbox", UNSET))

        def _parse_error(data: object) -> None | SandboxBatchError | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = SandboxBatchError.from_dict(data)

                return error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SandboxBatchError | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        sandbox_batch_item = cls(
            index=index,
            sandbox=sandbox,
            error=error,
        )

        sandbox_batch_item.additional_properties = d
        return sandbox_batch_item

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
