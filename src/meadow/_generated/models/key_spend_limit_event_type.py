from ..open_enum import OpenStrEnum


class KeySpendLimitEventType(OpenStrEnum):
    KEY_SPEND_LIMIT_EXCEEDED = "key.spend_limit_exceeded"

    def __str__(self) -> str:
        return str(self.value)
