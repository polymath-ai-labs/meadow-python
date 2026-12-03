from ..open_enum import OpenStrEnum


class PricingModelEndpoint(OpenStrEnum):
    REGIONAL = "regional"

    def __str__(self) -> str:
        return str(self.value)
