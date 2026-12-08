from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.egress_secret_object import EgressSecretObject
from ..types import UNSET, Unset

T = TypeVar("T", bound="EgressSecret")


@_attrs_define
class EgressSecret:
    """One of a project's egress secrets, without its value.

    Attributes:
        object_ (EgressSecretObject): Always `egress_secret`.
        name (str): The secret's name, as a create names it in `egress_secrets`.
        project_id (str): The project the secret belongs to.
        hosts (list[str]): The exact host names the provider sends the header to, over HTTPS on port 443.
        keys_may_use (bool): Whether an API key with the `egress_secrets` scope may name the secret in a create.
        created_at (datetime.datetime): When a secret with this name was first stored in the project.
        updated_at (datetime.datetime): When the secret was last stored or replaced.
        header (str | Unset): The header the provider sets to the value. Absent on a secret stored with `json_field`.
        json_field (str | Unset): The top-level JSON body field Blaxel's proxy sets to the value. Absent on a secret
            stored with `header`.
    """

    object_: EgressSecretObject
    name: str
    project_id: str
    hosts: list[str]
    keys_may_use: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    header: str | Unset = UNSET
    json_field: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        name = self.name

        project_id = self.project_id

        hosts = self.hosts

        keys_may_use = self.keys_may_use

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        header = self.header

        json_field = self.json_field

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "name": name,
                "project_id": project_id,
                "hosts": hosts,
                "keys_may_use": keys_may_use,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if header is not UNSET:
            field_dict["header"] = header
        if json_field is not UNSET:
            field_dict["json_field"] = json_field

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = EgressSecretObject(d.pop("object"))

        name = d.pop("name")

        project_id = d.pop("project_id")

        hosts = cast(list[str], d.pop("hosts"))

        keys_may_use = d.pop("keys_may_use")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        header = d.pop("header", UNSET)

        json_field = d.pop("json_field", UNSET)

        egress_secret = cls(
            object_=object_,
            name=name,
            project_id=project_id,
            hosts=hosts,
            keys_may_use=keys_may_use,
            created_at=created_at,
            updated_at=updated_at,
            header=header,
            json_field=json_field,
        )

        egress_secret.additional_properties = d
        return egress_secret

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
