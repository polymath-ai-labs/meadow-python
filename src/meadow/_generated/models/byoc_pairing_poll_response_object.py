from ..open_enum import OpenStrEnum


class BYOCPairingPollResponseObject(OpenStrEnum):
    BYOC_PAIRING_POLL = "byoc_pairing_poll"

    def __str__(self) -> str:
        return str(self.value)
