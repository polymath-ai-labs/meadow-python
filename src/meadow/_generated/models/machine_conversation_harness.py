from ..open_enum import OpenStrEnum


class MachineConversationHarness(OpenStrEnum):
    AGY = "agy"
    CLAUDE = "claude"
    CODEX = "codex"
    OPENCODE = "opencode"

    def __str__(self) -> str:
        return str(self.value)
