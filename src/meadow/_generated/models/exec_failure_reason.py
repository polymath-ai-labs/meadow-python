from ..open_enum import OpenStrEnum


class ExecFailureReason(OpenStrEnum):
    MACHINE_LOST = "machine_lost"
    PROVIDER_UNREACHABLE = "provider_unreachable"
    STATE_LOST = "state_lost"

    def __str__(self) -> str:
        return str(self.value)
