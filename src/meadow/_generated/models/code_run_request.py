from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.code_run_request_language import CodeRunRequestLanguage
from ..types import UNSET, Unset

T = TypeVar("T", bound="CodeRunRequest")


@_attrs_define
class CodeRunRequest:
    """The body of `POST /v1/sandboxes/{sandbox_id}/code`. Unknown fields return 400.

    Attributes:
        language (CodeRunRequestLanguage): The language of `code`. E2B runs all of them; Daytona runs `python`,
            `javascript` and `typescript`.
        code (str): The code to run. Not empty, at most 262144 bytes.
        context_id (str | Unset): A context an earlier call made with `new_context`. Send it or `new_context`, not both.
            With it, the code runs in that context and `language` must match it.
        new_context (bool | Unset): Make a new context, run the code in it, and return its `context_id`.
        cwd (str | Unset): Working directory for a new context created with `new_context: true`. Requires the `sandbox-
            code-extras` feature flag.
        stream (bool | Unset): When true, stream `stdout`, `stderr`, `result`, `error`, and `done` server-sent events as
            the code executes. Requires the `sandbox-code-extras` feature flag.
        timeout_seconds (int | Unset): How long the code may run, from 1 to 600 seconds. Default 60. At the limit Meadow
            stops it and answers 200 with `error.name` `TimeoutError` and the output so far.
    """

    language: CodeRunRequestLanguage
    code: str = _attrs_field(repr=False)
    context_id: str | Unset = UNSET
    new_context: bool | Unset = UNSET
    cwd: str | Unset = UNSET
    stream: bool | Unset = UNSET
    timeout_seconds: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        language = self.language.value

        code = self.code

        context_id = self.context_id

        new_context = self.new_context

        cwd = self.cwd

        stream = self.stream

        timeout_seconds = self.timeout_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "language": language,
                "code": code,
            }
        )
        if context_id is not UNSET:
            field_dict["context_id"] = context_id
        if new_context is not UNSET:
            field_dict["new_context"] = new_context
        if cwd is not UNSET:
            field_dict["cwd"] = cwd
        if stream is not UNSET:
            field_dict["stream"] = stream
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        language = CodeRunRequestLanguage(d.pop("language"))

        code = d.pop("code")

        context_id = d.pop("context_id", UNSET)

        new_context = d.pop("new_context", UNSET)

        cwd = d.pop("cwd", UNSET)

        stream = d.pop("stream", UNSET)

        timeout_seconds = d.pop("timeout_seconds", UNSET)

        code_run_request = cls(
            language=language,
            code=code,
            context_id=context_id,
            new_context=new_context,
            cwd=cwd,
            stream=stream,
            timeout_seconds=timeout_seconds,
        )

        code_run_request.additional_properties = d
        return code_run_request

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
