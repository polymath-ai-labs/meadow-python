from ..open_enum import OpenStrEnum


class PricingToolTool(OpenStrEnum):
    CODE_EXECUTION = "code_execution"
    COLLECTIONS_SEARCH = "collections_search"
    GOOGLE_SEARCH = "google_search"
    WEB_SEARCH = "web_search"
    X_SEARCH_POST = "x_search_post"
    X_SEARCH_PROFILE = "x_search_profile"

    def __str__(self) -> str:
        return str(self.value)
