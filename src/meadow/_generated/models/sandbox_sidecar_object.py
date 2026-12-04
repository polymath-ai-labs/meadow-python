from ..open_enum import OpenStrEnum


class SandboxSidecarObject(OpenStrEnum):
    SANDBOX_SIDECAR = "sandbox.sidecar"

    def __str__(self) -> str:
        return str(self.value)
