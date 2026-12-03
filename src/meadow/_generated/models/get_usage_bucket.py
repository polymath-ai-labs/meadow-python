from ..open_enum import OpenStrEnum


class GetUsageBucket(OpenStrEnum):
    DAY = "day"
    HOUR = "hour"

    def __str__(self) -> str:
        return str(self.value)
