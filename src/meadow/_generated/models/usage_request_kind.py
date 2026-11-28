from enum import StrEnum


class UsageRequestKind(StrEnum):
    ABANDONED_ATTEMPT = "abandoned_attempt"
    CALL = "call"

    def __str__(self) -> str:
        return str(self.value)
