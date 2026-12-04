from ..open_enum import OpenStrEnum


class GetSandboxLogsStream(OpenStrEnum):
    STDERR = "stderr"
    STDOUT = "stdout"
    SYSTEM = "system"

    def __str__(self) -> str:
        return str(self.value)
