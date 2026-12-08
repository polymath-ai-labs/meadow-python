from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BucketMount")


@_attrs_define
class BucketMount:
    """
    Attributes:
        bucket (str): The bucket name, as in the key's `allowed_provider_buckets`.
        path (str): Where the bucket appears in the machine. The rules of `volumes[].path`, and no
            bucket and volume may share a path or sit one inside the other.
        read_only (bool | Unset): Mount read-only. `false` needs a `read_write` entry on the key. Default: True.
        key_prefix (str | Unset): Mount only the objects under this prefix, such as `runs/2026/`. Ends with `/`.
        endpoint_url (str | Unset): The bucket's endpoint, for R2 or Google Cloud Storage. Left out means AWS S3.
            Only `https` and a host under `r2.cloudflarestorage.com`, or
            `storage.googleapis.com`.
        secret (str | Unset): The name of a provider secret that holds the bucket's credentials, in the key's
            `allowed_provider_secrets`. Left out mounts a public bucket.
    """

    bucket: str
    path: str
    read_only: bool | Unset = True
    key_prefix: str | Unset = UNSET
    endpoint_url: str | Unset = UNSET
    secret: str | Unset = _attrs_field(default=UNSET, repr=False)
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        bucket = self.bucket

        path = self.path

        read_only = self.read_only

        key_prefix = self.key_prefix

        endpoint_url = self.endpoint_url

        secret = self.secret

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bucket": bucket,
                "path": path,
            }
        )
        if read_only is not UNSET:
            field_dict["read_only"] = read_only
        if key_prefix is not UNSET:
            field_dict["key_prefix"] = key_prefix
        if endpoint_url is not UNSET:
            field_dict["endpoint_url"] = endpoint_url
        if secret is not UNSET:
            field_dict["secret"] = secret

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bucket = d.pop("bucket")

        path = d.pop("path")

        read_only = d.pop("read_only", UNSET)

        key_prefix = d.pop("key_prefix", UNSET)

        endpoint_url = d.pop("endpoint_url", UNSET)

        secret = d.pop("secret", UNSET)

        bucket_mount = cls(
            bucket=bucket,
            path=path,
            read_only=read_only,
            key_prefix=key_prefix,
            endpoint_url=endpoint_url,
            secret=secret,
        )

        bucket_mount.additional_properties = d
        return bucket_mount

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
