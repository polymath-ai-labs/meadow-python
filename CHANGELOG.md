# Changelog

All notable changes to this project are written here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0 a minor version can break the API.

## [Unreleased]

## [0.4.7] - 2026-12-22

Made from the Meadow API spec at commit c3b23efa8256efbdd86995144e0160d041d6d4fb.

### Added

- Manage personal multi-harness agent profiles with `client.agent_profiles` (`create`, `list`, `get`, `update`, `delete`), and pass `profile=` to `machines.create`, `machines.create_batch` and `machines.preview_route`.
- Manage personal model provider API keys with `client.user_api_keys` (`list`, `put`, `delete`).
- Rename stored coding agent sign-ins in place with `client.agent_credentials.rename`.
- Delete project bus channels with `client.bus.delete_channel`.
- Filter `client.machines.list` with `active_only=True`, and filter `client.keys.list` with `project_id=`.

### Changed

- Removed remaining beta and preview wording from the README and `access_requests.create` docstring for GA.

## [0.4.6] - 2026-12-17

Made from the Meadow API spec at commit 0b15cadd83706fa7c3180b0ec4ccd5837bc94761.

### Added

- Send, list and acknowledge machine inbox messages. Use `client.bus` to create channels and exchange messages in a project.
- Attach sign-in pools, rotate or detach a sign-in, and verify stored credentials with the provider.
- Extend a machine lifetime by a number of seconds. Allow activity to extend it and choose when to receive the `machine.expiring` webhook.
- Updated generated types for custom provider pricing and GPU limits.

## [0.4.5] - 2026-12-16

Made from the Meadow API spec at commit 42e9fa537f893b3d22dc3365920e616249f235a1.

### Added

- Synced generated OpenAPI models for `DELETE /v1/byoc/pairings/{pairing_id}` (`cancelBYOCPairing`), `BYOCHardware`, `BYOCReview`, and updated BYOC pairing, node, polling, and machine routing schemas.

### Fixed

- Corrected `desktop_actions` docstrings and `README.md` examples to use `{"type": "text", "text": "..."}` instead of `"type": "type"`.
- Updated `get_desktop_screen` and `get_desktop_stream` docstrings (and `README.md`) to reflect multi-provider Linux and macOS desktop support rather than Daytona-only or Linux-only support.
- Clarified local BYOC placement in `machines.create`, `machines.create_batch`, `machines.preview_route`, and `README.md`: targeting an enrolled BYOC host or Mac requires both `isolation="host"` and `provider={"only": ["byoc"]}`, and one-shot BYOC nodes pass a startup `command` with no `workdir`.
- Narrowed the `shortened` provenance check in `scripts/update_spec.py` so API behavior descriptions like `may only be shortened.` pass while example truncation notes still fail.

## [0.4.4] - 2026-12-16

Made from the Meadow API spec at commit 07145d899978dd7007f93ea7cb5cd12ba9d0554e.

### Added

- `Machine.resumed_at` and `AsyncMachine.resumed_at` expose when a paused machine was last resumed (`resumed_at` on `Machine` in OpenAPI).
- Documented `host` isolation and separated 24-hour reserved macOS lease consent (`allow_reserved_lease` / `reservation`) from per-second hosted macOS providers and enrolled BYOC Macs in docstrings and `README.md`.
- Synced generated OpenAPI models for `POST /v1/projects/{project_id}/ci/oauth-nonces/consume` and preserved `CreateCIInstallationRequest` model generation and secret redaction.

## [0.4.3] - 2026-12-15

Made from the Meadow API spec at commit ec5e510f190d660ddbbfa12ed918f31eee8c3a29.

### Added

- Project budget notification channel updates: `client.budgets.update_project_notification_channel(project_id, expected_updated_at=..., notification_channel=...)` wraps `PATCH /v1/projects/{project_id}/budget/notification-channel` and returns `Budget`.
- `AlertEventPreference.unavailable_reason` alongside the `unavailable` `AlertDeliveryState` value to explain why an alert channel cannot deliver yet.
- Generated models and spec updates for `CreateCIInstallationRequest` (`github_user_token` and `github_oauth_code`, both redacted in `repr()`), updated `DesktopStream` multi-replica takeover and `view_only` behavior, and `MachineRouting` explicit-only provider guidance.

## [0.4.2] - 2026-12-15

Made from the Meadow API spec at commit dff5ba81ad4c361a1d92233921e4acbc6779bed4.

### Added

