#!/usr/bin/env python3
"""Keep credentials and private data out of the repr of the generated models.

openapi-python-client writes attrs classes, and attrs prints every field in
repr(). This script, run by scripts/generate after the generator, marks the
fields below `repr=False`, so logs and tracebacks do not show them. The values
stay on the objects and in to_dict(), so requests and responses are
unchanged.

- Everywhere: `secret`, `webhook_secret`, `private_key`, `password`,
  `credentials`, `token`, `headers`, `env`, `stdout`, `stderr`,
  `credential` (an agent sign-in), `token_id` and `token_secret` (a Modal token).
- SSH access: `username`, which the API says is the credential on Daytona.
- Port access: `url`.
- A live desktop link: `url` and `websocket_url`, which are bearer links.
- A signed file link: `url`, `ticket` and `header`, which are bearer links.
- File content read or written in bulk: `content` and `content_base64`.
- A stored egress or MCP secret being written: `value`.
- A ticket to attach to a command's terminal: `ticket`.
- A sandbox's MCP gateway: `url`, which works with the token.
- What a sandbox or a build printed: a log line's `message` and `fields`,
  a code run's results and error text, and the `code` sent to run.
- A desktop accessibility node's `value`, and the `value` an action types,
  which can be a password field's text.
- Whole maps of unknown properties: stored vendor credentials, environment
  maps and port access headers.

Usage: redact_reprs.py <generated package dir>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

SENSITIVE = (
    "secret",
    "webhook_secret",
    "private_key",
    "password",
    "credentials",
    "token",
    "headers",
    "env",
    "stdout",
    "stderr",
    "credential",
    "token_id",
    "token_secret",
)
PER_FILE = {
    "ssh_access.py": ("username",),
    "port_access.py": ("url",),
    "desktop_stream.py": ("url", "websocket_url"),
    "file_link.py": ("url", "ticket", "header"),
    "file_bulk_read_entry.py": ("content", "content_base64"),
    "file_bulk_write_entry.py": ("content", "content_base64"),
    "egress_secret_put.py": ("value",),
    "mcp_secret_put.py": ("value",),
    "exec_attach.py": ("ticket",),
    "mcp_gateway_token.py": ("url",),
    "sandbox_log_entry.py": ("message", "fields"),
    "image_build_log_entry.py": ("message",),
    "code_run_request.py": ("code",),
    "code_result.py": ("text", "html", "markdown", "latex", "svg", "png", "jpeg", "json", "javascript", "chart"),
    "code_error.py": ("value", "traceback"),
    "desktop_a11y_node.py": ("value",),
    "desktop_a11y_action_request.py": ("value",),
}
WHOLE_CLASS = (
    "provider_key_write_credentials.py",
    "sandbox_create_env.py",
    "exec_request_env.py",
    "port_access_headers.py",
)

IMPORTED = re.compile(r"^from attrs import field as _attrs_field$", re.M)
ADDITIONAL = re.compile(
    r"^    additional_properties: dict\[str, (?P<type>[^\]]+)\] = _attrs_field\(init=False, factory=dict\)$",
    re.M,
)


def field_pattern(names: tuple[str, ...]) -> re.Pattern[str]:
    return re.compile(
        r"^(?P<indent>    )(?P<name>" + "|".join(names) + r"): (?P<type>[^=\n]+?)(?: = (?P<default>[^\n]+))?$",
        re.M,
    )


def redact(text: str, filename: str) -> str:
    def field(match: re.Match[str]) -> str:
        default = match.group("default")
        if default is not None and default.startswith(("_attrs_field(", "field(")):
            return match.group(0)
        args = f"default={default}, repr=False" if default is not None else "repr=False"
        return f"{match.group('indent')}{match.group('name')}: {match.group('type')} = _attrs_field({args})"

    text = field_pattern(SENSITIVE + PER_FILE.get(filename, ())).sub(field, text)
    if filename in WHOLE_CLASS:
        text = ADDITIONAL.sub(
            lambda m: (
                f"    additional_properties: dict[str, {m.group('type')}] = "
                "_attrs_field(init=False, factory=dict, repr=False)"
            ),
            text,
        )
    return text


def ensure_import(text: str, filename: str) -> str:
    """Add `from attrs import field as _attrs_field` after the first attrs
    import when the file uses the name and does not import it."""
    if "_attrs_field(" not in text or IMPORTED.search(text):
        return text
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line.startswith("from attrs import"):
            lines.insert(i + 1, "from attrs import field as _attrs_field")
            return "\n".join(lines)
    raise SystemExit(f"redact_reprs: {filename} uses _attrs_field and imports nothing from attrs")


def main(root: Path) -> int:
    """Only the models are attrs classes; the endpoint modules are left alone."""
    changed = 0
    for path in sorted((root / "models").glob("*.py")):
        text = path.read_text(encoding="utf-8")
        new = ensure_import(redact(text, path.name), path.name)
        if new != text:
            path.write_text(new, encoding="utf-8")
            changed += 1
    print(f"redact_reprs: {changed} files")
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
