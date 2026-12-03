from ..open_enum import OpenStrEnum


class ErrorOutcome(OpenStrEnum):
    COMPLETED = "completed"
    NOT_STARTED = "not_started"
    PARTIAL = "partial"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
