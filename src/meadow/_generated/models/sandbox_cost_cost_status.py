from enum import StrEnum


class SandboxCostCostStatus(StrEnum):
    PRICE_ESTIMATED = "price_estimated"
    PRICE_TABLE = "price_table"
    PRICE_UNKNOWN = "price_unknown"

    def __str__(self) -> str:
        return str(self.value)
