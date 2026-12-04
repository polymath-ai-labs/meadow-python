from ..open_enum import OpenStrEnum


class ProviderEgressPriceStatus(OpenStrEnum):
    LISTED = "listed"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
