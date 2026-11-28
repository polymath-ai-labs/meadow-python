# Changelog

All notable changes to this project are written here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Until 1.0.0 a minor version can break the API.

## [Unreleased]

## [0.1.0] - not released yet

### Added

- `Meadow` and `AsyncMeadow` clients for sandboxes, images, projects, keys, provider keys, usage, budgets and the audit log, generated from Meadow's OpenAPI spec with openapi-python-client 0.30.0.
- Retries that follow Meadow's rules, `Idempotency-Key` on creates, timeouts, cursor pagination, typed errors, streamed command output, and a `Sandbox` object that deletes itself at the end of a `with` block.
- Safety rules: https-only base URL, no redirects, no credential in a `repr` or `vars()`, no pickling of a client, sanitized error text and transport errors, ids checked before they go into a URL, bounded streams and answers (`max_response_bytes`, `max_download_bytes`), a total deadline per call, `download_file_to` for large files, and no network client in the generated code.
