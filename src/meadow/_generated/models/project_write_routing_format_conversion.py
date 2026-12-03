from ..open_enum import OpenStrEnum


class ProjectWriteRoutingFormatConversion(OpenStrEnum):
    OFF = "off"
    ON = "on"

    def __str__(self) -> str:
        return str(self.value)
