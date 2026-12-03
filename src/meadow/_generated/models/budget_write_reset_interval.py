from ..open_enum import OpenStrEnum


class BudgetWriteResetInterval(OpenStrEnum):
    DAILY = "daily"
    MONTHLY = "monthly"
    WEEKLY = "weekly"

    def __str__(self) -> str:
        return str(self.value)
