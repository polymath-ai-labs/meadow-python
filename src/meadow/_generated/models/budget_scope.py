from enum import StrEnum


class BudgetScope(StrEnum):
    ACCOUNT = "account"
    PROJECT = "project"

    def __str__(self) -> str:
        return str(self.value)
