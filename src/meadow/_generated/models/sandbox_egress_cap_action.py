from ..open_enum import OpenStrEnum


class SandboxEgressCapAction(OpenStrEnum):
    NETWORK_BLOCKED = "network_blocked"
    SANDBOX_ENDED = "sandbox_ended"

    def __str__(self) -> str:
        return str(self.value)
