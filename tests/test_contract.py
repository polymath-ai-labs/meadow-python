"""Runs the README's Quickstart against a live Meadow.

Skipped unless MEADOW_API_KEY is set and MEADOW_CONTRACT_TEST=1. Run it
with scripts/contract. It
creates one sandbox, named meadow-test-sdk-python, and the Quickstart deletes
it. The test then reads the sandbox back to confirm it is ending.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

import meadow

README = Path(__file__).resolve().parent.parent / "README.md"
NAME = "meadow-test-sdk-python"

pytestmark = [
    pytest.mark.contract,
    pytest.mark.skipif(
        not os.environ.get("MEADOW_API_KEY") or os.environ.get("MEADOW_CONTRACT_TEST") != "1",
        reason="needs MEADOW_API_KEY and MEADOW_CONTRACT_TEST=1",
    ),
]


def quickstart() -> str:
    text = README.read_text(encoding="utf-8")
    section = text.split("\n## Quickstart\n", 1)[1].split("\n## ", 1)[0]
    match = re.search(r"```python\n(.*?)```", section, re.S)
    assert match, "README has no python block under ## Quickstart"
    return match.group(1)


def sweep() -> None:
    """Delete any sandbox this test made that is still live. Runs when the
    Quickstart fails or times out before its own delete."""
    with meadow.Meadow() as client:
        for sandbox in client.sandboxes.list():
            if sandbox.name == NAME and sandbox.status not in ("terminating", "terminated"):
                client.sandboxes.delete(sandbox.id)


def test_quickstart_runs() -> None:
    code = quickstart()
    assert '"my-first-sandbox"' in code
    try:
        result = subprocess.run(
            [sys.executable, "-c", code.replace('"my-first-sandbox"', f'"{NAME}"')],
            capture_output=True,
            text=True,
            timeout=900,
        )
    except subprocess.TimeoutExpired:
        sweep()
        raise
    if result.returncode != 0:
        sweep()
    print(result.stdout)
    print(result.stderr, file=sys.stderr)
    assert result.returncode == 0
    for line in ("exit code 0", "hello from the sandbox", "hello from your machine", "line 3", "stream exit code 0"):
        assert line in result.stdout

    sandbox_id = re.search(r"sandbox (sbx_\w+) is running", result.stdout)
    assert sandbox_id
    with meadow.Meadow() as client:
        after = client.sandboxes.get(sandbox_id.group(1))
    assert after.status in ("terminating", "terminated")
    assert after.name == NAME
