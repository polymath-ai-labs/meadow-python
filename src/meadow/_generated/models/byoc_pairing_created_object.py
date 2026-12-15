from ..open_enum import OpenStrEnum


class BYOCPairingCreatedObject(OpenStrEnum):
    BYOC_PAIRING = "byoc_pairing"

    def __str__(self) -> str:
        return str(self.value)
