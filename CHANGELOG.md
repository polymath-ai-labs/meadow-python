# Changelog

All notable changes to this project are written here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0 a minor version can break the API.

## [0.2.0] - 2026-12-01

Generated from the Meadow API spec at commit c09b841c2bf696d9ddc374509170953de38dd6b2. Meadow's API changed so that a provider key belongs to one project.

### Added

- `invites.resend(invite_id)` emails an open invite again and returns the invite.
- `project_id=` on `provider_keys.set` and `provider_keys.set_key`: the project the key belongs to. Left out, it is not sent, and a new key belongs to the calling API key's project.
- `ProviderKey.project_id`, the project a key belongs to.
- `Invite.email_status`, `email_sent_at` and `email_error`: Meadow now emails an invite when it is made, and these say what happened to the email.
- `format_conversion` in a project's routing (`ProjectWriteRoutingFormatConversion`, `on` or `off`).
- `idle_timeout=` on `exec_stream`: the longest the stream may send nothing before `meadow.ExecStreamTimeoutError`, a subclass of `ExecStreamError`. Left out, it is 120 seconds, or `timeout_seconds` plus 30 when that is longer. `None` turns it off. Meadow sends a keepalive comment after 15 quiet seconds, and the parser skips it.
- `wait_exec(exec_id, timeout=300.0)` on `client.sandboxes` and on the sandbox handle: reads a background command with `wait_seconds` until it ends, and returns it with all of its output. It raises `MeadowError` when `timeout` passes, and the command keeps running.
- `get_exec` and `kill_exec` on the sandbox handle.

### Changed

- A blocking `exec` with no `timeout_seconds` now waits 630 seconds. It waited 90. Since 2026-12-01 Meadow kills such a command after 600 seconds; it was 60. `exec_stream`'s default `idle_timeout` stays 120 seconds when `timeout_seconds` is left out.
- `exec_stream` had no read timeout, so a stream that went quiet could block forever. It now has `idle_timeout` (see Added).
- `Invite` requires `email_status`, `email_sent_at` and `email_error`, which Meadow sends from 2026-12-01. An answer without them raises `InvalidResponseError`.
- The provider key calls that name a key by provider or by name act on the keys of the project in context: the API key's project, or the project a session token sends in `x-meadow-project`. With a session token, pass that header with `default_headers=` or `extra_headers=`; without it these calls get 400 `parameter_missing`. `list` with a session token and no header lists every key of the projects the person may see.
- `provider_keys.delete` and `delete_key` raise `ConflictError` with code `provider_key_in_use` while a `daytona` or `modal` key still has sandboxes on it. The docstrings say to switch the key off with `update_key(..., disabled=True)` instead.
- The docstrings of `invites.create` and of the provider key calls, and the README, describe the API as of this spec.

### Deprecated

- `project_ids=` on `provider_keys.set` and `set_key`. Pass `project_id=`. The API takes `project_ids` only as a list of one project, and refuses a list of more than one with a 400.
- `project_ids=` on `provider_keys.update_key`. A key cannot move to another project: the API accepts only the key's own project. To use the same credential in another project, store it there with `set_key`.
- `ProviderKey.project_ids`. Read `project_id`.

## [0.1.0] - 2026-12-01

The first release.

### Added

