from ..open_enum import OpenStrEnum


class ConsumeCIOAuthNonceRequestPurpose(OpenStrEnum):
    CALLBACK = "callback"
    HANDOFF = "handoff"

    def __str__(self) -> str:
        return str(self.value)
