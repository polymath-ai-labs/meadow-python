from ..open_enum import OpenStrEnum


class ProviderConfigurationNetworkUsage(OpenStrEnum):
    MEASURED = "measured"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
