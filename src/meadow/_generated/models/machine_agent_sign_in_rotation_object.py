from ..open_enum import OpenStrEnum


class MachineAgentSignInRotationObject(OpenStrEnum):
    AGENT_SIGN_IN_ROTATION = "agent_sign_in_rotation"

    def __str__(self) -> str:
        return str(self.value)
