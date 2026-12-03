from ..open_enum import OpenStrEnum


class BudgetNotificationChannelType(OpenStrEnum):
    EMAIL = "email"

    def __str__(self) -> str:
        return str(self.value)
