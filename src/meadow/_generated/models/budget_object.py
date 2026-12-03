from ..open_enum import OpenStrEnum


class BudgetObject(OpenStrEnum):
    BUDGET = "budget"

    def __str__(self) -> str:
        return str(self.value)
