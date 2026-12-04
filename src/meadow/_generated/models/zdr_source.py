from ..open_enum import OpenStrEnum


class ZdrSource(OpenStrEnum):
    KEY = "key"
    PROJECT = "project"
    REQUEST = "request"

    def __str__(self) -> str:
        return str(self.value)
