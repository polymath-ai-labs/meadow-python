from enum import StrEnum


class ProjectListObject(StrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
