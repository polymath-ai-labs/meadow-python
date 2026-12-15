from ..open_enum import OpenStrEnum


class MachineResourcePressureLevel(OpenStrEnum):
    CRITICAL = "critical"
    NONE = "none"
    UNKNOWN = "unknown"
    WARNING = "warning"

    def __str__(self) -> str:
        return str(self.value)
