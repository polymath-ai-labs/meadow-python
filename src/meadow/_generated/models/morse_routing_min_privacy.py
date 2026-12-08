from ..open_enum import OpenStrEnum


class MorseRoutingMinPrivacy(OpenStrEnum):
    ANON = "anon"
    PRIVATE = "private"
    TEE = "tee"

    def __str__(self) -> str:
        return str(self.value)
