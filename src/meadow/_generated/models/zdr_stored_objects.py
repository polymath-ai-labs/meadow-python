from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ZDRStoredObjects")


@_attrs_define
class ZDRStoredObjects:
    """How many objects stored at providers Meadow records for a project, by type.
    Turning zero data retention on deletes none of them, and they stay at the
    provider until you delete them. Under ZDR you can still list them (files,
    batches, message batches, cached contents), read their records, cancel them and
    delete them, each with the provider key that made it. Each type counts only the
    objects a route can still reach. Objects Meadow never recorded are not counted;
    remove them in the provider's console.

        Example:
            {'files': 2, 'batches': 1, 'message_batches': 0, 'cached_contents': 1, 'responses': 4, 'interactions': 0,
                'unreachable': 0}

        Attributes:
            files (int): Files uploaded with `POST /v1/files`, and batch output and error files Meadow recorded.
            batches (int): OpenAI batches made with `POST /v1/batches`.
            message_batches (int): Anthropic batches made with `POST /v1/messages/batches`.
            cached_contents (int): Gemini cached contents that have not expired or been deleted.
            responses (int): Stored responses whose record has not expired.
            interactions (int): Gemini interactions not deleted through Meadow.
            unreachable (int): Objects of every type above that Meadow records and no route can reach: the
                provider key that made them was deleted, switched off, moved out of the project,
                or had its credential replaced. They are not in the other counts. Remove them
                in the provider's console.
    """

    files: int
    batches: int
    message_batches: int
    cached_contents: int
    responses: int
    interactions: int
    unreachable: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        files = self.files

        batches = self.batches

        message_batches = self.message_batches

        cached_contents = self.cached_contents

        responses = self.responses

        interactions = self.interactions

        unreachable = self.unreachable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "files": files,
                "batches": batches,
                "message_batches": message_batches,
                "cached_contents": cached_contents,
                "responses": responses,
                "interactions": interactions,
                "unreachable": unreachable,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        files = d.pop("files")

        batches = d.pop("batches")

        message_batches = d.pop("message_batches")

        cached_contents = d.pop("cached_contents")

        responses = d.pop("responses")

        interactions = d.pop("interactions")

        unreachable = d.pop("unreachable")

        zdr_stored_objects = cls(
            files=files,
            batches=batches,
            message_batches=message_batches,
            cached_contents=cached_contents,
            responses=responses,
            interactions=interactions,
            unreachable=unreachable,
        )

        zdr_stored_objects.additional_properties = d
        return zdr_stored_objects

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
