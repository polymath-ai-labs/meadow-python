# Changelog

All notable changes to this project are written here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0 a minor version can break the API.

## [Unreleased]

### Changed

- Method names now match the Node and Go SDKs one for one, before the first upload:
  - `sandboxes.route` is `sandboxes.preview_route`, and `sandboxes.get_port` is `sandboxes.get_port_access`.
  - The methods that store a value are named `set`: `budgets.set`, `budgets.set_project`, `provider_keys.set` and `me.set_preferences` (they were `put`, `put_project`, `put` and `put_preferences`).
- `meadow.check_base_url` is no longer exported. The client checks `base_url` itself.
- No type in `meadow.types` carries a status code or a generator branch number in its name:
  - `CreateKeyResponse201` is `CreatedKey`, and `RotateKeyResponse200` is `RotatedKey`.
  - Each `List...Response200` is named for what it holds, such as `SandboxList` and `KeyList`. Their `object` enums are one `ListObject`.
  - A nullable enum is one class: `SandboxProvider`, `SandboxFailureReason`, `ExecFailureReason`, `KeyLimitAction` and `KeyLimitReset` replace the `...Type0`, `...Type1`, `...Type2Type1` and `...Type3Type1` classes. `KeyUpdate` uses `KeyAllowedProvider` and `KeyAllowedSandboxProvider`, as `KeyCreate` does.
  - `BudgetWriteNotificationChannelType0` is `BudgetNotificationChannel`.
  - The error body's inner object is `ErrorDetail`, with `ErrorType`, `ErrorOutcome` and `ErrorRetry` (they were `ErrorError`, `ErrorErrorType`, `ErrorErrorOutcome` and `ErrorErrorRetry`).

### Added

- `usage.get_generation(generation_id)` reads one model call, by Meadow's request id or by the `id` in the provider's answer, in OpenRouter's generation shape. It returns a `Generation`, and raises `NotFoundError` with code `generation_not_found` for an id it cannot read.
- `ModelRouting` has `sort` (`ModelRoutingSortBy`, or `ModelRoutingSortOptions` with `by` and `partition`) and `max_price` (`ModelRoutingMaxPrice`), for a project's `routing.models`.
- `openapi.yaml` is the API spec as of commit 4cc9cb95fe3f051eea2bdeb4423167460018b93f.
- `raw_error` is declared on every `MeadowError`, so typed code reads it without `type: ignore`. It is `None` unless a local failure, such as reading an upload source or writing a download, caused the error.

### Fixed

- The docs of `provider_keys.set` say that `project_ids=[]` is refused with a 400. It used to limit the key to no project.
- `sandboxes.delete` and `Sandbox.delete` return `None` for a 404 only when its code is `sandbox_not_found`. Any other 404, such as one for a wrong `base_url` path, raises `NotFoundError`.
- `Meadow` and `AsyncMeadow` refuse a bad `max_retries` with the same `MeadowError` a single call raises. They also refuse a `timeout` that is not a finite number of seconds above 0 or `None`, and a `max_response_bytes` or `max_download_bytes` that is not a whole number above 0.
- `wait_running` refuses an `interval` that is not above 0, before any request. An `interval` of 0 polled with no pause.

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
