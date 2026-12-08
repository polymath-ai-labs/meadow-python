from ..open_enum import OpenStrEnum


class ExecAttachObject(OpenStrEnum):
    EXEC_ATTACH = "exec_attach"

    def __str__(self) -> str:
        return str(self.value)
