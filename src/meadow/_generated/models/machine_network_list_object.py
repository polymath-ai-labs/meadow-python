from ..open_enum import OpenStrEnum


class MachineNetworkListObject(OpenStrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
