from ..open_enum import OpenStrEnum


class PricingToolTool(OpenStrEnum):
    GOOGLE_SEARCH = "google_search"
    WEB_SEARCH = "web_search"

    def __str__(self) -> str:
        return str(self.value)
