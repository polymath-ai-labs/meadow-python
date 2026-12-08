from ..open_enum import OpenStrEnum


class ExecPortListObject(OpenStrEnum):
    EXEC_PORTS = "exec.ports"

    def __str__(self) -> str:
        return str(self.value)
