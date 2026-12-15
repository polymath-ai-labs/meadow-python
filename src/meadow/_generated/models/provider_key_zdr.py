from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.provider_key_zdr_basis import ProviderKeyZDRBasis
from ..models.provider_key_zdr_status import ProviderKeyZDRStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.provider_key_zdr_checks import ProviderKeyZDRChecks


T = TypeVar("T", bound="ProviderKeyZDR")


@_attrs_define
class ProviderKeyZDR:
    """The key's standing under zero data retention (ZDR). Present on model provider
    keys while the feature flag `zero-data-retention` is on.

        Attributes:
            status (ProviderKeyZDRStatus): `provider_default`: no attestation, and the provider's own default covers some
                calls (including Modal Model APIs, Fireworks library models and Wafer Serverless calls). `attested`: attested by
                you, not verified
                by Meadow. `verified`: verified by Meadow, shown only when Meadow read every
                setting the attestation vouches for in the last 48 hours and each was `ok`
                (xAI and Bedrock only). `contradicted`: a check read a setting that
                contradicts the attestation; the key serves no ZDR call until you attest it
                again, and still serves other calls. `not_eligible`: no attestation and no
                provider default, or a DeepSeek key.
            basis (ProviderKeyZDRBasis | Unset):
            program (str | Unset):
            covers (list[str] | Unset):
            terms_version (str | Unset):
            attested_at (datetime.datetime | Unset):
            checked_at (datetime.datetime | None | Unset): When Meadow last read the provider's settings for this key. Null
                when it never has.
            checks (ProviderKeyZDRChecks | Unset): Each setting Meadow read at `checked_at` and what it found:
                `xai_zero_data_retention_header`, `bedrock_data_retention`, `bedrock_invocation_logging`, `vertex_cache`,
                `vertex_abuse_logging` (never readable).
    """

    status: ProviderKeyZDRStatus
    basis: ProviderKeyZDRBasis | Unset = UNSET
    program: str | Unset = UNSET
    covers: list[str] | Unset = UNSET
    terms_version: str | Unset = UNSET
    attested_at: datetime.datetime | Unset = UNSET
    checked_at: datetime.datetime | None | Unset = UNSET
    checks: ProviderKeyZDRChecks | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        basis: str | Unset = UNSET
        if not isinstance(self.basis, Unset):
            basis = self.basis.value

        program = self.program

        covers: list[str] | Unset = UNSET
        if not isinstance(self.covers, Unset):
            covers = self.covers

        terms_version = self.terms_version

        attested_at: str | Unset = UNSET
        if not isinstance(self.attested_at, Unset):
            attested_at = self.attested_at.isoformat()

        checked_at: None | str | Unset
        if isinstance(self.checked_at, Unset):
            checked_at = UNSET
        elif isinstance(self.checked_at, datetime.datetime):
            checked_at = self.checked_at.isoformat()
        else:
            checked_at = self.checked_at

        checks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.checks, Unset):
            checks = self.checks.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if basis is not UNSET:
            field_dict["basis"] = basis
        if program is not UNSET:
            field_dict["program"] = program
        if covers is not UNSET:
            field_dict["covers"] = covers
        if terms_version is not UNSET:
            field_dict["terms_version"] = terms_version
        if attested_at is not UNSET:
            field_dict["attested_at"] = attested_at
        if checked_at is not UNSET:
            field_dict["checked_at"] = checked_at
        if checks is not UNSET:
            field_dict["checks"] = checks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.provider_key_zdr_checks import ProviderKeyZDRChecks  # noqa: PLC0415

        d = dict(src_dict)
        status = ProviderKeyZDRStatus(d.pop("status"))

        _basis = d.pop("basis", UNSET)
        basis: ProviderKeyZDRBasis | Unset
        if isinstance(_basis, Unset):
            basis = UNSET
        else:
            basis = ProviderKeyZDRBasis(_basis)

        program = d.pop("program", UNSET)

        covers = cast(list[str], d.pop("covers", UNSET))

        terms_version = d.pop("terms_version", UNSET)

        _attested_at = d.pop("attested_at", UNSET)
        attested_at: datetime.datetime | Unset
        if isinstance(_attested_at, Unset):
            attested_at = UNSET
        else:
            attested_at = datetime.datetime.fromisoformat(_attested_at)

        def _parse_checked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checked_at_type_0 = datetime.datetime.fromisoformat(data)

                return checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        checked_at = _parse_checked_at(d.pop("checked_at", UNSET))

        _checks = d.pop("checks", UNSET)
        checks: ProviderKeyZDRChecks | Unset
        if isinstance(_checks, Unset):
            checks = UNSET
        else:
            checks = ProviderKeyZDRChecks.from_dict(_checks)

        provider_key_zdr = cls(
            status=status,
            basis=basis,
            program=program,
            covers=covers,
            terms_version=terms_version,
            attested_at=attested_at,
            checked_at=checked_at,
            checks=checks,
        )

        provider_key_zdr.additional_properties = d
        return provider_key_zdr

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
