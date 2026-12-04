from ..open_enum import OpenStrEnum


class SandboxForkObject(OpenStrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
