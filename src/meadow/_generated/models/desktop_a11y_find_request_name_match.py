from ..open_enum import OpenStrEnum


class DesktopA11YFindRequestNameMatch(OpenStrEnum):
    EXACT = "exact"
    REGEX = "regex"
    SUBSTRING = "substring"

    def __str__(self) -> str:
        return str(self.value)
