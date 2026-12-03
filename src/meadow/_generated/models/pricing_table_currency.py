from ..open_enum import OpenStrEnum


class PricingTableCurrency(OpenStrEnum):
    USD = "USD"

    def __str__(self) -> str:
        return str(self.value)
