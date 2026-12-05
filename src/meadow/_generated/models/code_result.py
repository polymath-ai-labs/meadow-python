from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.code_result_chart import CodeResultChart


T = TypeVar("T", bound="CodeResult")


@_attrs_define
class CodeResult:
    """One typed result. Each format the provider returned is a field; images are base64.

    Attributes:
        main (bool): True for the value of the last expression, false for something the code displayed, such as a chart.
        text (str | Unset):
        html (str | Unset):
        markdown (str | Unset):
        latex (str | Unset):
        svg (str | Unset):
        png (str | Unset): A PNG image, base64.
        jpeg (str | Unset): A JPEG image, base64.
        json (Any | Unset): A JSON value the code displayed.
        javascript (str | Unset):
        chart (CodeResultChart | Unset): The provider's description of a chart: its type, title, axes and data.
        omitted (list[str] | Unset): Formats Meadow dropped because each was over 2 MiB, such as `png`.
    """

    main: bool
    text: str | Unset = _attrs_field(default=UNSET, repr=False)
    html: str | Unset = _attrs_field(default=UNSET, repr=False)
    markdown: str | Unset = _attrs_field(default=UNSET, repr=False)
    latex: str | Unset = _attrs_field(default=UNSET, repr=False)
    svg: str | Unset = _attrs_field(default=UNSET, repr=False)
    png: str | Unset = _attrs_field(default=UNSET, repr=False)
    jpeg: str | Unset = _attrs_field(default=UNSET, repr=False)
    json: Any | Unset = _attrs_field(default=UNSET, repr=False)
    javascript: str | Unset = _attrs_field(default=UNSET, repr=False)
    chart: CodeResultChart | Unset = _attrs_field(default=UNSET, repr=False)
    omitted: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)
    _request_id: str | None = _attrs_field(default=None, init=False, repr=False, eq=False)

    def to_dict(self) -> dict[str, Any]:
        main = self.main

        text = self.text

        html = self.html

        markdown = self.markdown

        latex = self.latex

        svg = self.svg

        png = self.png

        jpeg = self.jpeg

        json = self.json

        javascript = self.javascript

        chart: dict[str, Any] | Unset = UNSET
        if not isinstance(self.chart, Unset):
            chart = self.chart.to_dict()

        omitted: list[str] | Unset = UNSET
        if not isinstance(self.omitted, Unset):
            omitted = self.omitted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "main": main,
            }
        )
        if text is not UNSET:
            field_dict["text"] = text
        if html is not UNSET:
            field_dict["html"] = html
        if markdown is not UNSET:
            field_dict["markdown"] = markdown
        if latex is not UNSET:
            field_dict["latex"] = latex
        if svg is not UNSET:
            field_dict["svg"] = svg
        if png is not UNSET:
            field_dict["png"] = png
        if jpeg is not UNSET:
            field_dict["jpeg"] = jpeg
        if json is not UNSET:
            field_dict["json"] = json
        if javascript is not UNSET:
            field_dict["javascript"] = javascript
        if chart is not UNSET:
            field_dict["chart"] = chart
        if omitted is not UNSET:
            field_dict["omitted"] = omitted

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.code_result_chart import CodeResultChart  # noqa: PLC0415

        d = dict(src_dict)
        main = d.pop("main")

        text = d.pop("text", UNSET)

        html = d.pop("html", UNSET)

        markdown = d.pop("markdown", UNSET)

        latex = d.pop("latex", UNSET)

        svg = d.pop("svg", UNSET)

        png = d.pop("png", UNSET)

        jpeg = d.pop("jpeg", UNSET)

        json = d.pop("json", UNSET)

        javascript = d.pop("javascript", UNSET)

        _chart = d.pop("chart", UNSET)
        chart: CodeResultChart | Unset
        if isinstance(_chart, Unset):
            chart = UNSET
        else:
            chart = CodeResultChart.from_dict(_chart)

        omitted = cast(list[str], d.pop("omitted", UNSET))

        code_result = cls(
            main=main,
            text=text,
            html=html,
            markdown=markdown,
            latex=latex,
            svg=svg,
            png=png,
            jpeg=jpeg,
            json=json,
            javascript=javascript,
            chart=chart,
            omitted=omitted,
        )

        code_result.additional_properties = d
        return code_result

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