- `ProviderSlug` now lists all 53 active providers (26 machine providers), adding `lambda`, `beam`, and `modalmodelapis` across machine routing, images, skipped providers, and key `allowed_machine_providers`.
- Project alert preferences: `client.projects.get_alert_preferences(project_id)` and `client.projects.set_alert_preferences(project_id, revision=..., channels=..., overrides=...)` wrap `GET` and `PUT /v1/projects/{project_id}/alert-preferences` and return `ProjectAlertPreferences`.
- `machines.metrics` and `machine.metrics` now accept `cached_only` to read cached control-plane pressure and metrics state without calling the provider or running a guest script.
- Generated models and spec updates for `SubmitMachineAgentLoginCodeRequest` (with `code` redacted in `repr()`), `DesktopInputConflict` (`desktop_human_in_control` 409 responses), and updated desktop stream kinds (`meadow_proxy` and `novnc_page`).

### Fixed

- `scripts/update_spec.py` now parses OpenAPI 3.1 YAML with YAML 1.2 boolean rules so unquoted string enum values like `off` in `AlertDeliveryState` stay strings instead of becoming `false`.

## [0.4.1] - 2026-12-15

Made from the Meadow API spec at commit 5259129209f735b716d460394ee4a9de1bb0e44a.

### Added

- `ProviderSlug` now lists all 50 active providers (24 machine providers), adding `aws`, `gcp`, and `runpod` across machine routing, images, skipped providers, and key `allowed_machine_providers`.
- Passive machine status: `client.machines.status(machine_id)` and `machine.get_status()` call `GET /v1/machines/{machine_id}/status` and return `MachineStatusSnapshot` without touching idle activity or calling the provider.
- `MachineMetrics.resource_pressure` (`MachineResourcePressure`) for advisory memory and disk pressure readings.
- `keys.create` and `keys.update` now accept `tool_hold`, `spend_headers`, `zdr`, and (on create) `machine_scope` alongside `model_limit`, `machine_limit`, and `limit_action`.
- Generated models and spec updates for `Me.self_serve_eligible`, `SelfServeWorkspace`, `CIJob.size` (`gpu`, `macos`), `CIProviderPolicy.allow_reserved_lease`, and the documented `400 unsupported` batch response on `POST /v1/machines/{machine_id}/steer`.

## [0.4.0] - 2026-12-15

Made from the Meadow API spec at commit 414073c707520b24abf98fe0413afa35bf884f87.

### Added

- `ProviderSlug` now lists 47 providers, adding `boxd`, `byoc`, and `digitalocean`.
- New arguments on `machines.create`, `machines.create_batch`, and `machines.preview_route`: `model_access` (pass `{}` to inherit calling key bounds), `ttl_seconds`, `no_auto_stop`, `environment`, `no_env`, `auto_extend_on_prompt`, `queue_timeout_seconds`, `private_owner_only`, and `allow_reserved_lease`.
- `resources` now accepts a `size` preset, and `provider` routing accepts `all_enabled`. `MachineRouteCandidate` includes `gpu` (`MachineRouteGPU`) and `reserved_period_seconds` for GPU and macOS routing.
- New properties on `Machine` and `AsyncMachine`: `model_access_key_id`, `environment_id`, `no_env`, `auto_extend_on_prompt`, `private_owner_only`, `owner_user_id`, `queue_expires_at`, `queue_reason`, and `poll_after_seconds`.
- `MachineStatus.QUEUED` and failure reasons `queue_timeout` and `queue_admission_refused` for the opt-in capacity queue. `wait_running` keeps polling while a machine is `queued`.
- Generated models in `meadow.types` for machine connections, machine environments, agent conversations and steer/interrupt calls, private agent logins, CI installations/jobs/caches, and BYOC nodes and pairings.
- `repr()` hides credentials and bearer tokens on the new generated models (`MachineConnectionNativeSSH.username` and `private_key`, `MachineConnectionRelay` grants and `websocket_url`, `MachineAgentLogin.channel_ticket` and `device_user_code`, `BYOCPairingCreated` and `BYOCPairingPollRequest` codes and signatures, and `BYOCClaim` and `BYOCAgentStartAckRequest` nonces).

### Not wrapped yet

- Machine connections, machine environments, agent conversations/steer/interrupt/events, private agent logins, CI installations/jobs/caches, BYOC pairings/nodes/agent routes, and dashboard-only machine routes, in addition to the operations already listed in `tests/test_coverage.py`.

## [0.3.0] - 2026-12-14

