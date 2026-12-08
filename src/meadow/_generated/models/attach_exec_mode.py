from ..open_enum import OpenStrEnum


class AttachExecMode(OpenStrEnum):
    READ = "read"
    WRITE = "write"

    def __str__(self) -> str:
        return str(self.value)
