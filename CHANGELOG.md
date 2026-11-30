# Changelog

All notable changes to this project are written here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0 a minor version can break the API.

## [Unreleased]

## [0.1.0] - 2026-11-29

The first release.

### Added

- `Meadow` and `AsyncMeadow` clients for every operation of Meadow's own API, generated from its OpenAPI spec with openapi-python-client 0.30.0. Model calls are left to the OpenAI and Anthropic SDKs with Meadow's base URL.
  - `client.sandboxes`: `create`, `route`, `get`, `list`, `update`, `delete`, `wait_running`, `exec`, `exec_background`, `exec_stream`, `get_exec`, `kill_exec`, `write_stdin`, `upload_file`, `download_file`, `download_file_to`, `get_port`, `create_ssh_access`.
  - `client.images`: `create`, `list`, `get`, `delete`, `create_build_context`.
  - `client.projects`: `create`, `list`, `get`, `update`, `delete`, `list_members`, `add_member`, `remove_member`.
  - `client.keys`: `create`, `list`, `get`, `get_current`, `update`, `revoke`, `rotate`.
  - `client.provider_keys`: `list`, `put`, `delete`, `verify`.
  - `client.usage`: `get`, `list_requests`, `get_pricing`, `get_retention`.
  - `client.budgets`: `get`, `put`, `delete` for the account, and `get_project`, `put_project`, `delete_project` for a project.
  - `client.audit_logs`: `list`.
  - `client.members`: `list`, `update`, `remove`. `client.invites`: `list`, `create`, `revoke`, `accept`, `get_link`. `client.me`: `get`, `get_preferences`, `put_preferences`. `client.access_requests`: `create`.
- The method names are the same in the Python, Node and Go SDKs, in each language's casing.
- `api_key=` (or `MEADOW_API_KEY`), or `session_token=` for the calls that need a signed-in person. `usage.get_pricing`, `invites.get_link` and `access_requests.create` send no credential.
- `max_retries=` and `extra_headers=` on every method, `timeout=` on every method except `exec_stream`, and `idempotency_key=` on the calls that send one.
- Retries that follow Meadow's rules, an `Idempotency-Key` on creates and key rotations with an API key (a session token sends one only when you pass it), a total deadline per call, cursor pagination, typed errors, streamed command output, and a `Sandbox` object that deletes itself at the end of a `with` block. `wait_running` waits 300 seconds and polls every second by default.
- Typed results: each method returns the generated model for its answer, and each list a page of those models. `Sandbox` has a typed property for each field of the API object. `_request_id` on every model, page and sandbox handle is the `x-request-id` of the answer.
- Errors: `err.message` is the server's text alone. `str(err)` is `404 sandbox_not_found: no such sandbox (request_id: req_123)`, the same text as in the Node and Go SDKs.
- Safety rules: an https-only base URL, no redirects, no credential in a `repr` or `vars()`, no pickling of a client, no `Authorization` from `default_headers` or `extra_headers`, sanitized error text and transport errors, ids checked before they go into a URL, bounded streams and answers (`max_response_bytes`, `max_download_bytes`), `download_file_to` for large files, and no network client in the generated code.
- Python 3.11 to 3.15.
