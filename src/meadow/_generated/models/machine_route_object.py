from ..open_enum import OpenStrEnum


class MachineRouteObject(OpenStrEnum):
    MACHINE_ROUTE = "machine_route"

    def __str__(self) -> str:
        return str(self.value)
