from ..open_enum import OpenStrEnum


class GetUsageGroupBy(OpenStrEnum):
    KEY = "key"
    MODEL = "model"
    NONE = "none"
    PROJECT = "project"
    PROVIDER = "provider"

    def __str__(self) -> str:
        return str(self.value)
