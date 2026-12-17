from ..open_enum import OpenStrEnum


class MachineInboxMessageMetadataObject(OpenStrEnum):
    MACHINE_INBOX_MESSAGE = "machine_inbox_message"

    def __str__(self) -> str:
        return str(self.value)
