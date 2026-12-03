from ..open_enum import OpenStrEnum


class UploadFileArchive(OpenStrEnum):
    TAR = "tar"

    def __str__(self) -> str:
        return str(self.value)
