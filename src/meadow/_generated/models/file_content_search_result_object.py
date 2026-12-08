from ..open_enum import OpenStrEnum


class FileContentSearchResultObject(OpenStrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
