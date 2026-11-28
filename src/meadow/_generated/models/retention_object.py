from enum import StrEnum


class RetentionObject(StrEnum):
    RETENTION = "retention"

    def __str__(self) -> str:
        return str(self.value)
