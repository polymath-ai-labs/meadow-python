from enum import StrEnum


class ExecFailureReasonType3Type1(StrEnum):
    PROVIDER_UNREACHABLE = "provider_unreachable"
    SANDBOX_LOST = "sandbox_lost"
    STATE_LOST = "state_lost"

    def __str__(self) -> str:
        return str(self.value)
