from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.provider_key_zdr_attestation_write_basis import ProviderKeyZDRAttestationWriteBasis
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProviderKeyZDRAttestationWrite")


@_attrs_define
class ProviderKeyZDRAttestationWrite:
    """A zero data retention attestation for one provider key (ADR 0093).

    Attributes:
        basis (ProviderKeyZDRAttestationWriteBasis): Why the account keeps no content: `contract` (the account's
            contract with the provider), `account_setting` (a setting you control in the provider account), `provider_terms`
            (the provider's own published terms say it keeps no content for these calls).
        covers (list[str]): The calls the attestation vouches for. `all` covers every call. Otherwise a
            call is covered when its format is listed (or no format is) and its model's
            family is listed (or no family is). Anthropic's Covered Models on
            `anthropic`, `bedrock`, `vertex` and `azure` also need `covered_models`, even
            with `all`. A Messages call through an `azure` key needs `messages` listed,
            even with `all`, since Anthropic processes it. `covered_models` alone covers
            nothing.
        terms_version (str): The version of the attestation sentence you agreed to. It must be the current one,
            `2026-12-04`.
        program (str | Unset): Optional: the provider program, as an identifier, such as `legacy_zdr`, `efs_zdr` or
            `modified_abuse_monitoring`. Never free text.
    """

    basis: ProviderKeyZDRAttestationWriteBasis
    covers: list[str]
    terms_version: str
    program: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        basis = self.basis.value

        covers = self.covers

        terms_version = self.terms_version

        program = self.program

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "basis": basis,
                "covers": covers,
                "terms_version": terms_version,
            }
        )
        if program is not UNSET:
            field_dict["program"] = program

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        basis = ProviderKeyZDRAttestationWriteBasis(d.pop("basis"))

        covers = cast(list[str], d.pop("covers"))

        terms_version = d.pop("terms_version")

        program = d.pop("program", UNSET)

        provider_key_zdr_attestation_write = cls(
            basis=basis,
            covers=covers,
            terms_version=terms_version,
            program=program,
        )

        return provider_key_zdr_attestation_write
