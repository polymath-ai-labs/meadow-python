from ..open_enum import OpenStrEnum


class CIInstallationObject(OpenStrEnum):
    CI_INSTALLATION = "ci_installation"

    def __str__(self) -> str:
        return str(self.value)
