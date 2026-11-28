from enum import StrEnum


class BudgetObject(StrEnum):
    BUDGET = "budget"

    def __str__(self) -> str:
        return str(self.value)
