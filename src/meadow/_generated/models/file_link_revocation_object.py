from ..open_enum import OpenStrEnum


class FileLinkRevocationObject(OpenStrEnum):
    FILE_LINK_REVOCATION = "file_link_revocation"

    def __str__(self) -> str:
        return str(self.value)
