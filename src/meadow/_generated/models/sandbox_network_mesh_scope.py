from ..open_enum import OpenStrEnum


class SandboxNetworkMeshScope(OpenStrEnum):
    NETWORK = "network"
    PROVIDER_WORKSPACE = "provider_workspace"

    def __str__(self) -> str:
        return str(self.value)
