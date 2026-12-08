from ..open_enum import OpenStrEnum


class ZdrRequestChange(OpenStrEnum):
    EXPERIENTIALLABS_ZDR = "experientiallabs_zdr"
    FAL_NO_STORE_IO = "fal_no_store_io"
    ISOQUANT_ZDR = "isoquant_zdr"
    MORSE_MIN_PRIVACY_PRIVATE = "morse_min_privacy_private"
    OPENROUTER_ZDR = "openrouter_zdr"
    STORE_FALSE = "store_false"

    def __str__(self) -> str:
        return str(self.value)
