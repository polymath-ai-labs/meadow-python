"""The Python SDK for Meadow's own API: sandboxes, images, projects, keys,
provider keys, usage, budgets, the audit log, and the people of an account.

Example::

    from meadow import Meadow

    client = Meadow()  # reads MEADOW_API_KEY
    with client.sandboxes.create(image="python:3.12-slim", wait=True) as sandbox:
        print(sandbox.exec("echo hello").stdout)

``Meadow`` is the sync client and ``AsyncMeadow`` the async one. The API's
objects are in ``meadow.types`` and the errors are importable from here. For
model calls, use the official OpenAI, Anthropic or Google SDK with Meadow's
base URL (``client.models.openai_base_url()`` and the like) and your Meadow key. Docs: https://docs.usemeadow.ai
"""

from ._async_api import (
    DEFAULT_BASE_URL,
    AsyncCursorPage,
    AsyncMeadow,
    AsyncSandbox,
    AsyncSandboxFiles,
    AsyncSandboxPorts,
)
from ._exceptions import (
    APIConnectionError,
    APIError,
    APIStatusError,
    APITimeoutError,
    AuthenticationError,
    BadRequestError,
    CommandFailedError,
    ConflictError,
    ExecStreamError,
    ExecStreamTimeoutError,
    FeatureDisabledError,
    InternalServerError,
    InvalidResponseError,
    MeadowError,
    NotFoundError,
    PermissionDeniedError,
    RateLimitError,
    ResponseTooLargeError,
    SandboxFailedError,
    UnprocessableEntityError,
)
from ._operations import NOT_GIVEN, NotGiven
from ._streaming import ExecEvent, FileWatchEvent
from ._sync_api import Meadow, Sandbox, SandboxFiles, SandboxPorts, SyncCursorPage
from ._version import __version__

__all__ = [
    "__version__",
    "DEFAULT_BASE_URL",
    "Meadow",
    "AsyncMeadow",
    "Sandbox",
    "AsyncSandbox",
    "SandboxFiles",
    "AsyncSandboxFiles",
    "SandboxPorts",
    "AsyncSandboxPorts",
    "SyncCursorPage",
    "AsyncCursorPage",
    "ExecEvent",
    "FileWatchEvent",
    "NOT_GIVEN",
    "NotGiven",
    "MeadowError",
    "APIError",
    "APIConnectionError",
    "APITimeoutError",
    "APIStatusError",
    "BadRequestError",
    "AuthenticationError",
    "PermissionDeniedError",
    "FeatureDisabledError",
    "NotFoundError",
    "ConflictError",
    "UnprocessableEntityError",
    "RateLimitError",
    "InternalServerError",
    "ExecStreamError",
    "ExecStreamTimeoutError",
    "CommandFailedError",
    "SandboxFailedError",
    "ResponseTooLargeError",
    "InvalidResponseError",
]