- `Meadow` and `AsyncMeadow` clients for every operation of Meadow's own API, generated with openapi-python-client 0.30.0 from its OpenAPI spec at commit 1dd391ad8189694d6c5b2b1a53199040f217a801. Model calls are left to the OpenAI and Anthropic SDKs with Meadow's base URL.
  - `client.sandboxes`: `create`, `preview_route`, `get`, `list`, `update`, `delete`, `wait_running`, `exec`, `exec_background`, `exec_stream`, `get_exec`, `kill_exec`, `write_stdin`, `upload_file`, `download_file`, `download_file_to`, `get_port_access`, `create_ssh_access`.
  - `client.images`: `create`, `list`, `get`, `delete`, `create_build_context`.
  - `client.projects`: `create`, `list`, `get`, `update`, `delete`, `list_members`, `add_member`, `remove_member`.
  - `client.keys`: `create`, `list`, `get`, `get_current`, `update`, `revoke`, `rotate`.
  - `client.provider_keys`: `list`, `set`, `delete`, `verify` for a provider's first key, and `set_key`, `update_key`, `delete_key`, `verify_key`, `reorder` for named keys. `list` has one entry per key, with its `name`, `position`, `disabled`, `allowed_models` and the `project_ids` it serves. A key serves only the projects it names: `set` and `set_key` send `project_ids` only when you pass it, so a new key gets the calling key's project.
  - `client.usage`: `get`, `list_requests`, `get_generation`, `get_pricing`, `get_retention`.
  - `client.budgets`: `get`, `set`, `delete` for the account, and `get_project`, `set_project`, `delete_project` for a project.
  - `client.audit_logs`: `list`.
  - `client.members`: `list`, `update`, `remove`. `client.invites`: `list`, `create`, `revoke`, `accept`, `get_link`. `client.me`: `get`, `get_preferences`, `set_preferences`. `client.access_requests`: `create`.
- The method names are the same in the Python, Node and Go SDKs, in each language's casing.
- `meadow.types` holds the API's objects. No type name carries a status code or a generator branch number: a create answers `CreatedKey`, a list `SandboxList` and the like, a nullable enum is one class, such as `SandboxFailureReason`, and the error body's inner object is `ErrorDetail`.
- `api_key=` (or `MEADOW_API_KEY`), or `session_token=` for the calls that need a signed-in person. `usage.get_pricing`, `invites.get_link` and `access_requests.create` send no credential.
- An API key or session token, from an option or `MEADOW_API_KEY`, loses spaces, tabs and line breaks at both ends, so a key read from a file with its trailing newline works. A value of only whitespace counts as empty. A CR, LF or NUL inside it raises `MeadowError` when the client is made, with a message that names where the key came from and never holds it.
- `max_retries=` and `extra_headers=` on every method, `timeout=` on every method except `exec_stream`, and `idempotency_key=` on the calls that send one.
- Retries that follow Meadow's rules, an `Idempotency-Key` on creates and key rotations with an API key (a session token sends one only when you pass it), a total deadline per call, cursor pagination, typed errors, streamed command output, and a `Sandbox` object that deletes itself at the end of a `with` block. `wait_running` waits 300 seconds and polls every second by default.
- Options are checked when the client is made and on each call: `max_retries` is a whole number from 0, `timeout` a finite number of seconds above 0 or `None`, `max_response_bytes` and `max_download_bytes` whole numbers above 0, and the `interval` of `wait_running` above 0.
- Typed results: each method returns the generated model for its answer, and each list a page of those models. `usage.get_generation` returns the `Generation` inside the answer's `data`. A `Generation` and a `UsageRequest` carry `error_code`, the code Meadow answered with when it refused or failed the call. `Sandbox` has a typed property for each field of the API object. `_request_id` on every model, page and sandbox handle is the `x-request-id` of the answer.
- Errors: `err.message` is the server's text alone. `str(err)` is `404 sandbox_not_found: no such sandbox (request_id: req_123)`, the same text as in the Node and Go SDKs. `err.raw_error` is the local failure behind an error, such as an upload source that could not be read, or `None`. `sandboxes.delete` returns `None` for a 404 only when its code is `sandbox_not_found`; any other 404 raises `NotFoundError`.
- Safety rules: an https-only base URL, no redirects, no credential in a `repr` or `vars()`, no pickling of a client, no `Authorization` from `default_headers` or `extra_headers`, sanitized error text and transport errors, ids checked before they go into a URL, bounded streams and answers (`max_response_bytes`, `max_download_bytes`), `download_file_to` for large files, and no network client in the generated code.
- Python 3.11 to 3.15.
