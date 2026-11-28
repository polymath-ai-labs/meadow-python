from enum import StrEnum


class UsageRequestUsageStatus(StrEnum):
    ESTIMATED = "estimated"
    MEASURED = "measured"
    NONE = "none"
    UNMEASURED = "unmeasured"

    def __str__(self) -> str:
        return str(self.value)
