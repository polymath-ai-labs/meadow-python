"""The distribution name is one value: ``name`` in pyproject.toml. The docs
that a user reads say it, and the release workflow reads it instead of
spelling it."""

from __future__ import annotations

import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["name"]


def test_the_readme_installs_the_distribution() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"pip install {NAME}\n" in readme
    assert f"https://pypi.org/project/{NAME}/" in readme


def test_the_security_policy_names_the_distribution() -> None:
    assert f"`{NAME}`" in (ROOT / "SECURITY.md").read_text(encoding="utf-8")


def test_the_release_workflow_reads_the_name_from_pyproject() -> None:
    workflow = (ROOT / ".github" / "workflows" / "release.yml").read_text(encoding="utf-8")
    steps = [line for line in workflow.splitlines() if not line.lstrip().startswith("#")]
    assert not [line for line in steps if NAME in line]
    assert 'tomllib.load(open("pyproject.toml", "rb"))["project"]["name"]' in workflow


def test_the_lock_file_has_the_same_name() -> None:
    lock = (ROOT / "uv.lock").read_text(encoding="utf-8")
    assert f'name = "{NAME}"\nversion = ' in lock
