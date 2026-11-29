from enum import StrEnum


class KeyAllowedProvider(StrEnum):
    ANTHROPIC = "anthropic"
    AZURE = "azure"
    BEDROCK = "bedrock"
    DEEPSEEK = "deepseek"
    FIREWORKS = "fireworks"
    GOOGLE = "google"
    OPENAI = "openai"
    OPENROUTER = "openrouter"
    VERTEX = "vertex"
    XAI = "xai"

    def __str__(self) -> str:
        return str(self.value)
