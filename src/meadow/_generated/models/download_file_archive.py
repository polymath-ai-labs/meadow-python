from ..open_enum import OpenStrEnum


class DownloadFileArchive(OpenStrEnum):
    TAR = "tar"

    def __str__(self) -> str:
        return str(self.value)
