from ..open_enum import OpenStrEnum


class ProviderSlug(OpenStrEnum):
    ANTHROPIC = "anthropic"
    AZURE = "azure"
    BEDROCK = "bedrock"
    DAYTONA = "daytona"
    DEEPSEEK = "deepseek"
    E2B = "e2b"
    FIREWORKS = "fireworks"
    GOOGLE = "google"
    MODAL = "modal"
    OPENAI = "openai"
    OPENROUTER = "openrouter"
    VERTEX = "vertex"
    XAI = "xai"

    def __str__(self) -> str:
        return str(self.value)
