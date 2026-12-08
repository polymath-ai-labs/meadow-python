from ..open_enum import OpenStrEnum


class MachineCostCostStatus(OpenStrEnum):
    PRICE_UNKNOWN = "price_unknown"
    PROVIDER_REPORTED = "provider_reported"

    def __str__(self) -> str:
        return str(self.value)
