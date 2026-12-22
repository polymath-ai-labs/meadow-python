#!/usr/bin/env python3
"""Keep credentials and private data out of the repr of the generated models.

openapi-python-client writes attrs classes, and attrs prints every field in
repr(). This script, run by scripts/generate after the generator, marks the
fields below `repr=False`, so logs and tracebacks do not show them. The values
stay on the objects and in to_dict(), so requests and responses are
unchanged.

- Everywhere: `secret`, `webhook_secret`, `private_key`, `password`,
  `aws_secret_access_key`, `gcp_service_account_json`, `credentials`, `token`,
  `ticket`, `headers`, `env`, `stdout`, `stderr`, `credential` (an agent
  sign-in), `token_id` and `token_secret` (a Modal token).
- SSH access: `username`, which the API says is the credential on Daytona.
- Port access: `url`.
- A live desktop link: `url` and `websocket_url` (plus `ticket` above), which
  are bearer credentials.
- An exec attach link: `websocket_url` (plus `ticket` above).
- A signed file link: `url` and `header` (plus `ticket` above), which work with
  no key.
- An egress secret, machine secret or MCP secret write: `value`.
- What a machine holds: file contents read or written in bulk, code results,
  log lines and a desktop screenshot.
- Whole maps of unknown properties: stored provider credentials, environment
  maps (at create and at update) and port access headers.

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
    "aws_secret_access_key",
    "gcp_service_account_json",
    "credentials",
    "token",
    "ticket",
    "headers",
    "env",
    "stdout",
    "stderr",
    "credential",
    "token_id",
    "token_secret",
)
PER_FILE = {
    "custom_api_key_credentials.py": ("api_key",),
    "custom_relay_credentials.py": ("signing_key",),
    "ssh_access.py": ("username",),
    "port_access.py": ("url",),
    "desktop_stream.py": ("url", "websocket_url"),
    "exec_attach.py": ("websocket_url",),
    "file_link.py": ("url", "header"),
    "egress_secret_put.py": ("value",),
    "machine_secret_put.py": ("value",),
    "mcp_secret_put.py": ("value",),
    "file_bulk_read_entry.py": ("content", "content_base64"),
    "file_bulk_write_entry.py": ("content", "content_base64"),
    "code_run_result.py": ("results",),
    "machine_log_entry.py": ("message",),
    "desktop_actions_result.py": ("screenshot_base64",),
    "machine_connection_native_ssh.py": ("username",),
    "machine_connection_relay.py": ("websocket_url", "client_grant", "guest_grant"),
    "project_agent_login.py": ("user_code", "verification_url"),
    "submit_project_agent_login_code_request.py": ("code",),
    "send_machine_inbox_message_request.py": ("body",),
    "machine_inbox_message.py": ("body",),
    "post_bus_channel_message_request.py": ("body",),
    "bus_message.py": ("body",),
    "machine_agent_login.py": ("channel_ticket", "device_user_code"),
    "submit_machine_agent_login_code_request.py": ("code",),
    "create_ci_installation_request.py": ("github_user_token", "github_oauth_code"),
    "byoc_pairing_created.py": ("device_code", "user_code"),
    "byoc_pairing_poll_request.py": ("device_code", "proof_signature"),
    "byoc_claim.py": ("start_auth_nonce",),
    "byoc_agent_start_ack_request.py": ("start_auth_nonce",),
}
WHOLE_CLASS = (
    "provider_key_write_credentials.py",
    "named_provider_key_write_credentials.py",
    "user_api_key_put_credentials.py",
    "machine_create_env.py",
    "machine_env_update_set.py",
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
