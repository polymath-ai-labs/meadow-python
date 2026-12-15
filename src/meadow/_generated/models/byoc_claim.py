from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.byoc_claim_object import BYOCClaimObject
from ..models.byoc_claim_status import BYOCClaimStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BYOCClaim")


@_attrs_define
class BYOCClaim:
    """
    Attributes:
        object_ (BYOCClaimObject):
        id (str):
        node_id (str):
        project_id (str):
        machine_id (str):
        node_epoch (int):
        status (BYOCClaimStatus):
        job_digest (str):
        shared_cache_write_allowed (bool):
        prepare_deadline_at (datetime.datetime):
        job_deadline_at (datetime.datetime):
        created_at (datetime.datetime):
        command (list[str] | Unset):
        start_auth_nonce (str | Unset):
        start_deadline_at (datetime.datetime | None | Unset):
        exit_code (int | None | Unset):
        outcome (str | Unset):
        detail (str | Unset):
        terminal_at (datetime.datetime | None | Unset):
    """

    object_: BYOCClaimObject
    id: str
    node_id: str
    project_id: str
    machine_id: str
    node_epoch: int
    status: BYOCClaimStatus
    job_digest: str
    shared_cache_write_allowed: bool
    prepare_deadline_at: datetime.datetime
    job_deadline_at: datetime.datetime
    created_at: datetime.datetime
    command: list[str] | Unset = UNSET
    start_auth_nonce: str | Unset = _attrs_field(default=UNSET, repr=False)
    start_deadline_at: datetime.datetime | None | Unset = UNSET
    exit_code: int | None | Unset = UNSET
    outcome: str | Unset = UNSET
    detail: str | Unset = UNSET
    terminal_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = self.id

        node_id = self.node_id

        project_id = self.project_id

        machine_id = self.machine_id

        node_epoch = self.node_epoch

        status = self.status.value

        job_digest = self.job_digest

        shared_cache_write_allowed = self.shared_cache_write_allowed

        prepare_deadline_at = self.prepare_deadline_at.isoformat()

        job_deadline_at = self.job_deadline_at.isoformat()

        created_at = self.created_at.isoformat()

        command: list[str] | Unset = UNSET
        if not isinstance(self.command, Unset):
            command = self.command

        start_auth_nonce = self.start_auth_nonce

        start_deadline_at: None | str | Unset
        if isinstance(self.start_deadline_at, Unset):
            start_deadline_at = UNSET
        elif isinstance(self.start_deadline_at, datetime.datetime):
            start_deadline_at = self.start_deadline_at.isoformat()
        else:
            start_deadline_at = self.start_deadline_at

        exit_code: int | None | Unset
        if isinstance(self.exit_code, Unset):
            exit_code = UNSET
        else:
            exit_code = self.exit_code

        outcome = self.outcome

        detail = self.detail

        terminal_at: None | str | Unset
        if isinstance(self.terminal_at, Unset):
            terminal_at = UNSET
        elif isinstance(self.terminal_at, datetime.datetime):
            terminal_at = self.terminal_at.isoformat()
        else:
            terminal_at = self.terminal_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "node_id": node_id,
                "project_id": project_id,
                "machine_id": machine_id,
                "node_epoch": node_epoch,
                "status": status,
                "job_digest": job_digest,
                "shared_cache_write_allowed": shared_cache_write_allowed,
                "prepare_deadline_at": prepare_deadline_at,
                "job_deadline_at": job_deadline_at,
                "created_at": created_at,
            }
        )
        if command is not UNSET:
            field_dict["command"] = command
        if start_auth_nonce is not UNSET:
            field_dict["start_auth_nonce"] = start_auth_nonce
        if start_deadline_at is not UNSET:
            field_dict["start_deadline_at"] = start_deadline_at
        if exit_code is not UNSET:
            field_dict["exit_code"] = exit_code
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if detail is not UNSET:
            field_dict["detail"] = detail
        if terminal_at is not UNSET:
            field_dict["terminal_at"] = terminal_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = BYOCClaimObject(d.pop("object"))

        id = d.pop("id")

        node_id = d.pop("node_id")

        project_id = d.pop("project_id")

        machine_id = d.pop("machine_id")

        node_epoch = d.pop("node_epoch")

        status = BYOCClaimStatus(d.pop("status"))

        job_digest = d.pop("job_digest")

        shared_cache_write_allowed = d.pop("shared_cache_write_allowed")

        prepare_deadline_at = datetime.datetime.fromisoformat(d.pop("prepare_deadline_at"))

        job_deadline_at = datetime.datetime.fromisoformat(d.pop("job_deadline_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        command = cast(list[str], d.pop("command", UNSET))

        start_auth_nonce = d.pop("start_auth_nonce", UNSET)

        def _parse_start_deadline_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_deadline_at_type_0 = datetime.datetime.fromisoformat(data)

                return start_deadline_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_deadline_at = _parse_start_deadline_at(d.pop("start_deadline_at", UNSET))

        def _parse_exit_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        exit_code = _parse_exit_code(d.pop("exit_code", UNSET))

        outcome = d.pop("outcome", UNSET)

        detail = d.pop("detail", UNSET)

        def _parse_terminal_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                terminal_at_type_0 = datetime.datetime.fromisoformat(data)

                return terminal_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        terminal_at = _parse_terminal_at(d.pop("terminal_at", UNSET))

        byoc_claim = cls(
            object_=object_,
            id=id,
            node_id=node_id,
            project_id=project_id,
            machine_id=machine_id,
            node_epoch=node_epoch,
            status=status,
            job_digest=job_digest,
            shared_cache_write_allowed=shared_cache_write_allowed,
            prepare_deadline_at=prepare_deadline_at,
            job_deadline_at=job_deadline_at,
            created_at=created_at,
            command=command,
            start_auth_nonce=start_auth_nonce,
            start_deadline_at=start_deadline_at,
            exit_code=exit_code,
            outcome=outcome,
            detail=detail,
            terminal_at=terminal_at,
        )

        byoc_claim.additional_properties = d
        return byoc_claim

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
