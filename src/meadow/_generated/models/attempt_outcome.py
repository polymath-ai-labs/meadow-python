from enum import StrEnum


class AttemptOutcome(StrEnum):
    ERROR = "error"
    NO_CAPACITY = "no_capacity"
    RATE_LIMITED = "rate_limited"
    REFUSED = "refused"
    SERVED = "served"
    TIMEOUT = "timeout"
    UNSUPPORTED = "unsupported"

    def __str__(self) -> str:
        return str(self.value)
