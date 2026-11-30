from enum import StrEnum


class AuditLogListObject(StrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
