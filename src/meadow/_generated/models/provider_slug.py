from ..open_enum import OpenStrEnum


class ProviderSlug(OpenStrEnum):
    ANTHROPIC = "anthropic"
    AZURE = "azure"
    BEDROCK = "bedrock"
    BLAXEL = "blaxel"
    DAYTONA = "daytona"
    DEEPSEEK = "deepseek"
    E2B = "e2b"
    FIREWORKS = "fireworks"
    GOOGLE = "google"
    MODAL = "modal"
    OPENAI = "openai"
    OPENROUTER = "openrouter"
    VERCEL = "vercel"
    VERTEX = "vertex"
    XAI = "xai"

    def __str__(self) -> str:
        return str(self.value)
