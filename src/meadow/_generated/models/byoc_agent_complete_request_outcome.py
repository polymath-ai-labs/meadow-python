from ..open_enum import OpenStrEnum


class BYOCAgentCompleteRequestOutcome(OpenStrEnum):
    CANCELLED = "cancelled"
    COMPLETED = "completed"
    FAILED = "failed"
    OUTCOME_UNKNOWN = "outcome_unknown"

    def __str__(self) -> str:
        return str(self.value)
