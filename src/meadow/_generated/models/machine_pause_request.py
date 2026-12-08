from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="MachinePauseRequest")


@_attrs_define
class MachinePauseRequest:
    """Optional pause options.

    Attributes:
        force (bool | Unset): When true, stop the machine even when its provider cannot save the disk
            now (Boat). The provider keeps its last saved disk, and everything written
            since that save is lost for good. Any other provider answers 400
            `unsupported`. Behind the `sandbox-force-pause` feature flag.
             Default: False.
    """

    force: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        force = self.force

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if force is not UNSET:
            field_dict["force"] = force

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        force = d.pop("force", UNSET)

        machine_pause_request = cls(
            force=force,
        )

        return machine_pause_request
