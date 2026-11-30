from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.model_routing_sort_by import ModelRoutingSortBy
from ..models.model_routing_sort_partition import ModelRoutingSortPartition
from ..types import UNSET, Unset

T = TypeVar("T", bound="ModelRoutingSortOptions")


@_attrs_define
class ModelRoutingSortOptions:
    """
    Attributes:
        by (ModelRoutingSortBy | Unset):
        partition (ModelRoutingSortPartition | Unset):  Default: ModelRoutingSortPartition.MODEL.
    """

    by: ModelRoutingSortBy | Unset = UNSET
    partition: ModelRoutingSortPartition | Unset = ModelRoutingSortPartition.MODEL

    def to_dict(self) -> dict[str, Any]:
        by: str | Unset = UNSET
        if not isinstance(self.by, Unset):
            by = self.by.value

        partition: str | Unset = UNSET
        if not isinstance(self.partition, Unset):
            partition = self.partition.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if by is not UNSET:
            field_dict["by"] = by
        if partition is not UNSET:
            field_dict["partition"] = partition

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _by = d.pop("by", UNSET)
        by: ModelRoutingSortBy | Unset
        if isinstance(_by, Unset):
            by = UNSET
        else:
            by = ModelRoutingSortBy(_by)

        _partition = d.pop("partition", UNSET)
        partition: ModelRoutingSortPartition | Unset
        if isinstance(_partition, Unset):
            partition = UNSET
        else:
            partition = ModelRoutingSortPartition(_partition)

        model_routing_sort_options = cls(
            by=by,
            partition=partition,
        )

        return model_routing_sort_options
