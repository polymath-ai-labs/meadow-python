from ..open_enum import OpenStrEnum


class ModelProvidersItemFormatsItem(OpenStrEnum):
    CHAT_COMPLETIONS = "chat_completions"
    GENERATE_CONTENT = "generate_content"
    MESSAGES = "messages"
    RESPONSES = "responses"

    def __str__(self) -> str:
        return str(self.value)
