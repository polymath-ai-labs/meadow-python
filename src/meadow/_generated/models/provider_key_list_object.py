from enum import StrEnum


class ProviderKeyListObject(StrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
