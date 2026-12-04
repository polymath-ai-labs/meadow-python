from ..open_enum import OpenStrEnum


class FileEntryObject(OpenStrEnum):
    FILE_ENTRY = "file_entry"

    def __str__(self) -> str:
        return str(self.value)
