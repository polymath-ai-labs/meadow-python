from ..open_enum import OpenStrEnum


class ErrorRetry(OpenStrEnum):
    AFTER_FIX = "after_fix"
    CHECK_OUTCOME = "check_outcome"
    NEVER = "never"
    SAFE = "safe"

    def __str__(self) -> str:
        return str(self.value)
