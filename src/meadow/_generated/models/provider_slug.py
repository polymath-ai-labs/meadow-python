from ..open_enum import OpenStrEnum


class ProviderSlug(OpenStrEnum):
    ANTHROPIC = "anthropic"
    AZURE = "azure"
    BEDROCK = "bedrock"
    BLAXEL = "blaxel"
    BOAT = "boat"
    DAYTONA = "daytona"
    DEEPSEEK = "deepseek"
    E2B = "e2b"
    FIREWORKS = "fireworks"
    GOOGLE = "google"
    INSTABOX = "instabox"
    MODAL = "modal"
    OPENAI = "openai"
    OPENROUTER = "openrouter"
    PRIMEINTELLECT = "primeintellect"
    VERCEL = "vercel"
    VERTEX = "vertex"
    XAI = "xai"

    def __str__(self) -> str:
        return str(self.value)
