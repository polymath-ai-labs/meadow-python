from ..open_enum import OpenStrEnum


class RotateMachineAgentSignInRequestReason(OpenStrEnum):
    MANUAL = "manual"
    RATE_LIMITED = "rate_limited"

    def __str__(self) -> str:
        return str(self.value)
