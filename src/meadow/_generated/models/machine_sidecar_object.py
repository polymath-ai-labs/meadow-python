from ..open_enum import OpenStrEnum


class MachineSidecarObject(OpenStrEnum):
    MACHINE_SIDECAR = "machine.sidecar"

    def __str__(self) -> str:
        return str(self.value)
