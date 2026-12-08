from ..open_enum import OpenStrEnum


class AttemptSpendCode(OpenStrEnum):
    BUDGET_EXCEEDED = "budget_exceeded"
    KEY_MACHINE_SPEND_LIMIT_EXCEEDED = "key_machine_spend_limit_exceeded"
    KEY_SPEND_LIMIT_EXCEEDED = "key_spend_limit_exceeded"

    def __str__(self) -> str:
        return str(self.value)