Made from the Meadow API spec at commit 445ad5ad5510d81c4804839d185c441df3742f7f.

### Breaking

- Sandboxes are now machines, as in the API (`/v1/machines`, ids `mch_...`). `client.sandboxes` is `client.machines`, `Sandbox` and `AsyncSandbox` are `Machine` and `AsyncMachine`, and `SandboxFailedError` is `MachineFailedError` with `machine_id` and `started_machine_ids`. The old names are gone, with no alias.
- The types follow: `MachineCreate`, `MachineStatus`, `MachineProvider` and the rest. A machine's `provider_sandbox_id` is `provider_machine_id`. A key's `allowed_sandbox_providers` and `max_sandboxes` are `allowed_machine_providers` and `max_machines`, and `snapshot(end_sandbox=)` is `end_machine=`.
- A `Machine` answer must have `object: "machine"`. One without it raises `InvalidResponseError`.
- `machines.update` sends only the arguments you pass. `network` is now optional; `network=None` still opens the network.
- `Me` requires `setup_needed`. An answer without it raises `InvalidResponseError`.

### Added

- `agents=[{"agent": ..., "sign_in": ...}]` on `machines.create`, `create_batch` and `preview_route` signs in up to three coding agents side by side. `antigravity` is a new agent. `machines.attach_agent_sign_in(machine_id, agent=, sign_in=, replace=)` adds one to a running machine.
- `machines.fork`, `recover`, `logs`, `metrics`, `reload_volumes`, `publish_port`, `unpublish_port`, `revoke_ssh_access`, `run_code` and `desktop_actions` (up to 20 desktop inputs in one call). Each is on the `Machine` handle too.
- File calls on machines: `delete_file`, `list_files`, `stat_file`, `move_file`, `copy_file`, `make_directory`, `chmod_file`, `set_file_permissions`, `create_symlink`, `search_file_contents`, `search_files`, `find_in_files`, `replace_in_files`, `write_files`, `read_files`, `sign_file_link` and `revoke_file_links`.
- `machines.update` takes `resources`, `timeout_seconds`, `idle_timeout_seconds` (`None` sends `null` to turn the idle timeout off), `labels` and `extra_body`.
- `client.networks` (`create`, `list`, `get`, `delete`) and `private_network_id=` on `machines.create`.
- `client.egress_secrets` (`list`, `set`, `delete`) and `egress_secrets=` on `machines.create`.
- `client.machine_secrets` (`list`, `set`, `delete`, `attach`), `machines.attach_machine_secret` (and `attach_machine_secret` on the `Machine` handle), `machine_secrets=` on `machines.create`, `create_batch` and `preview_route`, and the `machine_secrets` property on `Machine`.
- `model_limit` and `machine_limit` on `keys.create` and `keys.update`: separate dollar caps on model calls and on machines, on top of `limit`.
- `KeyScope.MACHINE_SECRETS` (`"machine_secrets"`).
- The spec lists 44 providers in `ProviderSlug`.
- New handle properties: `agents`, `paused_delete_at`, `provider_secrets`, `bucket_mounts`, `workload_identity`, `sidecars`, `mcp_servers` and `persistent_storage`.
- `repr()` hides a signed file link's `url`, `ticket` and `header`, an egress secret's `value`, file contents read or written in bulk, code results, log lines and desktop screenshots.

### Changed

- `run_code`, `desktop_actions`, `move_file`, `replace_in_files`, `networks.create` and `attach_machine_secret` (`client.machine_secrets.attach`) are not sent again after a 5xx, a timeout or a lost connection. `fork` sends an `Idempotency-Key`, so it is.

### Fixed

- `repr()` and `str()` of `DesktopStream` now hide `ticket`, alongside `url` and `websocket_url`. `MachineSecretPut.value`, `MCPSecretPut.value`, `ExecAttach.ticket` and `ExecAttach.websocket_url`, `RegistryAuth.aws_secret_access_key` and `gcp_service_account_json`, and `NamedProviderKeyWriteCredentials` are also hidden from `repr()`.
- Corrected the `keys.create` and `keys.update` docstrings for `machine_limit` and `limit_action` (`limit_action` acts on both `limit` and `machine_limit`, never `model_limit`).

### Not wrapped yet

- Sidecars, code contexts, desktop recordings, accessibility and window calls, snapshot mounts, exec attach and ports, file watch, MCP tokens and secrets, provider templates, image build logs, volume forks, provider account facts, ZDR attestations, E2B webhooks and playground keys. `tests/test_coverage.py` lists each one.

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
