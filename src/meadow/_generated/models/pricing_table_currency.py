from enum import StrEnum


class PricingTableCurrency(StrEnum):
    USD = "USD"

    def __str__(self) -> str:
        return str(self.value)
