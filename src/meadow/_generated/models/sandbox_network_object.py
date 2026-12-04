from ..open_enum import OpenStrEnum


class SandboxNetworkObject(OpenStrEnum):
    SANDBOX_NETWORK = "sandbox_network"

    def __str__(self) -> str:
        return str(self.value)
