from ..open_enum import OpenStrEnum


class PersonalAPIKeyProvider(OpenStrEnum):
    ANTHROPIC = "anthropic"
    AZURE = "azure"
    BEDROCK = "bedrock"
    DEEPSEEK = "deepseek"
    GOOGLE = "google"
    OPENAI = "openai"
    OPENROUTER = "openrouter"
    VERTEX = "vertex"
    XAI = "xai"

    def __str__(self) -> str:
        return str(self.value)
