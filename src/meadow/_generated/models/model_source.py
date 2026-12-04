from ..open_enum import OpenStrEnum


class ModelSource(OpenStrEnum):
    CATALOG = "catalog"
    PROVIDER_LIST = "provider_list"

    def __str__(self) -> str:
        return str(self.value)
