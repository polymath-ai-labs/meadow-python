from ..open_enum import OpenStrEnum


class BudgetEventType(OpenStrEnum):
    BUDGET_THRESHOLD_CROSSED = "budget.threshold_crossed"

    def __str__(self) -> str:
        return str(self.value)
