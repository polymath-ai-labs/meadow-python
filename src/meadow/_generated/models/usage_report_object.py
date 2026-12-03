from ..open_enum import OpenStrEnum


class UsageReportObject(OpenStrEnum):
    USAGE = "usage"

    def __str__(self) -> str:
        return str(self.value)
