from enum import StrEnum


class UsageReportObject(StrEnum):
    USAGE = "usage"

    def __str__(self) -> str:
        return str(self.value)
