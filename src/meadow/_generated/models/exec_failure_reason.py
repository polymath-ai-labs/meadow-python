from ..open_enum import OpenStrEnum


class ExecFailureReason(OpenStrEnum):
    PROVIDER_UNREACHABLE = "provider_unreachable"
    SANDBOX_LOST = "sandbox_lost"
    STATE_LOST = "state_lost"

    def __str__(self) -> str:
        return str(self.value)
