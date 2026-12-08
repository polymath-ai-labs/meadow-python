from ..open_enum import OpenStrEnum


class ListKeysSource(OpenStrEnum):
    API = "api"
    PLAYGROUND = "playground"

    def __str__(self) -> str:
        return str(self.value)
