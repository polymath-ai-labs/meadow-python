from enum import StrEnum


class InviteLinkObject(StrEnum):
    INVITE_LINK = "invite_link"

    def __str__(self) -> str:
        return str(self.value)
