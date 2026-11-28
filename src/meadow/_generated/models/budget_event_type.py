from enum import StrEnum


class BudgetEventType(StrEnum):
    BUDGET_THRESHOLD_CROSSED = "budget.threshold_crossed"

    def __str__(self) -> str:
        return str(self.value)
