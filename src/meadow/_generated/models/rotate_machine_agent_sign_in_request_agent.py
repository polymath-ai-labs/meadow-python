from ..open_enum import OpenStrEnum


class RotateMachineAgentSignInRequestAgent(OpenStrEnum):
    CLAUDE_CODE = "claude-code"

    def __str__(self) -> str:
        return str(self.value)
