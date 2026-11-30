from enum import StrEnum


class SandboxListObject(StrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
