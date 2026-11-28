from enum import StrEnum


class DownloadFileArchive(StrEnum):
    TAR = "tar"

    def __str__(self) -> str:
        return str(self.value)
