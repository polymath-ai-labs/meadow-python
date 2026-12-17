from ..open_enum import OpenStrEnum


class MachineModelAccessAllowedProvidersItem(OpenStrEnum):
    ANTHROPIC = "anthropic"
    ARCEE = "arcee"
    AZURE = "azure"
    BEDROCK = "bedrock"
    CUSTOM = "custom"
    DEEPSEEK = "deepseek"
    DOTWAVE = "dotwave"
    EXPERIENTIALLABS = "experientiallabs"
    FAL = "fal"
    FIREWORKS = "fireworks"
    GOOGLE = "google"
    ISOQUANT = "isoquant"
    LUMA = "luma"
    MESHAPI = "meshapi"
    MISTRAL = "mistral"
    MODALMODELAPIS = "modalmodelapis"
    MORPH = "morph"
    MORSE = "morse"
    MUNITO = "munito"
    OPENAI = "openai"
    OPENLAKE = "openlake"
    OPENRELAY = "openrelay"
    OPENROUTER = "openrouter"
    REPLICATE = "replicate"
    RUNANYWHERE = "runanywhere"
    SAIL = "sail"
    TINFOIL = "tinfoil"
    TRUEFOUNDRY = "truefoundry"
    VERTEX = "vertex"
    WAFER = "wafer"
    XAI = "xai"

    def __str__(self) -> str:
        return str(self.value)
