from ..open_enum import OpenStrEnum


class MachineMetricsObject(OpenStrEnum):
    MACHINE_METRICS = "machine_metrics"

    def __str__(self) -> str:
        return str(self.value)
