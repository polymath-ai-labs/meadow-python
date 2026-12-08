from ..open_enum import OpenStrEnum


class FileLinkMode(OpenStrEnum):
    DIRECT = "direct"
    PROXY = "proxy"

    def __str__(self) -> str:
        return str(self.value)
