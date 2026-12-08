from ..open_enum import OpenStrEnum


class MachineNetworkUsageStatus(OpenStrEnum):
    MEASURED = "measured"
    PARTIAL = "partial"
    PROVIDER_REPORTED = "provider_reported"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
