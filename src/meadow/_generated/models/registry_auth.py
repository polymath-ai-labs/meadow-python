from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.registry_auth_type import RegistryAuthType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RegistryAuth")


@_attrs_define
class RegistryAuth:
    """Login for a private registry image. On `POST /v1/machines` it needs `image`, and
    cannot be combined with `image_id` or a Meadow image id in `image`. On
    `POST /v1/images` it is the login for the Dockerfile's base image.

    Meadow passes the login to the provider for this create or build only and never
    stores it after that. While the create or build is queued, it is kept encrypted
    and erased when it ends, whether it succeeded or failed. It is never returned,
    logged or kept with an `Idempotency-Key`.

    `type` picks the form:

    - `basic` (the default): `username` and `password`. E2B and Modal.
    - `aws_ecr`: `aws_access_key_id`, `aws_secret_access_key` and `aws_region`, for
      a private Amazon ECR image. E2B and Modal.
    - `gcp_artifact`: `gcp_service_account_json`, for a Google Artifact Registry or
      Container Registry image. E2B and Modal.

    `aws_ecr` and `gcp_artifact` answer 403 `feature_disabled` while the
    `sandbox-registry-auth` feature is off for the account. A provider that does
    not take the form is skipped. Daytona takes no `registry_auth` and is skipped:
    it pulls private images only through registries added to the Daytona
    organization, which every create in the organization can use. Add the
    registry there and send no `registry_auth`.

        Attributes:
            type_ (RegistryAuthType | Unset): The form of the login. Default: RegistryAuthType.BASIC.
            username (str | Unset): The registry user name. `basic` only.
            password (str | Unset): The registry password or token. `basic` only. Never returned.
            aws_access_key_id (str | Unset): The AWS access key id. `aws_ecr` only.
            aws_secret_access_key (str | Unset): The AWS secret access key. `aws_ecr` only. Never returned.
            aws_region (str | Unset): The AWS region of the ECR registry, such as `us-east-1`. `aws_ecr` only.
            gcp_service_account_json (str | Unset): The service account key file, as JSON text. `gcp_artifact` only. At most
                16 KiB. Never returned.
    """

    type_: RegistryAuthType | Unset = RegistryAuthType.BASIC
    username: str | Unset = UNSET
    password: str | Unset = _attrs_field(default=UNSET, repr=False)
    aws_access_key_id: str | Unset = UNSET
    aws_secret_access_key: str | Unset = _attrs_field(default=UNSET, repr=False)
    aws_region: str | Unset = UNSET
    gcp_service_account_json: str | Unset = _attrs_field(default=UNSET, repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        username = self.username

        password = self.password

        aws_access_key_id = self.aws_access_key_id

        aws_secret_access_key = self.aws_secret_access_key

        aws_region = self.aws_region

        gcp_service_account_json = self.gcp_service_account_json

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if username is not UNSET:
            field_dict["username"] = username
        if password is not UNSET:
            field_dict["password"] = password
        if aws_access_key_id is not UNSET:
            field_dict["aws_access_key_id"] = aws_access_key_id
        if aws_secret_access_key is not UNSET:
            field_dict["aws_secret_access_key"] = aws_secret_access_key
        if aws_region is not UNSET:
            field_dict["aws_region"] = aws_region
        if gcp_service_account_json is not UNSET:
            field_dict["gcp_service_account_json"] = gcp_service_account_json

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: RegistryAuthType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = RegistryAuthType(_type_)

        username = d.pop("username", UNSET)

        password = d.pop("password", UNSET)

        aws_access_key_id = d.pop("aws_access_key_id", UNSET)

        aws_secret_access_key = d.pop("aws_secret_access_key", UNSET)

        aws_region = d.pop("aws_region", UNSET)

        gcp_service_account_json = d.pop("gcp_service_account_json", UNSET)

        registry_auth = cls(
            type_=type_,
            username=username,
            password=password,
            aws_access_key_id=aws_access_key_id,
            aws_secret_access_key=aws_secret_access_key,
            aws_region=aws_region,
            gcp_service_account_json=gcp_service_account_json,
        )

        registry_auth.additional_properties = d
        return registry_auth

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
