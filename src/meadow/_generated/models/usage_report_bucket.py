from ..open_enum import OpenStrEnum


class UsageReportBucket(OpenStrEnum):
    DAY = "day"
    HOUR = "hour"

    def __str__(self) -> str:
        return str(self.value)
