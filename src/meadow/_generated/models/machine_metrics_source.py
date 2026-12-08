from ..open_enum import OpenStrEnum


class MachineMetricsSource(OpenStrEnum):
    GUEST = "guest"
    PROVIDER = "provider"

    def __str__(self) -> str:
        return str(self.value)
