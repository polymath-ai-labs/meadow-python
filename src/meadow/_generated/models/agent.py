from ..open_enum import OpenStrEnum


class Agent(OpenStrEnum):
    ANTIGRAVITY = "antigravity"
    CLAUDE_CODE = "claude-code"
    CODEX = "codex"

    def __str__(self) -> str:
        return str(self.value)
