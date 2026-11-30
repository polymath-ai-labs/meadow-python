from enum import StrEnum


class BudgetNotificationChannelType(StrEnum):
    EMAIL = "email"

    def __str__(self) -> str:
        return str(self.value)
