from ..open_enum import OpenStrEnum


class ResourcesChangeSize(OpenStrEnum):
    L = "l"
    M = "m"
    S = "s"
    XL = "xl"
    XS = "xs"
    XXL = "xxl"

    def __str__(self) -> str:
        return str(self.value)
