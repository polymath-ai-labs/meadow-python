from ..open_enum import OpenStrEnum


class FileLinkObject(OpenStrEnum):
    FILE_LINK = "file_link"

    def __str__(self) -> str:
        return str(self.value)
