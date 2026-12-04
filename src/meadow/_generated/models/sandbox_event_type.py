from ..open_enum import OpenStrEnum


class SandboxEventType(OpenStrEnum):
    SANDBOX_CREATING = "sandbox.creating"
    SANDBOX_EGRESS_CAP_REACHED = "sandbox.egress_cap_reached"
    SANDBOX_FAILED = "sandbox.failed"
    SANDBOX_PAUSED = "sandbox.paused"
    SANDBOX_PROVIDER_FAILED = "sandbox.provider_failed"
    SANDBOX_RESUMED = "sandbox.resumed"
    SANDBOX_RUNNING = "sandbox.running"
    SANDBOX_STORAGE_EXPIRED = "sandbox.storage_expired"
    SANDBOX_STORAGE_EXPIRING = "sandbox.storage_expiring"
    SANDBOX_TERMINATED = "sandbox.terminated"

    def __str__(self) -> str:
        return str(self.value)
