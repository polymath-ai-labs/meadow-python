# Changelog

All notable changes to this project are written here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0 a minor version can break the API.

## [Unreleased]

## [0.1.0] - 2026-11-29

The first release.

### Added

- `Meadow` and `AsyncMeadow` clients for sandboxes, images, projects, keys, provider keys, usage, budgets and the audit log, generated from Meadow's OpenAPI spec with openapi-python-client 0.30.0.
- Retries that follow Meadow's rules, `Idempotency-Key` on creates, timeouts, cursor pagination, typed errors, streamed command output, and a `Sandbox` object that deletes itself at the end of a `with` block.
- Safety rules: https-only base URL, no redirects, no credential in a `repr` or `vars()`, no pickling of a client, sanitized error text and transport errors, ids checked before they go into a URL, bounded streams and answers (`max_response_bytes`, `max_download_bytes`), a total deadline per call, `download_file_to` for large files, and no network client in the generated code.
- `_request_id` on every returned model, page and sandbox handle: the `x-request-id` of the answer.
- Typed results: each method returns the generated model for its answer, each list a page of those models, and `Sandbox` has a typed property for each field of the API object. `keys.create`, `keys.update`, `projects.create`, `projects.update`, `usage.get`, `usage.list_requests` and `audit_logs.list` take named keyword arguments, with `extra_body=` on the creates and updates for fields this version does not know.
- `keys.create` no longer requires `name` or `scopes`, as in the API.
- The User-Agent names the Python version, the OS and the CPU architecture.
- Python 3.15 support.

### Fixed

- `provider_keys.put(..., project_ids=[])` sent no `project_ids`, which allowed every project. It now sends `[]`, which allows none.
- `images.create(..., build_on=[])` sent no `build_on`, which built on every provider. It now sends `[]`, which builds on none now.
- An empty `idempotency_key` was replaced by a random one. It is now refused.
- `Sandbox.wait_running(timeout=...)` could sleep and poll past its timeout and then return. No sleep or poll now runs past it.
- `sandboxes.update(id, network=None)` raised `TypeError`. It now sends the open rule set, `{}`.
- `usage.list_requests(status=...)` raised `AttributeError`.
- A list answer with no `data` raised `TypeError`. It is now an empty page.

### Changed

- Names now match the Node and Go SDKs, in each language's casing. These changed before the first release, with no old names kept:
  - `sandboxes.update_network(id, network)` is `sandboxes.update(id, network=...)`, after the API's `updateSandbox`.
  - `images.upload_build_context` is `images.create_build_context`, after the API's `createBuildContext`.
  - `keys.current` is `keys.get_current`, after the API's `getCurrentKey`.
  - A project's budget has its own methods: `budgets.get_project(project_id)`, `budgets.put_project(project_id, ...)` and `budgets.delete_project(project_id)`. `budgets.get`, `put` and `delete` take no `project_id` and always address the account, so a `None` project id can no longer reach the account budget.
  - `ExecEvent.text` is gone. Read `ExecEvent.data`, the API's own field name, which holds the same text for a `stdout` or `stderr` event.
  - The text of a status error is `404 sandbox_not_found: no such sandbox (request_id: req_123)`, the same in every Meadow SDK. It was `Error code: 404 sandbox_not_found - no such sandbox (request_id req_123)`. An error with no server message has an empty `message`; it was `HTTP <status>`.
- `client.sandboxes.wait_running(sandbox_id)` waits on a sandbox by id, as `Sandbox.wait_running()` does, and `Sandbox.exec_background` starts a background command from the handle.
- The README quickstart asks for the smallest sandbox, 1 CPU and 1024 MB.
- Generated types renamed for what they hold: `KeyCreateScopesItem` is `KeyScope`, `KeyCreateAllowedProvidersItem` is `KeyAllowedProvider`, `KeyCreateAllowedSandboxProvidersItem` is `KeyAllowedSandboxProvider`.
