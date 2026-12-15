from ..open_enum import OpenStrEnum


class MachineConversationObject(OpenStrEnum):
    MACHINE_CONVERSATION = "machine_conversation"

    def __str__(self) -> str:
        return str(self.value)
