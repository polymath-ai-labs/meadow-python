from ..open_enum import OpenStrEnum


class AttemptTrailEntryOutcome(OpenStrEnum):
    ABANDONED = "abandoned"
    FAILED = "failed"
    REFUSED = "refused"
    SERVED = "served"

    def __str__(self) -> str:
        return str(self.value)
