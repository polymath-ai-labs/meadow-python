from ..open_enum import OpenStrEnum


class ProviderKeyZDRChecksAdditionalProperty(OpenStrEnum):
    CONTRADICTED = "contradicted"
    OK = "ok"
    UNREADABLE = "unreadable"

    def __str__(self) -> str:
        return str(self.value)
