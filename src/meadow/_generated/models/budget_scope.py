from ..open_enum import OpenStrEnum


class BudgetScope(OpenStrEnum):
    ACCOUNT = "account"
    PROJECT = "project"

    def __str__(self) -> str:
        return str(self.value)
