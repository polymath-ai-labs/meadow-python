from ..open_enum import OpenStrEnum


class MachineRoutingCostTier(OpenStrEnum):
    BALANCED = "balanced"
    CHEAP = "cheap"
    FAST = "fast"

    def __str__(self) -> str:
        return str(self.value)
