# Meadow Python SDK

The Python SDK for [Meadow](https://docs.usemeadow.ai)'s own API: sandboxes, images, projects, keys, provider keys, usage, budgets and the audit log. It is generated from Meadow's OpenAPI spec, with a thin hand-written layer for retries, typed errors, pagination, streamed command output and a sandbox object.

Status: preview, version 0.1.0. It is not on PyPI yet.

For model calls, keep the official OpenAI or Anthropic SDK and point it at Meadow:

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.usemeadow.ai/v1", api_key="mdw_...")
```

## Install

The package is not published. Install it from a copy of this repository:

```bash
git clone https://github.com/polymath-ai-labs/meadow-python.git
pip install ./meadow-python
```

It needs Python 3.11 or newer. Once it is on PyPI the install will be `pip install meadow-python`. The import name is `meadow`.

## Set your key

```bash
export MEADOW_API_KEY="mdw_..."
```

The client reads `MEADOW_API_KEY`, and refuses to start without a key. It calls `https://api.usemeadow.ai` unless `MEADOW_BASE_URL` is set. You can pass both in code instead: `Meadow(api_key=..., base_url=...)`.

Your account needs a stored key for a sandbox vendor (`daytona` or `modal`). The Quickstart in the Meadow docs shows how to store one.

## Quickstart

Create a sandbox, run a command, copy a file in and out, stream output, and delete the sandbox:

```python
from meadow import Meadow

with Meadow() as client:
    with client.sandboxes.create(
        image="python:3.12-slim",
        name="my-first-sandbox",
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
                print(event.text, end="")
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

Leaving the inner `with` block deletes the sandbox, also when the code inside raises. `timeout_seconds` ends it after ten minutes if your program dies first.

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

- Retries. A call is sent at most 3 times. A 429 is retried after the `retry-after` the server sent, or with exponential backoff and jitter. A 5xx, a timeout or a lost connection is retried only for calls that are safe to repeat. These are sent once: creating a project or an image, a project update that rotates the webhook secret, minting or rotating a key, running a command and writing stdin. A 503 with `error.code` `server_restarting` or `database_unavailable` and `x-should-retry: true` is retried for every call. Change the count with `Meadow(max_retries=...)`.
- Idempotency. Creating a sandbox, an image, a project or a key, and starting a background command, send an `Idempotency-Key`. Every retry sends the same one, so a retry cannot start a second sandbox. Pass `idempotency_key=` to choose it.
- Timeouts. A call times out after 60 seconds by default (`Meadow(timeout=...)`, or `timeout=` on a call). The limit covers the whole call: every attempt, the waits between retries, and reading every answer, so a slow trickle of bytes also ends it. A command waits for its `timeout_seconds` plus 30 seconds, and a create with `wait=True` for its `wait_timeout_seconds` plus 30. A stream has no read timeout.
- Size limits. A JSON answer larger than 32 MiB after decompression raises `meadow.ResponseTooLargeError` (`Meadow(max_response_bytes=...)`). `download_file` holds the file in memory up to 2 GiB (`max_download_bytes=`). `download_file_to(sandbox_id, path, file)` writes to a binary file object chunk by chunk, under the same 2 GiB limit; a short write is retried, and a writer that takes nothing or returns no count fails the download.
- Pagination. `list()` returns the first page. Iterating over it yields every item and fetches the next pages as needed. The page has `data`, `has_more` and `next_cursor`.

```python
for sandbox in client.sandboxes.list(status="running"):
    print(sandbox.id, sandbox.created_at)
```

## Keeping your key safe

- The base URL must be `https`. `http` is accepted for a loopback host (`localhost`, `127.0.0.1`, `::1`), or anywhere with `Meadow(allow_insecure_http=True)` for local development. A base URL with a user name, a password, a query or a fragment is refused. A custom HTTPS base URL receives your key: set it only to a host you trust.
- Redirects are never followed, so a `307` or `308` cannot send your key or a request body to another host. A redirect is raised as `meadow.APIStatusError`.
- `repr()` of the client and of the models hides the API key, a new key's `secret`, a project's `webhook_secret`, an SSH `private_key` and `username`, a port's `url` and `headers`, a registry `password`, stored `credentials`, environment maps, and command `stdout` and `stderr`. A streamed output event shows only its length. The values are still on the objects: do not log them yourself.
- An error's message holds at most 500 characters of the server's message, and `type`, `code`, `param` and `request_id` at most 128. Each is dropped unless it is a string, has your key, every string of 8 or more characters the request sent (body fields such as provider credentials and registry passwords, header and query values) and common credential shapes replaced by `[redacted]`, and has control characters escaped. A secret the request did not send is caught only when it has one of those shapes. A redirect error names only the scheme, host and port of its `location`, sanitized the same way; a location that does not parse is called unreadable. `err.body`, `err.response` and `err.headers` hold the raw response.
- A local file that cannot be read for an upload or written for a download gives a fixed message with the cause on `err.raw_error`. A failure to close a response never replaces the error being raised.
- A connection or timeout error names only the kind of transport error. The transport's own exception is not chained, so a traceback does not print it: read it from `err.transport_error`.
- A rejected base URL is not repeated in the error, and `repr()` of a client shows only the scheme, host and port of its base URL. Errors never repeat an id you passed.
- An answer that does not match the API schema raises `meadow.InvalidResponseError`, which quotes nothing; the parser's exception is `err.raw_error`.
- The client keeps the key out of `vars()`, and pickling a client raises `TypeError`.
- Ids are checked before they go into a URL path: 1 to 256 of `A-Z a-z 0-9 . _ : -`, and never `.` or `..`. A port must be 1 to 65535, and a provider one of the spec's slugs.
- A streamed command ends with `meadow.ExecStreamError` when a line is over 1 MiB or an event over 4 MiB, or when the `exit` event has no integer `exit_code` from 0 to 255. Unknown event types are skipped. Closing the iterator before the `exit` event closes the response.
- `meadow._generated` holds the generated models only. Its network client is removed, so every request goes through `Meadow` and these rules.

## Errors

Errors are the OpenAI SDK's classes, filled from Meadow's error body:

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

Each status error has `status_code`, `type`, `code`, `param`, `message`, `request_id`, `attempts` and `headers`. Branch on `status_code` and `code`. Quote `request_id` when you report a problem.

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
| `client.sandboxes` | `create`, `get`, `list`, `update_network`, `delete`, `exec`, `exec_background`, `exec_stream`, `get_exec`, `kill_exec`, `write_stdin`, `upload_file`, `download_file`, `download_file_to`, `get_port`, `create_ssh_access` |
| `client.images` | `create`, `list`, `get`, `delete`, `upload_build_context` |
| `client.projects` | `create`, `list`, `get`, `update`, `delete` |
| `client.keys` | `create`, `list`, `get`, `current`, `update`, `revoke`, `rotate` |
| `client.provider_keys` | `list`, `put`, `delete` |
| `client.usage` | `get`, `list_requests` |
| `client.budgets` | `get`, `put`, `delete`, for the account or with `project_id=` for a project |
| `client.audit_logs` | `list` |

Replies are the generated models in `meadow.types`, attrs classes with `to_dict()`. A sandbox is a `meadow.Sandbox`, which reads its fields through to that model and adds `exec`, `exec_stream`, `upload_file`, `download_file`, `download_file_to`, `refresh`, `wait_running` and `delete`.

The examples in [`examples/`](examples) run against a live Meadow.

## Development

```bash
scripts/test        # lint, type check, unit tests
scripts/generate    # regenerate src/meadow/_generated from openapi.yaml
```

`openapi.yaml` is the part of Meadow's spec this SDK covers. Do not edit it or `src/meadow/_generated` by hand. `src/meadow/_sync_api.py` is made from `_async_api.py` by `scripts/make_sync.py`.

`scripts/test` never calls a live Meadow. The contract test runs the Quickstart above against a live Meadow, creates one sandbox and deletes it. It needs an explicit opt-in:

```bash
MEADOW_API_KEY=mdw_... MEADOW_CONTRACT_TEST=1 scripts/contract
```

## Licence

Apache-2.0. See [`LICENSE`](LICENSE).
