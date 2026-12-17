from ..open_enum import OpenStrEnum


class MachineCostEstimatedRateSource(OpenStrEnum):
    LIST_PRICE = "list_price"

    def __str__(self) -> str:
        return str(self.value)
