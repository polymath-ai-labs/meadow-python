from ..open_enum import OpenStrEnum


class FileContentSearchMatchObject(OpenStrEnum):
    FILE_MATCH = "file_match"

    def __str__(self) -> str:
        return str(self.value)
