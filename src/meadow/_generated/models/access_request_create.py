from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.access_request_create_needs import AccessRequestCreateNeeds

T = TypeVar("T", bound="AccessRequestCreate")


@_attrs_define
class AccessRequestCreate:
    """
    Attributes:
        email (str): The address to approve. Stored lowercased and trimmed.
        name (str): The person asking, 1 to 120 characters after trimming.
        company (str): Their company, 1 to 160 characters after trimming.
        use_case (str): What they want to build, 10 to 1000 characters after trimming.
        needs (AccessRequestCreateNeeds): Which part of Meadow they need.
    """

    email: str
    name: str
    company: str
    use_case: str
    needs: AccessRequestCreateNeeds

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        name = self.name

        company = self.company

        use_case = self.use_case

        needs = self.needs.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
                "name": name,
                "company": company,
                "use_case": use_case,
                "needs": needs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        name = d.pop("name")

        company = d.pop("company")

        use_case = d.pop("use_case")

        needs = AccessRequestCreateNeeds(d.pop("needs"))

        access_request_create = cls(
            email=email,
            name=name,
            company=company,
            use_case=use_case,
            needs=needs,
        )

        return access_request_create
