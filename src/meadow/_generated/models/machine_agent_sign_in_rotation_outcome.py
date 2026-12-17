from ..open_enum import OpenStrEnum


class MachineAgentSignInRotationOutcome(OpenStrEnum):
    REPORTED = "reported"
    SWITCHED = "switched"

    def __str__(self) -> str:
        return str(self.value)
