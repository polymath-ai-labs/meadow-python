# Meadow Python SDK

The Python SDK for [Meadow](https://docs.usemeadow.ai)'s own API: sandboxes, images, projects, keys, provider keys, usage, budgets, the audit log, and the people and invites of an account. It is generated from Meadow's OpenAPI spec, with a thin hand-written layer for retries, typed errors, pagination, streamed command output and a sandbox object.

Version 0.1.0, a preview. Full docs: https://docs.usemeadow.ai.

For model calls, keep the official OpenAI or Anthropic SDK and point it at Meadow:

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.usemeadow.ai/v1", api_key="mdw_...")
```

## Install

```bash
pip install meadow-python
```

The import name is `meadow`. Until the first release is out on PyPI, install from GitHub: `pip install "meadow-python @ git+https://github.com/polymath-ai-labs/meadow-python.git"`.

## Supported Python versions

Python 3.11, 3.12, 3.13, 3.14 and 3.15. CI runs the tests on each one. A Python version is supported until its end of life; dropping one is a minor release.

## Configuration

```bash
export MEADOW_API_KEY="mdw_..."
```

The client reads `MEADOW_API_KEY`, and refuses to start without a key or a session token (see [Signed-in people](#signed-in-people)). It calls `https://api.usemeadow.ai` unless `MEADOW_BASE_URL` is set. You can pass both in code instead: `Meadow(api_key=..., base_url=...)`.

| Option | Default | What it does |
| --- | --- | --- |
| `api_key` | `MEADOW_API_KEY` | Your Meadow key. Required unless you pass `session_token`. |
| `session_token` | none | A signed-in person's session token, in place of `api_key`. Passing both is an error. |
| `base_url` | `MEADOW_BASE_URL`, then `https://api.usemeadow.ai` | Where calls go. Must be `https` except for a loopback host. |
| `timeout` | `60.0` | Seconds for a whole call. `None` for no limit. |
| `max_retries` | `2` | Retries after the first try. |
| `default_headers` | none | Headers sent on every call. They cannot set `Authorization`. |
| `http_client` | a new `httpx2` client | Your own `httpx2.Client` (`httpx2.AsyncClient` for `AsyncMeadow`). The SDK does not close it. |
| `allow_insecure_http` | `False` | Accept an `http` base URL that is not loopback, for local development. |
| `max_response_bytes` | 32 MiB | The largest JSON answer read. |
| `max_download_bytes` | 2 GiB | The largest file `download_file` and `download_file_to` read. |

Your account needs a stored key for a sandbox vendor (`daytona` or `modal`). The Quickstart in the Meadow docs shows how to store one.

## Quickstart

Create a sandbox, run a command, copy a file in and out, stream output, and delete the sandbox:

```python
from meadow import Meadow

with Meadow() as client:
    with client.sandboxes.create(
        image="python:3.12-slim",
        name="my-first-sandbox",
        resources={"cpu": 1, "memory_mb": 1024},
        timeout_seconds=600,
        wait=True,
    ) as sandbox:
        sandbox.wait_running()
        print("sandbox", sandbox.id, "is running on", sandbox.provider)

        result = sandbox.exec("python --version && echo hello from the sandbox")
        print("exit code", result.exit_code)
        print(result.stdout, end="")

        sandbox.upload_file("/tmp/hello.txt", "hello from your machine\n")
        print(sandbox.download_file("/tmp/hello.txt").decode(), end="")

        for event in sandbox.exec_stream("for i in 1 2 3; do echo line $i; sleep 1; done"):
            if event.event == "stdout":
                print(event.data, end="")
            elif event.event == "exit":
                print("stream exit code", event.exit_code)
```

```text
sandbox sbx_... is running on modal
exit code 0
Python 3.12.15
hello from the sandbox
hello from your machine
line 1
line 2
line 3
stream exit code 0
```

Leaving the inner `with` block deletes the sandbox, also when the code inside raises. `timeout_seconds` ends it after ten minutes if your program dies first. `resources` asks for the smallest size, 1 CPU and 1024 MB; the API's default is 2 CPU and 4096 MB.

A streamed command yields `meadow.ExecEvent` objects with the API's field names: `event` (`stdout`, `stderr` or `exit`), `data` (the output text of a `stdout` or `stderr` event), and `exit_code` and `timed_out` on the `exit` event.

## Async

`AsyncMeadow` has the same groups and methods as coroutines:

```python
import asyncio

from meadow import AsyncMeadow


async def main() -> None:
    async with AsyncMeadow() as client:
        async with await client.sandboxes.create(image="python:3.12-slim", wait=True) as sandbox:
            result = await sandbox.exec(["python", "-c", "print(6 * 7)"])
            print(result.stdout, end="")


asyncio.run(main())
```

## What the client does for you

- Retries. A call is sent at most 3 times. A 429 is retried after the `retry-after` the server sent, or with exponential backoff and jitter. A 5xx, a timeout or a lost connection is retried only for calls that are safe to repeat. These are sent once: creating a project or an image, a project update that rotates the webhook secret, minting or rotating a key, running a command, writing stdin, creating or accepting an invite, and an access request. A 503 with `error.code` `server_restarting` or `database_unavailable` and `x-should-retry: true` is retried for every call. Change the count with `Meadow(max_retries=...)`, or `max_retries=` on one call.
- Per-call options. Every method takes `max_retries=` and `extra_headers=`, and every method except `exec_stream` takes `timeout=`. `extra_headers` replace `default_headers` and the SDK's own headers of the same name, except `Authorization`, which neither may set: the call raises `meadow.MeadowError` before any request. An `Idempotency-Key` in `extra_headers` is used as your key, and `idempotency_key=` wins over it.
- Idempotency. Creating a sandbox, an image, a project or a key, rotating a key, and starting a background command, send an `Idempotency-Key`. Every retry sends the same one, so a retry cannot start a second sandbox. Pass `idempotency_key=` to choose it. With a session token the client sends none of its own (see [Signed-in people](#signed-in-people)).
- Timeouts. A call times out after 60 seconds by default (`Meadow(timeout=...)`, or `timeout=` on a call). `wait_running` waits 300 seconds and polls every second unless you pass `timeout=` and `interval=`. The limit covers the whole call: every attempt, the waits between retries, and reading every answer, so a slow trickle of bytes also ends it. A command waits for its `timeout_seconds` plus 30 seconds, and a create with `wait=True` for its `wait_timeout_seconds` plus 30. A stream has no read timeout.
- Size limits. A JSON answer larger than 32 MiB after decompression raises `meadow.ResponseTooLargeError` (`Meadow(max_response_bytes=...)`). `download_file` holds the file in memory up to 2 GiB (`max_download_bytes=`). `download_file_to(sandbox_id, path, file)` writes to a binary file object chunk by chunk, under the same 2 GiB limit; a short write is retried, and a writer that takes nothing or returns no count fails the download.
- Pagination. `list()` returns the first page. Iterating over it yields every item and fetches the next pages as needed. The page has `data`, `has_more` and `next_cursor`.
- Request ids. Every model a call returns, every page and every sandbox handle has `_request_id`, the `x-request-id` of the answer it was read from. Quote it when you report a problem with a call that succeeded. An error has it as `err.request_id`.
- Types. Each method returns the generated model for its answer, such as `meadow.types.Key`, and each list returns a page of them. The package ships `py.typed`, so mypy and editors check field names and types.
- Empty values. An empty list is sent as written where the API reads it differently from a missing field: `provider_keys.put(..., project_ids=[])` limits the key to no project, while leaving `project_ids` out allows every project, and `images.create(..., build_on=[])` builds on no provider now. `0` is always sent as `0`. In `keys.update` and `projects.update` only the fields you pass are sent, and `None` sends null, which removes that limit.

```python
for sandbox in client.sandboxes.list(status="running"):
    print(sandbox.id, sandbox.created_at)
```

## Keeping your key safe

- The base URL must be `https`. `http` is accepted for a loopback host (`localhost`, `127.0.0.1`, `::1`), or anywhere with `Meadow(allow_insecure_http=True)` for local development. A base URL with a user name, a password, a query or a fragment is refused. A custom HTTPS base URL receives your key: set it only to a host you trust.
- Redirects are never followed, so a `307` or `308` cannot send your key or a request body to another host. A redirect is raised as `meadow.APIStatusError`.
- `repr()` of the client and of the models hides the API key or session token, a new key's `secret`, a project's `webhook_secret`, an SSH `private_key` and `username`, a port's `url` and `headers`, a registry `password`, stored `credentials`, environment maps, and command `stdout` and `stderr`. A streamed output event shows only its length. The values are still on the objects: do not log them yourself.
- An error's message holds at most 500 characters of the server's message, and `type`, `code`, `param` and `request_id` at most 128. Each is dropped unless it is a string, has your key, every string of 8 or more characters the request sent (body fields such as provider credentials and registry passwords, header and query values) and common credential shapes replaced by `[redacted]`, and has control characters escaped. A secret the request did not send is caught only when it has one of those shapes. A redirect error names only the scheme, host and port of its `location`, sanitized the same way; a location that does not parse is called unreadable. `err.body`, `err.response` and `err.headers` hold the raw response.
- A local file that cannot be read for an upload or written for a download gives a fixed message with the cause on `err.raw_error`. A failure to close a response never replaces the error being raised.
- A connection or timeout error names only the kind of transport error. The transport's own exception is not chained, so a traceback does not print it: read it from `err.transport_error`.
- A rejected base URL is not repeated in the error, and `repr()` of a client shows only the scheme, host and port of its base URL. Errors never repeat an id you passed.
- An answer that does not match the API schema raises `meadow.InvalidResponseError`, which quotes nothing; the parser's exception is `err.raw_error`.
- The client keeps the key or session token out of `vars()`, and pickling a client raises `TypeError`. Error text redacts the session token as it does the key.
- Ids are checked before they go into a URL path: 1 to 256 of `A-Z a-z 0-9 . _ : -`, and never `.` or `..`. A port must be 1 to 65535, and a provider one of the spec's slugs.
- A streamed command ends with `meadow.ExecStreamError` when a line is over 1 MiB or an event over 4 MiB, or when the `exit` event has no integer `exit_code` from 0 to 255. Unknown event types are skipped. Closing the iterator before the `exit` event closes the response.
- `meadow._generated` holds the generated models only. Its network client is removed, so every request goes through `Meadow` and these rules.

## Errors

Errors are Meadow's own classes. Their names and status mappings follow the OpenAI SDK's, and they are filled from Meadow's error body:

| Status | Class |
| --- | --- |
| 400 | `meadow.BadRequestError` |
| 401 | `meadow.AuthenticationError` |
| 403 | `meadow.PermissionDeniedError` |
| 404 | `meadow.NotFoundError` |
| 409 | `meadow.ConflictError` |
| 422 | `meadow.UnprocessableEntityError` |
| 429 | `meadow.RateLimitError` |
| 5xx | `meadow.InternalServerError` |
| Other, such as 402 | `meadow.APIStatusError` |
| No response | `meadow.APIConnectionError`, `meadow.APITimeoutError` |

Each status error has `status_code`, `type`, `code`, `param`, `message`, `request_id`, `attempts` and `headers`. Branch on `status_code` and `code`. Quote `request_id` when you report a problem. `err.message` is the server's message alone. `str(err)` is the status, the error code, the message and the request id, the same text the Node and Go SDKs give:

```text
404 sandbox_not_found: no such sandbox (request_id: req_123)
```

With no error code the text is `409: sandbox is not running (request_id: req_9)`, with no request id the parenthesis is left out, and with no message it reads `(no message)`.

```python
import meadow

try:
    sandbox.exec("true")
except meadow.ConflictError as err:
    print(err.code, err.message, err.request_id)
```

A streamed command that ends with an `error` event, or without an `exit` event, raises `meadow.ExecStreamError`.

## The rest of the API

| Group | Methods |
| --- | --- |
| `client.sandboxes` | `create`, `route`, `get`, `list`, `update`, `delete`, `wait_running`, `exec`, `exec_background`, `exec_stream`, `get_exec`, `kill_exec`, `write_stdin`, `upload_file`, `download_file`, `download_file_to`, `get_port`, `create_ssh_access` |
| `client.images` | `create`, `list`, `get`, `delete`, `create_build_context` |
| `client.projects` | `create`, `list`, `get`, `update`, `delete`, `list_members`, `add_member`, `remove_member` |
| `client.keys` | `create`, `list`, `get`, `get_current`, `update`, `revoke`, `rotate` |
| `client.provider_keys` | `list`, `put`, `delete`, `verify` |
| `client.usage` | `get`, `list_requests`, `get_pricing`, `get_retention` |
| `client.budgets` | `get`, `put`, `delete` for the account; `get_project`, `put_project`, `delete_project` for a project |
| `client.audit_logs` | `list` |
| `client.members` | `list`, `update`, `remove` (session token only) |
| `client.invites` | `list`, `create`, `revoke`, `accept` (session token only); `get_link` (no credential) |
| `client.me` | `get`, `get_preferences`, `put_preferences` (session token only) |
| `client.access_requests` | `create` (no credential) |

`sandboxes.update(sandbox_id, network=...)` replaces the network rules of a running sandbox; `network=None` opens the network. `sandboxes.route(...)` takes the fields of `create` and shows where that create would go, without creating anything. `provider_keys.verify(provider)` checks the stored credential with the vendor again.

Replies are the generated models in `meadow.types`, attrs classes with `to_dict()`. A sandbox is a `meadow.Sandbox`, which has a typed property for each field of that model and adds `exec`, `exec_background`, `exec_stream`, `upload_file`, `download_file`, `download_file_to`, `refresh`, `wait_running` and `delete`.

The method names are the same in the Python, Node and Go SDKs, in each language's casing: `client.sandboxes.create_ssh_access` here is `client.sandboxes.createSshAccess` in Node and `client.Sandboxes.CreateSSHAccess` in Go. Every operation in the spec has a method; a unit test checks it.

### Signed-in people

The `members` and `me` calls, and every `invites` call except `get_link`, act for a signed-in person, not a key. Pass that person's session token instead of a key; an API key gets 403 `scope_missing` on them:

```python
from meadow import Meadow

with Meadow(session_token=session_token) as client:
    me = client.me.get()
    for member in client.members.list():
        print(member.email, member.role)
```

The token goes in the same `Authorization: Bearer` header as a key. A Meadow server accepts session tokens only when its sign-in is set up; otherwise it refuses them as an unknown key. A session can also call the key routes its role allows, but not sandbox creates or work inside a sandbox, which need a key. Send `x-meadow-account` or `x-meadow-project` with `extra_headers=` or `default_headers=` when a call needs them. The API refuses an `Idempotency-Key` on a session (400 `header_invalid`), so with a session token the client sends none of its own: a create is then sent once after a 5xx, a timeout or a lost connection. An `idempotency_key=` you pass is still sent.

`usage.get_pricing()`, `invites.get_link(token)` and `access_requests.create(...)` need no credential, and the client sends none on them. The client still needs a key or a session token to start.

The examples in [`examples/`](examples) run against a live Meadow.

## Versioning

The package follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Before 1.0.0 a minor release can break the API; a patch release never does. Every release is in [`CHANGELOG.md`](CHANGELOG.md). The version number of the SDK is separate from the version of Meadow's API.

## Development

```bash
make test          # lint, type check, unit tests
make generate      # regenerate the generated code from openapi.yaml
```

`make generate` on a clean checkout changes nothing; CI checks that. How to take a new version of Meadow's spec is in [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Security

Report a security problem as [`SECURITY.md`](SECURITY.md) says, not in a public issue.

## Licence

Apache-2.0. See [`LICENSE`](LICENSE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
