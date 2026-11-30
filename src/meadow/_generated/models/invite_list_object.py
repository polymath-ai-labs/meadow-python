from enum import StrEnum


class InviteListObject(StrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
