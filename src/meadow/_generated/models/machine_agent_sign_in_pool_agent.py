from ..open_enum import OpenStrEnum


class MachineAgentSignInPoolAgent(OpenStrEnum):
    CLAUDE_CODE = "claude-code"

    def __str__(self) -> str:
        return str(self.value)
