from ..open_enum import OpenStrEnum


class KeyLimitReset(OpenStrEnum):
    DAILY = "daily"
    MONTHLY = "monthly"
    WEEKLY = "weekly"

    def __str__(self) -> str:
        return str(self.value)
