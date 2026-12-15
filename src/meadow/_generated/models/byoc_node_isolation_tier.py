from ..open_enum import OpenStrEnum


class BYOCNodeIsolationTier(OpenStrEnum):
    HOST = "host"

    def __str__(self) -> str:
        return str(self.value)
