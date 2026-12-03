from ..open_enum import OpenStrEnum


class InviteLinkObject(OpenStrEnum):
    INVITE_LINK = "invite_link"

    def __str__(self) -> str:
        return str(self.value)
