from enum import StrEnum


class ErrorErrorRetry(StrEnum):
    AFTER_FIX = "after_fix"
    CHECK_OUTCOME = "check_outcome"
    NEVER = "never"
    SAFE = "safe"

    def __str__(self) -> str:
        return str(self.value)
