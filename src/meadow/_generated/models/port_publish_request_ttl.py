from ..open_enum import OpenStrEnum


class PortPublishRequestTtl(OpenStrEnum):
    MACHINE = "machine"

    def __str__(self) -> str:
        return str(self.value)
