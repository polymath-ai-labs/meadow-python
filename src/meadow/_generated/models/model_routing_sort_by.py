from ..open_enum import OpenStrEnum


class ModelRoutingSortBy(OpenStrEnum):
    EXACTO = "exacto"
    LATENCY = "latency"
    PRICE = "price"
    THROUGHPUT = "throughput"

    def __str__(self) -> str:
        return str(self.value)
