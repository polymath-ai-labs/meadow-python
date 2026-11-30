# Changelog

All notable changes to this project are written here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0 a minor version can break the API.

## [0.1.0] - YYYY-MM-DD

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
