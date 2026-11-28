from enum import StrEnum


class PricingModelEndpoint(StrEnum):
    REGIONAL = "regional"

    def __str__(self) -> str:
        return str(self.value)
