from ..open_enum import OpenStrEnum


class ExecAttachMode(OpenStrEnum):
    READ = "read"
    WRITE = "write"

    def __str__(self) -> str:
        return str(self.value)
