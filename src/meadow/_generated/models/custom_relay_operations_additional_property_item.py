from ..open_enum import OpenStrEnum


class CustomRelayOperationsAdditionalPropertyItem(OpenStrEnum):
    CUSTOM_CHAT_COMPLETIONS = "chat_completions"
    CUSTOM_MESSAGES = "messages"
    CUSTOM_RESPONSES = "responses"

    def __str__(self) -> str:
        return str(self.value)
