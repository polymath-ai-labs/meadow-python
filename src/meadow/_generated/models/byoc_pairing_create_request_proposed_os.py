from ..open_enum import OpenStrEnum


class BYOCPairingCreateRequestProposedOs(OpenStrEnum):
    LINUX = "linux"
    MACOS = "macos"

    def __str__(self) -> str:
        return str(self.value)
