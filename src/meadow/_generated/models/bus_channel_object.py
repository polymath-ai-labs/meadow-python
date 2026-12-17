from ..open_enum import OpenStrEnum


class BusChannelObject(OpenStrEnum):
    BUS_CHANNEL = "bus_channel"

    def __str__(self) -> str:
        return str(self.value)
