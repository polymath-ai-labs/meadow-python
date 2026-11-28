from enum import StrEnum


class SandboxEventType(StrEnum):
    SANDBOX_CREATING = "sandbox.creating"
    SANDBOX_FAILED = "sandbox.failed"
    SANDBOX_PROVIDER_FAILED = "sandbox.provider_failed"
    SANDBOX_RUNNING = "sandbox.running"
    SANDBOX_TERMINATED = "sandbox.terminated"

    def __str__(self) -> str:
        return str(self.value)
