from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.code_error import CodeError
    from ..models.code_result import CodeResult


T = TypeVar("T", bound="CodeRunResult")


@_attrs_define
class CodeRunResult:
    """What a run of code returned.

    Attributes:
        context_id (None | str): The context the code ran in: the one sent or made, or null for the default context.
        stdout (str): What the code printed to stdout, up to 1 MiB. On Daytona without a context, stdout and stderr
            together.
        stderr (str): What the code printed to stderr, up to 1 MiB.
        results (list[CodeResult]): The typed results, such as the value of the last expression or a chart, in order.
            Daytona returns charts from a run without a context, and none from a context.
        error (CodeError | None): The error the code raised, or null.
        truncated (bool): True when Meadow cut stdout, stderr or the results at a limit.
        duration_ms (int): How long the run took, in milliseconds.
    """

    context_id: None | str
    stdout: str = _attrs_field(repr=False)
    stderr: str = _attrs_field(repr=False)
    results: list[CodeResult] = _attrs_field(repr=False)
    error: CodeError | None
    truncated: bool
    duration_ms: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        from ..models.code_error import CodeError  # noqa: PLC0415

        context_id: None | str
        context_id = self.context_id

        stdout = self.stdout

        stderr = self.stderr

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        error: dict[str, Any] | None
        if isinstance(self.error, CodeError):
            error = self.error.to_dict()
        else:
            error = self.error

        truncated = self.truncated

        duration_ms = self.duration_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "context_id": context_id,
                "stdout": stdout,
                "stderr": stderr,
                "results": results,
                "error": error,
                "truncated": truncated,
                "duration_ms": duration_ms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.code_error import CodeError  # noqa: PLC0415
        from ..models.code_result import CodeResult  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_context_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        context_id = _parse_context_id(d.pop("context_id"))

        stdout = d.pop("stdout")

        stderr = d.pop("stderr")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = CodeResult.from_dict(results_item_data)

            results.append(results_item)

        def _parse_error(data: object) -> CodeError | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_0 = CodeError.from_dict(data)

                return error_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CodeError | None, data)

        error = _parse_error(d.pop("error"))

        truncated = d.pop("truncated")

        duration_ms = d.pop("duration_ms")

        code_run_result = cls(
            context_id=context_id,
            stdout=stdout,
            stderr=stderr,
            results=results,
            error=error,
            truncated=truncated,
            duration_ms=duration_ms,
        )

        code_run_result.additional_properties = d
        return code_run_result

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
