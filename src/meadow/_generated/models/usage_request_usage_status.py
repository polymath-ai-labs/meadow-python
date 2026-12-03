from ..open_enum import OpenStrEnum


class UsageRequestUsageStatus(OpenStrEnum):
    ESTIMATED = "estimated"
    MEASURED = "measured"
    NONE = "none"
    UNMEASURED = "unmeasured"

    def __str__(self) -> str:
        return str(self.value)
