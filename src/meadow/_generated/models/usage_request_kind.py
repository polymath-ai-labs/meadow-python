from ..open_enum import OpenStrEnum


class UsageRequestKind(OpenStrEnum):
    ABANDONED_ATTEMPT = "abandoned_attempt"
    CALL = "call"

    def __str__(self) -> str:
        return str(self.value)
