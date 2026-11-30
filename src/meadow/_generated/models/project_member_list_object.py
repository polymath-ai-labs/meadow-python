from enum import StrEnum


class ProjectMemberListObject(StrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
