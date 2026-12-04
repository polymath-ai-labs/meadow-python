"""Every Python snippet in README.md, and every file in examples/, runs
against the in-process fake in tests/fake_meadow.py. The README's
Quickstart also runs live in the contract test."""

from __future__ import annotations

import re
import runpy
import sys
import types
from pathlib import Path
from typing import Any

import pytest

import meadow
from tests.fake_meadow import patched_clients

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")
EXAMPLES = sorted((ROOT / "examples").glob("*.py"))


def python_snippets(text: str) -> list[tuple[int, str]]:
    """Each fenced ``python`` block, with the README line it starts on."""
    return [
        (text.count("\n", 0, match.start()) + 2, match.group(1))
        for match in re.finditer(r"^```python\n(.*?)^```$", text, re.S | re.M)
    ]


SNIPPETS = python_snippets(README)


def openai_stub(monkeypatch: pytest.MonkeyPatch) -> dict[str, Any]:
    """A stand-in ``openai`` module that records how the client was built."""
    seen: dict[str, Any] = {}

    class OpenAI:
        def __init__(self, **options: Any) -> None:
            seen.update(options)

    monkeypatch.setitem(sys.modules, "openai", types.SimpleNamespace(OpenAI=OpenAI))
    return seen


@pytest.mark.parametrize(("line", "code"), SNIPPETS, ids=[f"README.md:{line}" for line, _ in SNIPPETS])
def test_a_readme_snippet_runs(line: int, code: str, monkeypatch: pytest.MonkeyPatch) -> None:
    seen = openai_stub(monkeypatch)
    with patched_clients(monkeypatch) as server:
        exec(compile(code, f"README.md:{line}", "exec"), {"__name__": "__readme__"})
    if "client.models.openai_base_url()" in code:
        assert seen["base_url"].endswith("/v1")
        assert server.requests, "the snippet made no call"
    elif "from openai import OpenAI" in code:
        assert seen["base_url"] == meadow.DEFAULT_BASE_URL + "/v1"
    else:
        assert server.requests, "the snippet made no call"


def test_the_readme_has_its_sections() -> None:
    headings = re.findall(r"^## (.+)$", README, re.M)
    for section in (
        "Installation",
        "Usage",
        "Authentication",
        "Quickstart",
        "Errors",
        "Pagination",
        "Streaming",
        "Retries",
        "Timeouts",
        "Versioning",
    ):
        assert section in headings
    assert "https://docs.usemeadow.ai" in README
    assert len(SNIPPETS) >= 10


def test_the_first_call_is_ten_lines_or_fewer() -> None:
    usage = README.split("\n## Usage\n", 1)[1].split("\n## ", 1)[0]
    first = python_snippets(usage)[0][1]
    assert len(first.strip().splitlines()) <= 10


@pytest.mark.parametrize("path", EXAMPLES, ids=[path.name for path in EXAMPLES])
def test_an_example_runs(path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    with patched_clients(monkeypatch) as server:
        runpy.run_path(str(path), run_name="__main__")
    assert server.requests
    assert capsys.readouterr().out


def test_the_quickstart_example_is_the_readme_quickstart() -> None:
    section = README.split("\n## Quickstart\n", 1)[1].split("\n## ", 1)[0]
    readme_code = python_snippets(section)[0][1]
    example = (ROOT / "examples" / "quickstart.py").read_text(encoding="utf-8")
    assert example.split('"""', 2)[2].lstrip("\n") == readme_code
