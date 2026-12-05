# Meadow Python SDK

The official Python SDK for [Meadow](https://docs.usemeadow.ai)'s own API: sandboxes and their files and ports, snapshots, volumes, images, projects, keys, provider keys, agent sign-ins, the models your key can reach, usage, budgets, the audit log, and the people of an account. It has a sync client, `Meadow`, and an async one, `AsyncMeadow`. Every method returns a typed model, and the client retries, times out and pages for you.

Version 0.2.0, a preview. What changed in each release is in [`CHANGELOG.md`](CHANGELOG.md).

For model calls, keep the official OpenAI, Anthropic or Google SDK and point it at Meadow (see [Models](#models)):

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.usemeadow.ai/v1", api_key="mdw_...")
```

## Documentation

The API reference and guides are at [docs.usemeadow.ai](https://docs.usemeadow.ai). Every class and method in this package has a docstring with its arguments, what it returns and what it raises: `help(meadow.Meadow)`.

## Installation

```bash
pip install meadow-python
```

That installs the latest release. To pin this one:

```bash
pip install meadow-python==0.2.0
```

The distribution is [`meadow-python` on PyPI](https://pypi.org/project/meadow-python/), and the import name is `meadow`. It needs Python 3.11 or later.

To use changes on `main` that are not released yet, install from GitHub:

```bash
pip install "meadow-python @ git+https://github.com/polymath-ai-labs/meadow-python@main"
```

## Usage

```python
from meadow import Meadow

client = Meadow()  # reads MEADOW_API_KEY

with client.sandboxes.create(image="python:3.12-slim", wait=True) as sandbox:
    result = sandbox.exec("echo hello from the sandbox")
    print(result.exit_code, result.stdout)
```

Leaving the `with` block deletes the sandbox, also when the code inside raises. Leave `image` out to get the provider's default image (`daytonaio/sandbox:0.11.0` on Daytona, `python:3.12-slim` on Modal). Your project needs a stored key for a sandbox provider, such as `daytona` or `modal`; the Quickstart in the [Meadow docs](https://docs.usemeadow.ai) shows how to store one, or call `client.provider_keys.set(...)`.

## Authentication

The client reads your key from `MEADOW_API_KEY`. Pass it in code instead with `api_key=`:

```python
import os

from meadow import Meadow

client = Meadow(api_key=os.environ["MEADOW_API_KEY"])
print(client.keys.get_current().id)
```

The client refuses to start without a key or a session token. It sends the credential as `Authorization: Bearer <key>`, and no option can replace that header.

### Signed-in people

The `members` and `me` calls, and every `invites` call except `get_link`, act for a signed-in person, not a key. Pass that person's session token in place of a key; an API key gets 403 `scope_missing` on them:

```python
import os

from meadow import Meadow

with Meadow(session_token=os.environ["MEADOW_SESSION_TOKEN"]) as client:
    me = client.me.get()
    for member in client.members.list():
        print(member.email, member.role)
```

Passing both `api_key` and `session_token` is an error. A Meadow server accepts session tokens only when its sign-in is set up; otherwise it refuses them as an unknown key. A session can also call the key routes its role allows, but not sandbox creates or work inside a sandbox, which need a key. Send `x-meadow-account` or `x-meadow-project` with `extra_headers=` or `default_headers=` when a call needs them. The API refuses an `Idempotency-Key` on a session (400 `header_invalid`), so with a session token the client sends none of its own (see [Idempotency](#idempotency)).

`usage.get_pricing()`, `invites.get_link(token)` and `access_requests.create(...)` need no credential, and the client sends none on them. The client still needs a key or a session token to start.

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

        sandbox.files.write("/tmp/hello.txt", "hello from your machine\n")
        print(sandbox.files.read_text("/tmp/hello.txt"), end="")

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

## Async

`AsyncMeadow` has the same groups and methods, which you `await`:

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

## Errors

Errors are Meadow's own classes, all under `meadow.MeadowError`. Their names and the status each maps to follow the OpenAI SDK:

| Status | Class |
| --- | --- |
| 400 | `meadow.BadRequestError` |
| 401 | `meadow.AuthenticationError` |
| 403 | `meadow.PermissionDeniedError`, and its subclass `meadow.FeatureDisabledError` for code `feature_disabled` |
| 404 | `meadow.NotFoundError` |
| 409 | `meadow.ConflictError` |
| 422 | `meadow.UnprocessableEntityError` |
| 429 | `meadow.RateLimitError` |
| 5xx | `meadow.InternalServerError` |
| Other, such as 402 | `meadow.APIStatusError` |
| No answer | `meadow.APIConnectionError`, and `meadow.APITimeoutError` for a timeout |

```python
import meadow

client = meadow.Meadow()
try:
    client.sandboxes.get("sbx_0000000000000000000000ff")
except meadow.NotFoundError as err:
    print(err.status_code, err.code, err.request_id)
except meadow.APIStatusError as err:
    print("Meadow answered", err.status_code, err.message)
except meadow.APIConnectionError:
    print("no answer from Meadow")
```

Each status error has `status_code`, `type`, `code`, `param`, `message`, `hint`, `docs_url`, `request_id`, `attempts`, `details` and `headers`. Branch on `status_code` and `code`, and quote `request_id` when you report a problem. `err.message` is the server's message alone. `err.details` is a dict with more about some errors, such as `excluded` for `no_eligible_provider`: each provider the route left out and why. `err.hint` says what to do about the error and `err.docs_url` links to its docs page; both are None when the answer has none, and `docs_url` is kept only when it is a plain `https` link. `str(err)` is the status, the error code, the message and the request id, then the hint, the docs link and the details when the answer has them:

```text
404 sandbox_not_found: no such sandbox (request_id: req_123)
409 sandbox_paused: sandbox is paused (request_id: req_7) hint: resume it first docs: https://docs.usemeadow.ai/...
400 no_eligible_provider: no provider in the route can serve this request: daytona (...) (request_id: req_456) details: {"excluded":[{"provider":"daytona","reason":"isolation",...}]}
```

With no error code the text is `409: sandbox is not running (request_id: req_9)`, with no request id the parenthesis is left out, and with no message it reads `(no message)`. A call that needs a feature turned off for your account, such as a provider that is off by default (`provider={"only": ["blaxel"]}`), raises `meadow.FeatureDisabledError` with the feature's key in `err.feature`, such as `provider-blaxel`. `client.keys.get_current().features` shows which features are on. A create that no provider can serve raises `meadow.BadRequestError` with code `no_eligible_provider`; one with no usable provider key raises `meadow.UnprocessableEntityError` with code `no_provider_key`.

A sandbox that fails to start raises `meadow.SandboxFailedError`, a `MeadowError`: from `sandboxes.create` (with or without `wait=True`), `create_batch` and `wait_running`. It has `sandbox_id`, `code` (the sandbox's `failure_reason`, such as `image_pull_failed`), `request_id`, `attempts` and `spend_code` (set when a spend check stopped it), and its text says what each provider reported:

```python
import meadow

client = meadow.Meadow()
try:
    sandbox = client.sandboxes.create(image="ghcr.io/example/app:1.0", wait=True)
except meadow.SandboxFailedError as err:
    print(err.code, err.sandbox_id, err.request_id)
else:
    sandbox.delete()
```

```text
sandbox sbx_... failed: image_pull_failed (request id req_...): daytona: <what Daytona said>
```

From `create_batch`, the error describes the first copy that failed, and `err.started_sandbox_ids` lists the copies that did start. They keep running until you delete them.

Any other `MeadowError` that is not an `APIError` comes from your side of the call: a missing credential, an invalid argument or id (raised before any request), a sandbox that ended while `wait_running` waited, a snapshot that failed while `snapshots.wait_ready` waited, or a local file that could not be read or written. A streamed command that ends with an `error` event, or without an `exit` event, raises `meadow.ExecStreamError`, and one that sends nothing for `idle_timeout` seconds raises its subclass `meadow.ExecStreamTimeoutError`. An answer that does not match the API schema raises `meadow.InvalidResponseError`, which usually means the SDK is older than the server. A command run with `check=True` that exits with a code other than 0 raises `meadow.CommandFailedError` (see [Commands that fail](#commands-that-fail)).

## Pagination

`list()` returns the first page. Iterating over it yields every item and fetches the next pages as needed, with the same filters:

```python
from meadow import Meadow

client = Meadow()

for sandbox in client.sandboxes.list(status="running"):
    print(sandbox.id, sandbox.created_at)
```

To work one page at a time, read `data`, `has_more` and `next_cursor`:

```python
from meadow import Meadow

client = Meadow()

page = client.sandboxes.list(limit=20)
print([sandbox.id for sandbox in page.data], page.has_more)
while page.has_next_page():
    page = page.get_next_page()
    print([sandbox.id for sandbox in page.data])
```

With `AsyncMeadow`, use `async for` over the awaited page. A list the API does not paginate, such as `projects.list()`, comes back as one page.

## Streaming

`exec_stream` runs a command and yields its output as it comes:

```python
from meadow import Meadow

with Meadow() as client:
    with client.sandboxes.create(image="python:3.12-slim", wait=True) as sandbox:
        for event in sandbox.exec_stream("for i in 1 2 3; do echo line $i; sleep 1; done"):
            if event.event == "stdout":
                print(event.data, end="")
            elif event.event == "exit":
                print("exit code", event.exit_code)
```

It yields `meadow.ExecEvent` objects with the API's field names: `event` (`stdout`, `stderr` or `exit`), `data` (the output text of a `stdout` or `stderr` event), and `exit_code` and `timed_out` on the `exit` event. Unknown event types and keepalive comments are skipped. The stream lasts as long as the command, but it may not go quiet for longer than `idle_timeout`, which is 120 seconds, or `timeout_seconds` plus 30 when that is longer; `None` turns it off. Meadow sends a keepalive after 15 quiet seconds, so a longer silence means the connection or the server is gone, and the stream raises `meadow.ExecStreamTimeoutError`. The command may then still be running until its `timeout_seconds`: a streamed command has no id to stop it by. Closing the iterator before the `exit` event closes the connection. It raises `meadow.ExecStreamError` on an `error` event, when it ends without an `exit` event, when the `exit` event has no integer `exit_code` from 0 to 255, or when a line is over 1 MiB or an event over 4 MiB.

For a command that outlives one connection, or that you may need to stop, start it with `exec_background`. `wait_exec` reads it by offset until it ends and returns it with all of its output, `get_exec` reads it once, and `kill_exec` stops it. Each is on the client and on the sandbox handle:

```python
from meadow import Meadow, MeadowError

with Meadow() as client:
    with client.sandboxes.create(image="python:3.12-slim", wait=True) as sandbox:
        started = sandbox.exec_background("make test", timeout_seconds=1800)
        try:
            done = sandbox.wait_exec(started.id, timeout=1800)
        except MeadowError:
            sandbox.kill_exec(started.id)
            raise
        print(done.status, done.exit_code, done.stdout)
```

`wait_exec` waits 300 seconds unless you pass `timeout=` (`None` for no limit), and then raises `meadow.MeadowError` while the command keeps running. Any status but `running` is final. [`examples/background_command.py`](examples/background_command.py) reads the output by offset as it comes.

## Commands that fail

A command that exits with a code other than 0 is not an error by default: read `result.exit_code`. Pass `check=True` to `exec`, `exec_stream` or `wait_exec` to raise `meadow.CommandFailedError` instead. It has `exit_code`, `stdout`, `stderr`, `timed_out` and, from `wait_exec`, `exec_id`. Its message names the exit code only, never the command or its output. Pass `on_stdout=` or `on_stderr=` to see the output as it comes; `exec` then streams the command and still returns the whole result:

```python
from meadow import CommandFailedError, Meadow

with Meadow() as client:
    with client.sandboxes.create(image="python:3.12-slim", wait=True) as sandbox:
        sandbox.exec("pip install requests", check=True, on_stdout=lambda text: print(text, end=""))
        try:
            sandbox.exec("python -c 'import sys; sys.exit(3)'", check=True)
        except CommandFailedError as err:
            print("exit code", err.exit_code, err.stderr)
```

With `AsyncMeadow` a callback may also be a coroutine function. With a callback, `exec`'s `timeout` bounds each wait for more output, as `exec_stream`'s `idle_timeout` does. `exec_stream(..., check=True)` raises after the `exit` event, and keeps the output in memory until then. `wait_exec(..., check=True)` also raises for a command that ended with no exit code, such as one that was killed.

## Files

`sandbox.files` reads and writes the sandbox's files. Use `client.sandboxes.files(sandbox_id)` when you hold only the id:

```python
from meadow import Meadow

with Meadow() as client:
    with client.sandboxes.create(image="python:3.12-slim", wait=True) as sandbox:
        sandbox.files.mkdir("/tmp/project")
        sandbox.files.write("/tmp/project/notes.txt", "hello\n")
        print(sandbox.files.read_text("/tmp/project/notes.txt"), end="")
        for entry in sandbox.files.list("/tmp/project"):
            print(entry.name, entry.type_, entry.size)
```

| Method | What it does |
| --- | --- |
| `read`, `read_text`, `write` | Read a file into memory, or write one. |
| `upload`, `download`, `download_to` | The same with `archive="tar"` for a whole directory; `download_to` writes to a file object chunk by chunk. |
| `list`, `stat`, `exists` | List a directory (a page you can iterate over), describe one path, or check that it is there. |
| `mkdir`, `move`, `copy`, `delete` | Make a directory, move or rename, copy, delete (`recursive=True` for a full directory). |
| `chmod`, `set_permissions`, `symlink` | Change the mode, owner or group, or make a symbolic link. |
| `search`, `search_contents`, `find`, `replace` | Find paths by name, files that hold a string, lines that hold a string, and replace text across files. |
| `read_many`, `write_many` | Read or write up to 100 files in one call. |
| `sign_link`, `revoke_links` | A single-use link to read or write one file without a Meadow key, and revoking every such link. |
| `watch` | Yield `meadow.FileWatchEvent`s as the entries of a directory change. |

`read`, `write`, `upload`, `download` and `download_to` work on every provider. The other calls are behind feature flags that are off by default, and may be off for your account: then they raise `meadow.FeatureDisabledError` with the flag in `err.feature`, such as `sandbox-file-ops`. `revoke_links` is never off. A provider that cannot do a call raises `meadow.BadRequestError` with code `unsupported`. The older `sandbox.upload_file`, `download_file` and `download_file_to`, and the same on `client.sandboxes`, still work and do the same as `files.upload`, `download` and `download_to`.

## Ports

`sandbox.ports` is the list of ports opened at create (`8000 in sandbox.ports`), and has the calls on them:

```python
from meadow import Meadow

with Meadow() as client:
    with client.sandboxes.create(image="python:3.12-slim", ports=[8000], wait=True) as sandbox:
        access = sandbox.ports.get(8000)
        print(access.port, list(sandbox.ports))
```

`get(port)` returns the port's `url` and the `headers` to send with each request; they grant access, so do not log them. `publish(port, ttl_seconds=, cors_origins=)` makes a port public, behind the `sandbox-public-ports` flag (off by default, and it may be off for your account), and `unpublish(port)` makes it private again. `list_for_exec(exec_id)` lists the ports a background command listens on. `sandbox.ports.opened` is the raw list, or `UNSET` when the API left it out. `client.sandboxes.ports(sandbox_id)` gives the same calls from an id.

## Code, logs and metrics

A sandbox created with `capabilities=["code_interpreter"]` (E2B and Daytona) runs code in a kept interpreter: variables and imports stay for the next call. `sandbox.logs` reads the provider's log, and `sandbox.metrics` one sample of CPU, memory and disk use:

```python
from meadow import Meadow

with Meadow() as client:
    with client.sandboxes.create(capabilities=["code_interpreter"], wait=True) as sandbox:
        print(sandbox.code.run("2 + 2").results[0].text)
        for line in sandbox.logs.list(limit=50):
            print(line.timestamp, line.message)
        print(sandbox.metrics.get().cpu.used_percent)
```

`code.run_stream(code)` yields `meadow.CodeRunEvent`s (`stdout`, `stderr`, `result`, `error`, `done`) as the code prints. `code.run(..., new_context=True)` makes a context and returns its `context_id`; `list_contexts`, `delete_context` and `restart_context` manage them. A log page holds at most `limit` lines; iterating it reads the next pages, and `next_cursor` reads on later from the last line.

The sandbox has more groups, each also on `client.sandboxes` by id (`client.sandboxes.sidecars(sandbox_id)`):

| Group | Methods |
| --- | --- |
| `sandbox.code` | `run`, `run_stream`, `list_contexts`, `delete_context`, `restart_context` |
| `sandbox.desktop` | `get_info`, `list_windows`; `desktop.accessibility`: `get_tree`, `find`, `run_action`; `desktop.recordings`: `list`, `start`, `stop`, `delete`, `download`, `download_to` |
| `sandbox.sidecars` | `list`, `start`, `get`, `terminate`, `exec`, `read_file`, `write_file`, and `declared`, what the sandbox declared at create |
| `sandbox.mounts` | `add`, `remove` |
| `sandbox.logs` | `list` |
| `sandbox.metrics` | `get` |

On the handle and on `client.sandboxes` there are also `fork(count=...)`, which copies a running sandbox and returns a handle for each fork; `recover()`, which asks the provider to recover a sandbox from an error state; `attach_exec(exec_id)`, a single-use ticket to attach to the terminal of a command started with `exec_background(..., tty=True)`; `create_mcp_token()`, the URL and token of an E2B sandbox's MCP gateway; `reload_volumes()`; and `create_ssh_access(ttl_seconds=)` and `revoke_ssh_access()`. `create` takes `private_network_id` (from `client.networks`), `egress_secrets` (names from `client.egress_secrets`), `sidecars`, `proxy_traffic_via_sidecar` and `snapshot_mounts`.

Most of these calls are behind feature flags that are off by default, and each may be off for your account: then it raises `meadow.FeatureDisabledError` with the flag in `err.feature`, such as `sandbox-code-interpreter`, `sandbox-logs`, `sandbox-metrics`, `sandbox-fork`, `modal-sidecars` or `desktop-recordings`. Each method's docstring names its flag. A provider that cannot do a call raises `meadow.BadRequestError` with code `unsupported`.

## Models

Model calls go through the official SDKs. `client.models` gives each SDK's base URL from the client's `base_url`, and lists the models your key can reach:

```python
from openai import OpenAI

from meadow import Meadow

client = Meadow()
openai = OpenAI(base_url=client.models.openai_base_url(), api_key=client.api_key)
for model in client.models.list().data:
    print(model.id)
```

`anthropic_base_url()` is for `anthropic.Anthropic(base_url=...)` and `google_base_url()` for `google.genai.Client(http_options={"base_url": ...})`; both are the base URL itself, since those SDKs add `/v1` and `/v1beta`. `models.get(model)` reads one model, and `list_gemini()` and `get_gemini(model)` give the Gemini API's shape. `get`, `list_gemini` and `get_gemini` are behind the `model-catalog-v2` flag, off by default; while it is off for your account they raise `meadow.NotFoundError`.

## Pause, snapshots and volumes

A sandbox created with `capabilities=["pause"]` can pause, which keeps its files and ends its processes, and resume. A snapshot saves a running sandbox's files; `create(snapshot_id=...)` starts a new sandbox from it, and `create_batch(count=...)` starts several copies in one call:

```python
from meadow import Meadow

with Meadow() as client:
    with client.sandboxes.create(capabilities=["pause"], provider={"only": ["daytona"]}, wait=True) as sandbox:
        sandbox.exec("echo hello > /tmp/marker")
        sandbox.pause()
        sandbox.resume()
        snapshot = client.snapshots.wait_ready(sandbox.snapshot(ttl_seconds=3600).id)
    for copy in client.sandboxes.create_batch(count=2, snapshot_id=snapshot.id, wait=True):
        with copy:
            print(copy.exec("cat /tmp/marker").stdout, end="")
    client.snapshots.delete(snapshot.id)
```

While a sandbox is paused, `exec`, files, ports and SSH raise `meadow.ConflictError` ("sandbox is paused; resume it first"). Only Daytona can pause; any other sandbox raises `meadow.BadRequestError` with code `unsupported`. A snapshot stays on the provider and provider key of its sandbox, and a sandbox started from it runs there too. `snapshots.wait_ready` polls until the snapshot is `ready`, and raises `meadow.MeadowError` when it is `failed`, `deleting`, `deleted` or `expired`, or when `timeout` (600 seconds) passes. Pass `memory=True` (Modal and E2B) to keep memory and processes; on Modal it needs `end_sandbox=True`.

A volume is named storage that outlives a sandbox. Mount it with `volumes=` on a create:

```python
from meadow import Meadow

with Meadow() as client:
    volume = client.volumes.create(name="pip-cache")
    with client.sandboxes.create(volumes=[{"id": volume.id, "path": "/data"}], wait=True) as sandbox:
        sandbox.exec("echo kept > /data/note")
    print(client.volumes.get(volume.id).status)
```

A create takes at most 8 volumes. The first create that mounts a volume binds it to one provider and provider key, and every later create that mounts it runs only there, with no fallback to another provider. `"read_only": True` mounts it read-only, which only Modal can. `volumes.delete` returns None when the volume is gone, or the volume with `status` `deleting` while the provider removes it; it raises `meadow.ConflictError` while a sandbox that has not ended mounts it. A snapshot does not include volumes.

## Retries

A call is sent at most 3 times: the first try and 2 retries.

- A 429 is retried for every call, after the `retry-after` the server sent, or with exponential backoff and jitter. A `retry-after` over 60 seconds is not waited for: the error is raised.
- A 5xx, a timeout or a lost connection is retried only for calls that are safe to repeat. These are sent once: creating a project or an image, a project update that rotates the webhook secret, minting or rotating a key, running a command, writing stdin, a desktop input, creating, accepting or resending an invite, and an access request.
- A 503 with `error.code` `server_restarting` or `database_unavailable` and `x-should-retry: true` is retried for every call.
- A connection that could not be opened is retried for every call, since nothing was sent.

Change the count for every call, or for one:

```python
from meadow import Meadow

client = Meadow(max_retries=5)
key = client.keys.get_current(max_retries=0)
```

## Timeouts

A call times out after 60 seconds by default. The limit covers the whole call: every attempt, the waits between retries, and reading every answer, so a slow trickle of bytes also ends it. A call that runs out raises `meadow.APITimeoutError`.

```python
from meadow import Meadow

client = Meadow(timeout=20.0)
key = client.keys.get_current(timeout=5.0)
```

`timeout=None` means no limit. Calls the server holds open get a longer default: a command waits for its `timeout_seconds` (600 by default) plus 30 seconds, a create with `wait=True` for its `wait_timeout_seconds` plus 30, and an upload or a download 600 seconds. `wait_running` waits 300 seconds and polls every second, and `snapshots.wait_ready` waits 600 seconds and polls every 2, unless you pass `timeout=` and `interval=`. A snapshot with `wait=True` waits for its `wait_timeout_seconds` (600 by default) plus 30. A stream's `idle_timeout` bounds each wait for more bytes, and `download_file_to`'s `timeout` bounds each read.

## Idempotency

Creating a sandbox (or a batch of them), a snapshot, a volume, an image, a project or a key, rotating a key, and starting a background command send an `Idempotency-Key`. Every retry sends the same one, so a retry cannot start a second sandbox. Pass `idempotency_key=` to choose it; an `Idempotency-Key` in `extra_headers` is used as your key too, and `idempotency_key=` wins over it. With a session token the client sends none of its own, and a create is then sent once after a 5xx, a timeout or a lost connection. An `idempotency_key=` you pass is still sent.

## Per-call options

Every method takes `max_retries=` and `extra_headers=`, and every method except `exec_stream` takes `timeout=`. `extra_headers` replace `default_headers` and the SDK's own headers of the same name, except `Authorization`, which neither may set: the call raises `meadow.MeadowError` before any request.

## Request IDs

Every model a call returns, every page and every sandbox handle has `_request_id`, the `x-request-id` of the answer it was read from. Quote it when you report a problem with a call that succeeded. An error has it as `err.request_id`.

```python
from meadow import Meadow

client = Meadow()
key = client.keys.get_current()
print(key._request_id)
```

## Types

Each method returns the generated model for its answer, such as `meadow.types.Key`, and each list returns a page of them. The models are attrs classes with `to_dict()`, and fields a newer server sends are kept in `additional_properties`. A sandbox is a `meadow.Sandbox` handle, which has a typed property for each field of the API's object, the `files` and `ports` groups, and `exec`, `exec_background`, `exec_stream`, `get_exec`, `wait_exec`, `kill_exec`, `upload_file`, `download_file`, `download_file_to`, `pause`, `resume`, `snapshot`, `get_desktop_screen`, `get_desktop_stream`, `send_desktop_input`, `refresh`, `wait_running` and `delete`. The package ships `py.typed`, so mypy and editors check field names and types.

Meadow adds enum values without notice, such as a new sandbox `status` or provider. A value this version does not list still parses: it compares equal to its string (`sandbox.status == "hibernating"`) and is sent back unchanged. `wait_running` treats a status it does not know as not running yet, and `snapshots.wait_ready` one it does not know as not ready yet; both keep polling until `timeout`.

An empty list is sent as written where the API reads it differently from a missing field: `images.create(..., build_on=[])` builds on no provider now, and the deprecated `provider_keys.set(..., project_ids=[])` sends `[]`, which the API refuses with a 400. `0` is always sent as `0`. In `keys.update` and `projects.update` only the arguments you pass are sent, and `None` sends null, which removes that limit (`meadow.NOT_GIVEN` is the default that sends nothing). For example, `keys.update(key_id, default_output_cap=None)` removes the key's default output token cap.

## Client options

| Option | Default | What it does |
| --- | --- | --- |
| `api_key` | `MEADOW_API_KEY` | Your Meadow key. Required unless you pass `session_token`. Spaces, tabs and line breaks at either end are dropped, so a key read from a file works; a line break or NUL inside it raises `MeadowError` when the client is made. |
| `session_token` | none | A signed-in person's session token, in place of `api_key`. Passing both is an error. |
| `base_url` | `MEADOW_BASE_URL`, then `https://api.usemeadow.ai` | Where calls go. Must be `https` except for a loopback host. |
| `timeout` | `60.0` | Seconds for a whole call. `None` for no limit. |
| `max_retries` | `2` | Retries after the first try. |
| `default_headers` | none | Headers sent on every call. They cannot set `Authorization`. |
| `http_client` | a new `httpx2` client | Your own `httpx2.Client` (`httpx2.AsyncClient` for `AsyncMeadow`). The SDK does not close it. |
| `allow_insecure_http` | `False` | Accept an `http` base URL that is not loopback, for local development. |
| `max_response_bytes` | 32 MiB | The largest JSON answer read, after decompression. A larger one raises `meadow.ResponseTooLargeError`. |
| `max_download_bytes` | 2 GiB | The largest file `download_file` and `download_file_to` read. `download_file_to` writes to a file object chunk by chunk. |

## Provider keys

Meadow calls model providers and sandbox providers with your own keys. A provider key belongs to one project, its `project_id`: a new key belongs to the calling API key's project. A project holds up to 10 named keys of each provider, tried in `position` order. `set`, `delete` and `verify` act on a provider's first key in the project, and the `_key` methods act on one key by name:

```python
from meadow import Meadow

client = Meadow()

client.provider_keys.set_key(
    "anthropic", "batch", credentials={"api_key": "sk-ant-..."}, allowed_models=["claude-haiku-4-5"]
)
client.provider_keys.reorder("anthropic", ["batch", "default"])
client.provider_keys.update_key("anthropic", "batch", disabled=True)

for key in client.provider_keys.list():
    print(key.provider, key.name, key.position, key.disabled)
```

`list()` has one entry per key, so a provider can appear more than once. A session token has no project of its own: send the project in an `x-meadow-project` header (`default_headers=` or `extra_headers=`) on every provider key call but `list`. To use a credential in another project, store it there with `set_key`. A `daytona` or `modal` key that still has sandboxes on it cannot be deleted (`ConflictError`, code `provider_key_in_use`): switch it off with `update_key(..., disabled=True)` first. `update_key` sends only the arguments you pass; `new_name=` renames the key and keeps its `id`, so project routing that names it keeps working. `verify_key` checks one key with the provider again, and `delete_key` removes it. In model routing, `order`, `only` and `ignore` take a provider (`anthropic`) or one of its keys (`anthropic:batch`). Sandbox routing's `order` and `only` take the same forms (`daytona:team-b`), and its `ignore` takes providers. `list_modal_environments(token_id=..., token_secret=...)` lists the environments a Modal token can see, before you store it.

## Agent sign-ins

A stored sign-in lets a sandbox start with Codex or Claude Code signed in. Store the `~/.codex/auth.json` that `codex login` writes, or a token from `claude setup-token`, then name the agent on the create:

```python
import os

from meadow import Meadow

with Meadow() as client:
    client.agent_credentials.put("claude-code", os.environ["CLAUDE_CODE_OAUTH_TOKEN"], name="alice")
    with client.sandboxes.create(agent="claude-code", agent_sign_in="alice", wait=True) as sandbox:
        print(sandbox.agent, sandbox.agent_sign_in)
    for sign_in in client.agent_credentials.list():
        print(sign_in.agent, sign_in.name, sign_in.last4)
```

`put` and `delete` without `name` use the sign-in named `default`. Meadow encrypts the credential and never returns it, and does not install the agent.

## The rest of the API

| Group | Methods |
| --- | --- |
| `client.sandboxes` | `create`, `create_batch`, `preview_route`, `get`, `list`, `update`, `delete`, `wait_running`, `pause`, `resume`, `recover`, `fork`, `snapshot`, `exec`, `exec_background`, `exec_stream`, `get_exec`, `wait_exec`, `kill_exec`, `write_stdin`, `attach_exec`, `upload_file`, `download_file`, `download_file_to`, `get_port_access`, `create_ssh_access`, `revoke_ssh_access`, `create_mcp_token`, `reload_volumes`, `get_desktop_screen`, `get_desktop_stream`, `send_desktop_input`, `files`, `ports`, `code`, `desktop`, `sidecars`, `mounts`, `logs`, `metrics` |
| `sandbox.files` | `read`, `read_text`, `write`, `upload`, `download`, `download_to`, `list`, `stat`, `exists`, `mkdir`, `move`, `copy`, `delete`, `chmod`, `set_permissions`, `symlink`, `search`, `search_contents`, `find`, `replace`, `read_many`, `write_many`, `sign_link`, `revoke_links`, `watch` |
| `sandbox.ports` | `get`, `publish`, `unpublish`, `list_for_exec` |
| `sandbox.code`, `desktop`, `sidecars`, `mounts`, `logs`, `metrics` | See [Code, logs and metrics](#code-logs-and-metrics) |
| `client.models` | `list`, `get`, `list_gemini`, `get_gemini`, `openai_base_url`, `anthropic_base_url`, `google_base_url` |
| `client.snapshots` | `list`, `get`, `delete`, `wait_ready` |
| `client.volumes` | `create`, `list`, `get`, `delete`, `fork` |
| `client.providers` | `list`, `get`, `get_account` |
| `client.provider_templates` | `list`, `cleanup`, `list_tags`, `assign_tags`, `delete_tags` |
| `client.images` | `create`, `register`, `list`, `get`, `delete`, `create_build_context`, `get_build_logs` |
| `client.networks` | `create`, `list`, `get`, `delete` |
| `client.egress_secrets` | `list`, `set`, `delete` |
| `client.mcp_secrets` | `list`, `set`, `delete` |
| `client.e2b_webhooks` | `list`, `create`, `delete` |
| `client.projects` | `create`, `list`, `get`, `update`, `delete`, `list_members`, `add_member`, `remove_member` |
| `client.keys` | `create`, `list`, `get`, `get_current`, `update`, `revoke`, `rotate` |
| `client.provider_keys` | `list`, `set`, `delete`, `verify`, `set_key`, `update_key`, `delete_key`, `verify_key`, `reorder`, `list_modal_environments`, `set_zdr`, `delete_zdr` |
| `client.agent_credentials` | `list`, `put`, `delete` |
| `client.usage` | `get`, `list_requests`, `get_generation`, `get_pricing`, `get_retention` |
| `client.budgets` | `get`, `set`, `delete` for the account; `get_project`, `set_project`, `delete_project` for a project |
| `client.audit_logs` | `list` |
| `client.members` | `list`, `update`, `remove` (session token only) |
| `client.invites` | `list`, `create`, `resend`, `revoke`, `accept` (session token only); `get_link` (no credential) |
| `client.me` | `get`, `get_preferences`, `set_preferences` (session token only) |
| `client.access_requests` | `create` (no credential) |

`sandboxes.update(sandbox_id, network=...)` replaces the network rules of a running sandbox; `network=None` opens the network. `sandboxes.preview_route(...)` takes the fields of `create` and shows where that create would go, without creating anything. Create, `create_batch` and `preview_route` also take `capabilities` (such as `["docker"]`), `isolation` (`container`, `gvisor` or `vm`), `os`, `gpu` (`"H100"` or `{"type": [...], "count": 2}`) and `provider={"order"|"only"|"ignore"|"options": ...}`. `providers.list()` shows each provider's configurations and capabilities, and whether your project has a usable key for it. `sandboxes.get_desktop_stream(sandbox_id, ttl_seconds=900, view_only=False)` returns a short-lived link to a Daytona sandbox's live desktop (`kind`, `url`, `websocket_url`, `expires_at`); anyone who holds the link can use it, so do not log it. `sandboxes.get_desktop_screen(sandbox_id)` returns a PNG of a Daytona sandbox's screen, and `send_desktop_input(sandbox_id, "click", x=..., y=...)` sends one click, drag, scroll, text or key press. `images.register(builds=[{"provider": ..., "provider_image_ref": ...}])` registers an image you already have at a provider. `keys` and `projects` take `default_output_cap`, the output token limit Meadow sends with a model call that sets none, and `max_egress_gb`, the most a sandbox may send out; projects also take `max_always_on_sandboxes`. `capabilities=["always_on"]` with no `timeout_seconds` makes a sandbox with no end time, and `os="macos"` with `reservation={"accept_minimum_charge": True}` buys a Mac on Daytona; both need their feature turned on. A sandbox shows `network_usage`, `cost.egress_cost`, `timeout_seconds`, `idle_timeout_seconds`, and for an always-on sandbox `always_on`, `status_reason` and `always_on_window`. `provider_keys.verify(provider)` checks the stored credential with the provider again. `usage.get_generation(id)` reads one model call by Meadow's request id or by the `id` in the provider's answer, in OpenRouter's generation shape: provider, model, tokens, latency and cost.

The method names are the same in the Python, Node and Go SDKs, in each language's casing: `client.sandboxes.create_ssh_access` here is `client.sandboxes.createSSHAccess` in Node and `client.Sandboxes.CreateSSHAccess` in Go. A unit test, `tests/test_coverage.py`, maps each operation in the spec to its method. Every operation has one, except those a client never calls: the health and readiness checks, the spec itself, the webhook E2B sends to Meadow, the two browser steps of Boat's sign-in, and the dashboard-only playground key endpoint. The test names each with its reason.

The files in [`examples/`](examples) run against a live Meadow. A unit test runs each of them, and every Python snippet in this README, against an in-process fake of the API.

## Keeping your key safe

- The base URL must be `https`. `http` is accepted for a loopback host (`localhost`, `127.0.0.1`, `::1`), or anywhere with `Meadow(allow_insecure_http=True)` for local development. A base URL with a user name, a password, a query or a fragment is refused. A custom HTTPS base URL receives your key: set it only to a host you trust.
- Redirects are never followed, so a `307` or `308` cannot send your key or a request body to another host. A redirect is raised as `meadow.APIStatusError`.
- `repr()` of the client and of the models hides the API key or session token, a new key's `secret`, a project's `webhook_secret`, an SSH `private_key` and `username`, a port's `url` and `headers`, a live desktop link's `url` and `websocket_url`, a signed file link's `url`, `ticket` and `header`, file content read or written in bulk, an egress or MCP secret's `value`, an E2B webhook receiver's `secret`, a terminal attach `ticket`, an MCP gateway's `url` and `token`, the code sent to run and its results and error text, a log or build log line's `message`, an accessibility node's `value`, a registry `password`, stored `credentials`, an agent sign-in's `credential`, a Modal `token_id` and `token_secret`, environment maps, and command `stdout` and `stderr`. A streamed output event shows only its length, and a code run event only its type. The values are still on the objects: do not log them yourself.
- An error's message holds at most 500 characters of the server's message, and `type`, `code`, `param` and `request_id` at most 128. Each is dropped unless it is a string, has your key, every string of 8 or more characters the request sent (body fields such as provider credentials and registry passwords, header and query values) and common credential shapes replaced by `[redacted]`, and has control characters escaped. A secret the request did not send is caught only when it has one of those shapes. A redirect error names only the scheme, host and port of its `location`, sanitized the same way; a location that does not parse is called unreadable. `err.body`, `err.response` and `err.headers` hold the raw response.
- A local file that cannot be read for an upload or written for a download gives a fixed message with the cause on `err.raw_error`. A failure to close a response never replaces the error being raised.
- A connection or timeout error names only the kind of transport error. The transport's own exception is not chained, so a traceback does not print it: read it from `err.transport_error`.
- A rejected base URL is not repeated in the error, and `repr()` of a client shows only the scheme, host and port of its base URL. Errors never repeat an id you passed.
- An answer that does not match the API schema raises `meadow.InvalidResponseError`, which quotes nothing; the parser's exception is `err.raw_error`.
- The client keeps the key or session token out of `vars()`, and pickling a client raises `TypeError`. Error text redacts the session token as it does the key.
- Ids are checked before they go into a URL path: 1 to 256 of `A-Z a-z 0-9 . _ : -`, and never `.` or `..`. A port must be 1 to 65535, and a provider one of the spec's slugs.
- A streamed command ends with `meadow.ExecStreamError` when a line is over 1 MiB or an event over 4 MiB, or when the `exit` event has no integer `exit_code` from 0 to 255. Unknown event types are skipped. Closing the iterator before the `exit` event closes the response.
- `meadow._generated` holds the generated models only. Its network client is removed, so every request goes through `Meadow` and these rules.

## Versioning

The package follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html). Before 1.0.0 a minor release can break the API; a patch release never does. Every release is in [`CHANGELOG.md`](CHANGELOG.md). The version number of the SDK is separate from the version of Meadow's API.

## Supported Python versions

Python 3.11, 3.12, 3.13, 3.14 and 3.15. CI runs the tests on each one. A Python version is supported until its end of life; dropping one is a minor release.

## Development

```bash
make test          # lint, type check, unit tests
make generate      # regenerate the generated code from openapi.yaml
```

`make generate` on a clean checkout changes nothing; CI checks that. How to take a new version of Meadow's spec, and how to release, is in [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Security

Report a security problem as [`SECURITY.md`](SECURITY.md) says, not in a public issue.

## Licence

Apache-2.0. See [`LICENSE`](LICENSE) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
