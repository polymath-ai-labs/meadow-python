from ..open_enum import OpenStrEnum


class BusMessageObject(OpenStrEnum):
    BUS_MESSAGE = "bus_message"

    def __str__(self) -> str:
        return str(self.value)
