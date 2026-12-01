from enum import StrEnum


class InviteEmailStatus(StrEnum):
    FAILED = "failed"
    NOT_SENT = "not_sent"
    PENDING = "pending"
    SENT = "sent"

    def __str__(self) -> str:
        return str(self.value)
