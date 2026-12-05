from ..open_enum import OpenStrEnum


class CallOutcome(OpenStrEnum):
    CANCELLED_BY_CLIENT = "cancelled_by_client"
    CUT_BY_LIMIT = "cut_by_limit"
    CUT_BY_MEADOW = "cut_by_meadow"
    FAILED = "failed"
    SUCCEEDED = "succeeded"

    def __str__(self) -> str:
        return str(self.value)
