from ..open_enum import OpenStrEnum


class RetentionObject(OpenStrEnum):
    RETENTION = "retention"

    def __str__(self) -> str:
        return str(self.value)
