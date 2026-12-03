# Changelog

All notable changes to this project are written here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0 a minor version can break the API.

## Unreleased

Generated from the Meadow API spec at commit 95e1227f142bcfcdc3dfdf7bcd378087df968c3e. Since 0.1.0 Meadow's API added pause and resume, snapshots, volumes, the desktop, a list of sandbox providers, agent sign-ins, and the sandbox providers E2B, Blaxel and Vercel, and a provider key now belongs to one project.

### Added

- `sandboxes.pause(sandbox_id)` and `sandboxes.resume(sandbox_id)`, and `pause()` and `resume()` on the sandbox handle. Only a sandbox created with `capabilities=["pause"]` can pause.
- `sandboxes.snapshot(sandbox_id, memory=, end_sandbox=, name=, ttl_seconds=, wait=)` and `snapshot()` on the handle return a `Snapshot`. `client.snapshots` has `list`, `get`, `delete` and `wait_ready(snapshot_id, timeout=600.0)`, which polls until the snapshot is `ready` and raises `MeadowError` when it is `failed`, `deleting`, `deleted` or `expired`.
- `sandboxes.create_batch(count=..., ...)` starts 1 to 20 copies in one call and returns a list of sandbox handles.
- `client.volumes` with `create(name=...)`, `list`, `get` and `delete`, and `volumes=[{"id", "path", "read_only"}]` on `sandboxes.create`, `create_batch` and `preview_route`. `volumes.delete` returns None after a 204 and the `deleting` volume after a 202.
- `sandboxes.get_desktop_screen(sandbox_id)` returns a PNG as bytes, and `sandboxes.send_desktop_input(sandbox_id, type, ...)` sends one click, drag, scroll, text or key press. Both are on the handle too.
- `client.providers` with `list()` and `get(provider)`: each sandbox provider's configurations, capabilities and access.
- `client.agent_credentials` with `list()`, `put(agent, credential, name=None)` and `delete(agent, name=None)`. Without `name` they use the sign-in named `default`.
- `images.register(builds=[{"provider", "provider_image_ref"}], name=None)` registers images you already have at a provider.
- `provider_keys.list_modal_environments(token_id=, token_secret=)`.
- The sandbox provider slugs `e2b`, `blaxel` and `vercel` wherever a provider is named, `provider_keys` included. A `blaxel` key takes `credentials={"api_key", "workspace"}`, a `vercel` key `{"token", "team_id", "project_id"}`.
- On `sandboxes.create` and `preview_route`: `snapshot_id`, `capabilities`, `isolation`, `os`, top-level `gpu` (a string or `{"type", "count"}`), `agent` and `agent_sign_in`. `provider=` takes `ignore` and `options`. `image` may be left out for the provider's default image.
- `default_output_cap=` on `keys.create`, `keys.update`, `projects.create` and `projects.update`. On the updates, `None` sends null, which removes it.
- Properties on the sandbox handle for the new fields of a sandbox: `agent`, `agent_sign_in`, `paused_at`, `image`, `gpu`, `os`, `isolation`, `region`, `capabilities`, `snapshot_id`, `volumes` and `billing`.
- `meadow.SandboxFailedError`, a `MeadowError`, with `sandbox_id`, `code` (the `failure_reason`), `request_id`, `attempts` and, for `create_batch`, `started_sandbox_ids`. See Changed.
- `APIStatusError.details`: the error's `details` object, sanitized, such as `excluded` for `no_eligible_provider`. `str(err)` ends with it as JSON when it is not empty.
- `invites.resend(invite_id)` emails an open invite again and returns the invite.
- `project_id=` on `provider_keys.set` and `provider_keys.set_key`: the project the key belongs to. Left out, it is not sent, and a new key belongs to the calling API key's project.
- `ProviderKey.project_id`, the project a key belongs to.
- `Invite.email_status`, `email_sent_at` and `email_error`: Meadow now emails an invite when it is made, and these say what happened to the email.
- `format_conversion` in a project's routing (`ProjectWriteRoutingFormatConversion`, `on` or `off`).
- `idle_timeout=` on `exec_stream`: the longest the stream may send nothing before `meadow.ExecStreamTimeoutError`, a subclass of `ExecStreamError`. Left out, it is 120 seconds, or `timeout_seconds` plus 30 when that is longer. `None` turns it off. Meadow sends a keepalive comment after 15 quiet seconds, and the parser skips it.
- `wait_exec(exec_id, timeout=300.0)` on `client.sandboxes` and on the sandbox handle: reads a background command with `wait_seconds` until it ends, and returns it with all of its output. It raises `MeadowError` when `timeout` passes, and the command keeps running.
- `get_exec` and `kill_exec` on the sandbox handle.

### Changed

- An answer with an enum value this version does not list now parses. 0.1.0 raised `InvalidResponseError` on a sandbox `status` of `paused`, and would on any new status, provider, failure reason, attempt outcome or other enum value. The value compares equal to its string and is sent back unchanged. `scripts/open_enums.py` does this for every generated enum. A request argument that the SDK passes to an enum, such as `sandboxes.list(status=...)` or `usage.get(bucket=...)`, is no longer refused before the request: Meadow checks it. `provider_keys` still refuses a provider it does not list.
- `sandboxes.create` raises `SandboxFailedError` when the sandbox in the answer is `failed`, with or without `wait=True`. It returned the failed sandbox before. `wait_running` raises `SandboxFailedError` in place of a plain `MeadowError` when the sandbox becomes `failed`. `create_batch` raises it when any copy failed or was not created, with the ids of the copies that did start. The error's text and fields redact the client's credential and the values the create sent.
- `wait_running` treats a status it does not know as not running yet and keeps polling until `timeout`.
- A snapshot, a volume create and a batch create send an `Idempotency-Key`, and a desktop input is not resent after a 5xx, a timeout or a lost connection.
- Docstrings and the README say "provider" where they said "vendor".
- A blocking `exec` with no `timeout_seconds` now waits 630 seconds. It waited 90. Since 2026-12-02 Meadow kills such a command after 600 seconds; it was 60. `exec_stream`'s default `idle_timeout` stays 120 seconds when `timeout_seconds` is left out.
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
