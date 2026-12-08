from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machine import Machine
    from ..models.machine_batch_error import MachineBatchError


T = TypeVar("T", bound="MachineBatchItem")


@_attrs_define
class MachineBatchItem:
    """
    Attributes:
        index (int): The copy's place in the batch, from 0.
        machine (Machine | None | Unset): The copy. Null when `error` is set.
        error (MachineBatchError | None | Unset): Why this copy was not created. Null when `machine` is set.
    """

    index: int
    machine: Machine | None | Unset = UNSET
    error: MachineBatchError | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.machine import Machine  # noqa: PLC0415
        from ..models.machine_batch_error import MachineBatchError  # noqa: PLC0415

        index = self.index

        machine: dict[str, Any] | None | Unset
        if isinstance(self.machine, Unset):
            machine = UNSET
        elif isinstance(self.machine, Machine):
            machine = self.machine.to_dict()
        else:
            machine = self.machine

        error: dict[str, Any] | None | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        elif isinstance(self.error, MachineBatchError):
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
        if machine is not UNSET:
            field_dict["machine"] = machine
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.machine import Machine  # noqa: PLC0415
        from ..models.machine_batch_error import MachineBatchError  # noqa: PLC0415

        d = dict(src_dict)
        index = d.pop("index")

        def _parse_machine(data: object) -> Machine | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                machine_type_0 = Machine.from_dict(data)

                return machine_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Machine | None | Unset, data)

        machine = _parse_machine(d.pop("machine", UNSET))

        def _parse_error(data: object) -> MachineBatchError | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = MachineBatchError.from_dict(data)

                return error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MachineBatchError | None | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        machine_batch_item = cls(
            index=index,
            machine=machine,
            error=error,
        )

        machine_batch_item.additional_properties = d
        return machine_batch_item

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
