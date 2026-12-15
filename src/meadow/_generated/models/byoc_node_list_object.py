from ..open_enum import OpenStrEnum


class BYOCNodeListObject(OpenStrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
