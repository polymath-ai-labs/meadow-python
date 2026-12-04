from ..open_enum import OpenStrEnum


class CodeRunRequestLanguage(OpenStrEnum):
    BASH = "bash"
    JAVA = "java"
    JAVASCRIPT = "javascript"
    PYTHON = "python"
    R = "r"
    TYPESCRIPT = "typescript"

    def __str__(self) -> str:
        return str(self.value)
