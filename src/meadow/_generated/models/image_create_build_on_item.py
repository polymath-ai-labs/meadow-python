from enum import StrEnum


class ImageCreateBuildOnItem(StrEnum):
    DAYTONA = "daytona"
    MODAL = "modal"

    def __str__(self) -> str:
        return str(self.value)
