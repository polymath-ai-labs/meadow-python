from enum import StrEnum


class ImageListObject(StrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
