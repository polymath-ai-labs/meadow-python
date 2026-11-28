from enum import StrEnum


class GetUsageGroupBy(StrEnum):
    KEY = "key"
    MODEL = "model"
    NONE = "none"
    PROJECT = "project"
    PROVIDER = "provider"

    def __str__(self) -> str:
        return str(self.value)
