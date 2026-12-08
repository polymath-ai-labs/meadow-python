from ..open_enum import OpenStrEnum


class MachineRouteSort(OpenStrEnum):
    LATENCY = "latency"
    PRICE = "price"

    def __str__(self) -> str:
        return str(self.value)
