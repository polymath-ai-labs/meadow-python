from ..open_enum import OpenStrEnum


class ModelPriceSource(OpenStrEnum):
    MEADOW = "meadow"
    PROVIDER_REPORTED = "provider_reported"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
