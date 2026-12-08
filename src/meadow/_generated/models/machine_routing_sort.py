from ..open_enum import OpenStrEnum


class MachineRoutingSort(OpenStrEnum):
    LATENCY = "latency"
    PRICE = "price"

    def __str__(self) -> str:
        return str(self.value)
