from ..open_enum import OpenStrEnum


class MachineAgentLoginObject(OpenStrEnum):
    MACHINE_AGENT_LOGIN = "machine_agent_login"

    def __str__(self) -> str:
        return str(self.value)
