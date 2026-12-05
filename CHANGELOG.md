# Changelog

All notable changes to this project are written here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0 a minor version can break the API.

## [Unreleased]

Made from the Meadow API spec at commit 6cee86475a80e74a99b2e51672732d5c9bd261ff.

### Changed

- `sandbox.ports` is now the ports group (`get`, `publish`, `unpublish`, `list_for_exec`). It still acts as the list of ports opened at create: it iterates, indexes, has a length, supports `in` and compares equal to a list. When the API leaves `ports` out it is an empty list; the raw value, `UNSET` in that case, is `sandbox.ports.opened`.
- `providers.list()` and `providers.get()` read a provider with no `configurations`, and a list with no `capabilities`, as empty lists. Before, an answer that left one of them out failed to parse.
- `str()` of an API error ends with `hint: ...` and `docs: ...` when the answer has them.
- `sandbox.sidecars` is now the sidecars group (see Added). What the sandbox declared at create, which `sandbox.sidecars` returned before, is `sandbox.sidecars.declared`.

### Added

- `sandbox.files`, and `client.sandboxes.files(sandbox_id)`: `read`, `read_text`, `write`, `upload`, `download`, `download_to`, `list`, `stat`, `exists`, `mkdir`, `move`, `copy`, `delete`, `chmod`, `set_permissions`, `symlink`, `search`, `search_contents`, `find`, `replace`, `read_many`, `write_many`, `sign_link`, `revoke_links` and `watch`. All but the first six are behind feature flags that may be off for your account. `upload_file`, `download_file` and `download_file_to` still work, on the handle and on `client.sandboxes`, and do the same as `files.upload`, `download` and `download_to`.
- `meadow.FileWatchEvent`, the events `files.watch` yields, with `entry` (a `FileEntry`) and `reason`.
- `sandbox.ports`, and `client.sandboxes.ports(sandbox_id)`: `get(port)`, `publish(port, ttl_seconds=, cors_origins=)`, `unpublish(port)` and `list_for_exec(exec_id)`.
- `client.models`: `list()`, `get(model)`, `list_gemini()`, `get_gemini(model)`, and `openai_base_url()`, `anthropic_base_url()` and `google_base_url()` for pointing those SDKs at Meadow.
- `check=True` on `exec`, `exec_stream` and `wait_exec` raises the new `meadow.CommandFailedError` when a command exits with a code other than 0. It has `exit_code`, `stdout`, `stderr`, `timed_out` and `exec_id`; its message holds only the exit code.
- `on_stdout=` and `on_stderr=` on `exec_stream` and `exec`. With them `exec` streams the command and still returns the whole result. With `AsyncMeadow` a callback may be a coroutine function.
- `hint` and `docs_url` on `APIStatusError`, from the API's error body. Both are None when the answer has none, and `docs_url` is kept only when it is a plain `https` link.
- `sandboxes.revoke_ssh_access(sandbox_id)` revokes the SSH credentials a sandbox gave out. It is behind the `sandbox-ssh-providers` flag, which may be off for your account.
- Sandbox handle properties for the new fields: `provider_secrets`, `bucket_mounts`, `workload_identity`, `mcp_servers`, `persistent_storage` and `paused_delete_at`.
- `spend_headers=` and `tool_hold=` on `keys.create` and `keys.update`, `source=` on `keys.list` (`api` or `playground`), and `outcome=` on `usage.list_requests`. `limit_action="pause_sandboxes"` is accepted on `keys.create` and `keys.update`.
- New key, usage, pricing and webhook types in `meadow.types`, including `Key.limit_available`, `Key.limit_reserved`, `Key.source`, `Key.tool_hold_effect`, `Key.zdr_stored_objects`, `KeyToolHold`, `CallOutcome`, `AttemptTrailEntry`, `ZDRStoredObjects` and `KeySpendLimitEvent` (`key.spend_limit_exceeded`).
- The types of the new spec, in `meadow.types`.
- `sandbox.code`, and `client.sandboxes.code(sandbox_id)`: `run`, `run_stream`, `list_contexts`, `delete_context` and `restart_context`, for a sandbox created with `capabilities=["code_interpreter"]`. `run_stream` yields the new `meadow.CodeRunEvent`, with `text`, `result` (a `CodeResult`) and `error` (a `CodeError`). Behind the `sandbox-code-interpreter` and `sandbox-code-extras` flags.
- `sandbox.desktop`, and `client.sandboxes.desktop(sandbox_id)`: `get_info` and `list_windows`; `desktop.accessibility` with `get_tree`, `find` and `run_action`; and `desktop.recordings` with `list`, `start`, `stop`, `delete`, `download` and `download_to`. Behind the `desktop-extras` and `desktop-recordings` flags.
- `sandbox.sidecars`, and `client.sandboxes.sidecars(sandbox_id)`: `list`, `start`, `get`, `terminate`, `exec`, `read_file` and `write_file`. `exec` refuses a command given as a string. Behind the `modal-sidecars` flag.
- `sandbox.mounts` with `add(path, snapshot_id=)` and `remove(path)` (`modal-runtime-mount` flag), `sandbox.logs.list(...)`, a page you can iterate across pages (`sandbox-logs` flag), and `sandbox.metrics.get(start=, end=)` (`sandbox-metrics` flag). Each is on `client.sandboxes` by id too.
- `fork(count=, name=, labels=, volumes=, resources=, wait=)` on the handle and on `client.sandboxes` copies a running sandbox and returns a sandbox handle for each fork. It sends an `Idempotency-Key`, and raises `SandboxFailedError` with `started_sandbox_ids` when a fork fails. `recover()` asks the provider to recover a sandbox and returns the handle. Behind the `sandbox-fork` and `sandbox-recover` flags.
- `attach_exec(exec_id, mode=)` returns a single-use ticket to attach to a command's terminal (`sandbox-pty` flag), and `exec_background` takes `tty`, `cols` and `rows`. `create_mcp_token()` returns an E2B sandbox's MCP gateway URL and token (`e2b-mcp-gateway` flag). `reload_volumes()` reloads mounted volumes (`volume-reload` flag). All are on the handle and on `client.sandboxes`.
- `ttl_seconds=` on `create_ssh_access`, behind the `sandbox-ssh-providers` flag. Left out, no body is sent, as before. `create_ssh_access` and `revoke_ssh_access` are on the sandbox handle too.
- `private_network_id`, `egress_secrets`, `sidecars`, `proxy_traffic_via_sidecar` and `snapshot_mounts` on `sandboxes.create`.
- `client.networks` with `create`, `list`, `get` and `delete`, for private networks (`sandbox-private-network` flag).
- `client.egress_secrets` and `client.mcp_secrets`, each with `list`, `set` and `delete`. A value is never returned, and stays out of errors and reprs. `mcp_secrets` is behind the `e2b-mcp-gateway` flag.
- `client.e2b_webhooks` with `list`, `create` and `delete`, for receivers of E2B's lifecycle webhooks. `create` returns the signing secret once; its repr hides it.
- `client.provider_templates` with `list`, `cleanup`, `list_tags`, `assign_tags` and `delete_tags` (`e2b-template-management` flag).
- `providers.get_account(provider, region=, start=, end=)` (`provider-account-facts` flag), `images.get_build_logs(image_id, provider, limit=)` (`image-build-logs` flag), `volumes.fork(volume_id, name=)` (`sandbox-volume-advanced` flag), and `provider_keys.set_zdr` and `delete_zdr` for a named key's zero data retention statement (`zero-data-retention` flag).
- Reprs hide an attach `ticket`, an MCP gateway's `url` (its `token` was already hidden), log and build log `message`s, the code sent to run, a code run's results and error text, and an accessibility node's `value` and the `value` an action sets.

