from ..open_enum import OpenStrEnum


class MachineAgentSignInRotationAgent(OpenStrEnum):
    CLAUDE_CODE = "claude-code"

    def __str__(self) -> str:
        return str(self.value)
