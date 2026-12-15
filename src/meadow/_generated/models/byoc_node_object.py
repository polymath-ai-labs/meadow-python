from ..open_enum import OpenStrEnum


class BYOCNodeObject(OpenStrEnum):
    BYOC_NODE = "byoc_node"

    def __str__(self) -> str:
        return str(self.value)