## [0.2.0] - 2026-12-04

Made from the Meadow API spec at commit 530b30529136a925a8bd489a0a44d28ffaf57547.

### Breaking

- `sandboxes.create` raises `meadow.SandboxFailedError` when the sandbox it gets back is `failed`, with or without `wait=True`. In 0.1.0 it returned the failed sandbox. `wait_running` raises `SandboxFailedError` in place of a plain `MeadowError` when the sandbox becomes `failed`.
- `Invite` requires `email_status`, `email_sent_at` and `email_error`. An answer without them raises `InvalidResponseError`.
- An enum argument that the SDK checked before the request, such as `sandboxes.list(status=...)` or `usage.get(bucket=...)`, is now sent as written, and Meadow checks it. `provider_keys` still refuses a provider it does not list.
- `provider_keys.delete` and `delete_key` raise `ConflictError` (code `provider_key_in_use`) while a sandbox provider key still has sandboxes on it.

### Added

- Pause and resume: `sandboxes.pause(sandbox_id)` and `sandboxes.resume(sandbox_id)`, and `pause()` and `resume()` on the sandbox handle, for a sandbox created with `capabilities=["pause"]`.
- Snapshots: `sandboxes.snapshot(sandbox_id, memory=, end_sandbox=, name=, ttl_seconds=, wait=)` and `snapshot()` on the handle. `client.snapshots` has `list`, `get`, `delete` and `wait_ready(snapshot_id, timeout=600.0)`, which raises `MeadowError` when the snapshot is `failed`, `deleting`, `deleted` or `expired`.
- `sandboxes.create_batch(count=..., ...)` starts 1 to 20 copies in one call, such as several sandboxes from one snapshot, and returns a list of sandbox handles.
- Volumes: `client.volumes` with `create(name=)`, `list`, `get` and `delete`, and `volumes=[{"id", "path", "read_only"}]` on `create`, `create_batch` and `preview_route`. `volumes.delete` returns None when the volume is gone and the volume while it is `deleting`.
- The desktop: `sandboxes.get_desktop_screen(sandbox_id)` returns a PNG, `send_desktop_input(sandbox_id, type, ...)` sends a click, drag, scroll, text or key press, and `get_desktop_stream(sandbox_id, ttl_seconds=, view_only=)` returns a short-lived link to the live desktop (`kind`, `url`, `websocket_url`, `expires_at`, `view_only`). All three are on the handle too.
- `client.providers` with `list()` and `get(provider)`: each sandbox provider's configurations, capabilities, egress price and whether your project has a usable key for it.
- Agent sign-ins: `client.agent_credentials` with `list()`, `put(agent, credential, name=None)` and `delete(agent, name=None)`, and `agent=` and `agent_sign_in=` on `sandboxes.create`.
- `images.register(builds=[{"provider", "provider_image_ref"}])` registers an image you already have at a provider.
- `provider_keys.list_modal_environments(token_id=, token_secret=)` lists the environments a Modal token can see.
- `meadow.FeatureDisabledError`, a subclass of `PermissionDeniedError`, for a 403 with code `feature_disabled`. Its `feature` is the key of the feature that is off, such as `provider-blaxel`.
- `meadow.SandboxFailedError` with `sandbox_id`, `code` (the `failure_reason`), `request_id`, `attempts`, `spend_code` and, from `create_batch`, `started_sandbox_ids`: the copies that did start, which keep running until you delete them.
- `APIStatusError.details`, such as `excluded` for `no_eligible_provider`. `str(err)` ends with it when it is not empty.
- New arguments on `sandboxes.create` and `preview_route`: `snapshot_id`, `capabilities` (such as `["pause"]` or `["always_on"]`), `isolation`, `os`, `reservation` (for macOS), top-level `gpu`, and `provider=` with `ignore` and `options`. `image` may be left out for the provider's default image.
- `default_output_cap=` and `max_egress_gb=` on `keys.create`, `keys.update`, `projects.create` and `projects.update`, and `max_always_on_sandboxes=` on the project calls. On the updates, `None` removes `default_output_cap` and `max_egress_gb`.
- `features` and `account_id` on the key from `keys.get_current()` and on `me.get()`.
- New fields on a sandbox, each a property of the handle: `agent`, `agent_sign_in`, `paused_at`, `image`, `gpu`, `os`, `isolation`, `region`, `capabilities`, `snapshot_id`, `volumes`, `billing`, `timeout_seconds`, `idle_timeout_seconds`, `network_usage`, `always_on`, `status_reason` and `always_on_window`. `cost.egress_cost`, an attempt's `spend_code`, and network fields in `usage.get()` are there too.
- The sandbox provider slugs `e2b`, `blaxel`, `vercel`, `instabox`, `primeintellect` and `boat`, wherever a provider is named.
- `invites.resend(invite_id)` emails an open invite again. `Invite` has `email_status`, `email_sent_at` and `email_error`.
- `project_id=` on `provider_keys.set` and `set_key`, and `ProviderKey.project_id`: a provider key belongs to one project.
- `format_conversion` in a project's routing.
- `exec_stream(..., idle_timeout=)`: the longest the stream may send nothing before `meadow.ExecStreamTimeoutError`. Left out, it is 120 seconds, or `timeout_seconds` plus 30 when that is longer.
- `wait_exec(exec_id, timeout=300.0)` on `client.sandboxes` and the handle reads a background command until it ends and returns all of its output. `get_exec` and `kill_exec` are on the handle too.

### Changed

- An answer with an enum value this version does not list now parses, such as a new sandbox status or provider. The value equals its string and is sent back unchanged. `wait_running` and `snapshots.wait_ready` treat a status they do not know as not done yet and keep polling until `timeout`.
- A blocking `exec` with no `timeout_seconds` waits 630 seconds, over a shorter client `timeout`, since Meadow kills such a command after 600. It waited 90.
- The provider key calls act on the keys of the project in context: the API key's project, or the project a session token sends in `x-meadow-project`.
- A snapshot, a volume create and a batch create send an `Idempotency-Key`. A desktop input is not resent after a 5xx, a timeout or a lost connection.
- `repr()` hides an agent sign-in's `credential`, a Modal `token_id` and `token_secret`, and a live desktop link's `url` and `websocket_url`.
- Docstrings and the README say "provider" where they said "vendor".

### Fixed

- `exec_stream` had no read timeout, so a stream that went quiet could block forever.
- A failed sandbox's error text and fields redact the client's credential and every value the create sent, such as env values and a registry password, also when `wait_running` raises it later.

### Deprecated

- `project_ids=` on `provider_keys.set`, `set_key` and `update_key`, and `ProviderKey.project_ids`. Use `project_id`.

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
