from enum import StrEnum


class UploadFileArchive(StrEnum):
    TAR = "tar"

    def __str__(self) -> str:
        return str(self.value)
